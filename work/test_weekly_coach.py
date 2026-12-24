import importlib.util
import io
import json
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("demo_server", "outputs/pocketpilot-web/server.py")
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)


def sample():
    categories = [{"name": name, "rupees": 85 if name == "Food" else 0,
                   "count": 1 if name == "Food" else 0}
                  for name in ("Food", "Shopping", "Transport", "Other")]
    current = {"totalRupees": 85, "expenseCount": 1, "categories": categories,
               "daily": [{"rupees": 85, "count": 1}]}
    previous = {"totalRupees": 0, "expenseCount": 0,
                "categories": [{"name": item["name"], "rupees": 0, "count": 0} for item in categories],
                "daily": [{"rupees": 0, "count": 0}]}
    return {"key": "example-key", "model": "example-model", "daysElapsed": 1,
            "daysRemaining": 7, "weeklyAllowanceRupees": 2000, "availableRupees": 1915,
            "current": current, "previousComparable": previous}


def handler(data):
    result = server.DemoHandler.__new__(server.DemoHandler)
    body = json.dumps(data).encode()
    result.path = "/api/weekly-coach"
    result.headers = {"Content-Length": str(len(body))}
    result.rfile = io.BytesIO(body)
    result.results = []
    result.send_json = lambda status, body: result.results.append((status, body))
    return result


class WeeklyCoachTests(unittest.TestCase):
    def test_structured_coaching(self):
        coach = {"observation": "Food was your only recorded category.",
                 "comparison": "No comparable records last week.",
                 "action": "Plan your next lunch.", "limitation": "One expense recorded."}
        response = {"output": [{"content": [{"type": "output_text", "text": json.dumps(coach)}]}]}
        result = handler(sample())
        with patch.object(server, "urlopen", return_value=io.BytesIO(json.dumps(response).encode())) as call:
            result.do_POST()
        self.assertEqual(result.results, [(200, {"coach": coach})])
        payload = json.loads(call.call_args.args[0].data)
        self.assertTrue(payload["text"]["format"]["strict"])
        self.assertNotIn("example-key", payload["input"])

    def test_invalid_data_never_calls_model(self):
        data = sample()
        data["current"]["expenseCount"] = 0
        result = handler(data)
        with patch.object(server, "urlopen") as call:
            result.do_POST()
        self.assertEqual(result.results[0][0], 400)
        call.assert_not_called()

    def test_incomplete_model_response(self):
        result = handler(sample())
        with patch.object(server, "urlopen", return_value=io.BytesIO(b'{"output": []}')):
            result.do_POST()
        self.assertEqual(result.results[0][0], 502)


if __name__ == "__main__":
    unittest.main()
