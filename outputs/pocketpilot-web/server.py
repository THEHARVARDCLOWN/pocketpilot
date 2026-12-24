"""Local PocketPilot demo server with optional OpenAI or Groq requests."""

import argparse
import json
import math
from functools import partial
from http.client import HTTPException
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


COACH_FIELDS = ("observation", "comparison", "action", "limitation")
COACH_SCHEMA = {
    "type": "object",
    "properties": {field: {"type": "string"} for field in COACH_FIELDS},
    "required": list(COACH_FIELDS),
    "additionalProperties": False,
}


PROVIDERS = {
    "openai": ("OpenAI", "https://api.openai.com/v1/responses"),
    "groq": ("Groq", "https://api.groq.com/openai/v1/chat/completions"),
}


def build_payload(provider, model, instructions, summary, coaching):
    """Build the request body for the provider's API format."""
    content = json.dumps(summary, ensure_ascii=False)
    schema = {"name": "weekly_coach", "strict": True, "schema": COACH_SCHEMA}
    if provider == "groq":
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": instructions},
                {"role": "user", "content": content},
            ],
            # Reasoning tokens count towards this limit.
            "max_completion_tokens": 1500,
        }
        if model.startswith("openai/gpt-oss"):
            payload.update(reasoning_effort="low", include_reasoning=False)
        if coaching:
            payload["response_format"] = {"type": "json_schema", "json_schema": schema}
        return payload
    payload = {
        "model": model,
        "instructions": instructions,
        "input": content,
        "max_output_tokens": 350,
        "store": False,
    }
    if coaching:
        payload["text"] = {"format": {"type": "json_schema", **schema}}
    return payload


def response_text(provider, result):
    if provider == "groq":
        choices = result.get("choices") or [{}]
        return (choices[0].get("message") or {}).get("content") or ""
    return "\n".join(
        part["text"]
        for item in result.get("output", [])
        for part in item.get("content", [])
        if part.get("type") == "output_text" and isinstance(part.get("text"), str)
    )


def weekly_data(data):
    """Keep only the aggregate fields needed for coaching."""
    def number(value, minimum=0):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not minimum <= value <= 1e12:
            raise ValueError
        return value

    def period(value):
        if not isinstance(value, dict):
            raise ValueError
        categories, daily = value["categories"], value["daily"]
        if not isinstance(categories, list) or len(categories) != 4 or not isinstance(daily, list) or not 1 <= len(daily) <= 7:
            raise ValueError
        names = ("Food", "Shopping", "Transport", "Other")
        clean_categories = []
        for item, name in zip(categories, names):
            if item["name"] != name:
                raise ValueError
            clean_categories.append({"name": name, "rupees": number(item["rupees"]), "count": number(item["count"])})
        return {
            "totalRupees": number(value["totalRupees"]),
            "expenseCount": number(value["expenseCount"]),
            "categories": clean_categories,
            "daily": [{"rupees": number(day["rupees"]), "count": number(day["count"])} for day in daily],
        }

    return {
        "daysElapsed": number(data["daysElapsed"]),
        "daysRemaining": number(data["daysRemaining"]),
        "weeklyAllowanceRupees": number(data["weeklyAllowanceRupees"]),
        "availableRupees": number(data["availableRupees"], -1e12),
        "current": period(data["current"]),
        "previousComparable": period(data["previousComparable"]),
    }


def is_local(address):
    """True for this computer's own names, which other websites cannot use."""
    try:
        return urlsplit("//" + address).hostname in ("127.0.0.1", "localhost")
    except ValueError:
        return False


class DemoHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

    def list_directory(self, path):
        self.send_error(404, "File not found")

    def send_json(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path not in ("/api/recap", "/api/weekly-coach"):
            self.send_json(404, {"error": "Unknown endpoint."})
            return
        origin = self.headers.get("Origin")
        if not is_local(self.headers.get("Host", "localhost")) or (origin and not is_local(origin.partition("://")[2])):
            self.send_json(403, {"error": "Open PocketPilot from this computer to use AI."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 20000:
                raise ValueError
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict):
                raise ValueError
            key = str(data.get("key", "")).strip()
            model = str(data.get("model", "")).strip()
            provider = data.get("provider", "openai")
            if provider not in ("openai", "groq") or not key or not model or len(key) > 500 or len(model) > 80:
                raise ValueError
            if self.path == "/api/weekly-coach":
                summary = weekly_data(data)
                if not summary["current"]["expenseCount"]:
                    raise ValueError
            else:
                summary = {
                    field: data[field]
                    for field in ("month", "totalRupees", "expenseCount", "categories", "dailyRupees")
                }
        except (ValueError, KeyError, TypeError):
            self.send_json(400, {"error": "Check the API settings and recap data."})
            return

        coaching = self.path == "/api/weekly-coach"
        instructions = (
            "Coach a student on weekly spending using only the supplied INR aggregates. "
            "Identify one observed habit using category counts or daily totals. Compare the "
            "same elapsed days of the previous week only when it has recorded expenses. "
            "Daily arrays start on Monday and cover the same number of days. "
            "Treat missing records as unknown, not proof of zero spending. Give one small, "
            "realistic action based on the available weekly allowance. Mention limited data "
            "when relevant. Be supportive and concise. Do not invent merchants or transactions, "
            "recommend investments, or claim certainty about intent. Return the requested fields."
        ) if coaching else (
            "Write a concise, supportive monthly spending recap for a student. "
            "Use only the supplied figures in INR. Describe the largest spending "
            "category and any clear pattern, then suggest one practical action. "
            "Do not invent transactions or give investment advice. Use plain text."
        )
        provider_name, url = PROVIDERS[provider]
        payload = build_payload(provider, model, instructions, summary, coaching)
        request = Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {key}",
                # Some providers block Python's default user agent.
                "User-Agent": "PocketPilot",
            },
            method="POST",
        )
        try:
            with urlopen(request, timeout=60) as response:
                result = json.load(response)
            text = response_text(provider, result)
            if coaching:
                try:
                    coach = json.loads(text)
                    if not isinstance(coach, dict) or any(
                        not isinstance(coach.get(field), str) or len(coach[field]) > 800
                        for field in COACH_FIELDS
                    ) or not all(coach[field].strip() for field in ("observation", "comparison", "action")):
                        raise ValueError
                except (ValueError, TypeError):
                    self.send_json(502, {"error": "The model could not complete the weekly coaching review. Try again."})
                    return
                self.send_json(200, {"coach": {field: coach[field] for field in COACH_FIELDS}})
            else:
                self.send_json(200, {"text": text})
        except HTTPError as error:
            messages = {
                401: f"{provider_name} rejected the API key. Check it in Settings.",
                403: "This API project cannot use the selected model.",
                404: "Model not found. Check the model name in Settings.",
                429: f"{provider_name} usage or rate limit reached. Try again later or check your account.",
            }
            self.send_json(502, {"error": messages.get(error.code, f"{provider_name} could not complete the request. Check the model name.")})
        except (OSError, HTTPException, ValueError, TypeError, AttributeError, KeyError, IndexError):
            # No connection, or a reply in a shape this app does not know.
            self.send_json(502, {"error": f"Could not reach {provider_name}. Try again later."})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8766)
    args = parser.parse_args()
    handler = partial(DemoHandler, directory=str(Path(__file__).resolve().parent))
    server = ThreadingHTTPServer(("127.0.0.1", args.port), handler)
    print(f"PocketPilot running at http://127.0.0.1:{args.port}/", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
