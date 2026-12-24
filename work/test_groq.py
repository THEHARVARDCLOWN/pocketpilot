import io
import json
import unittest
from unittest.mock import patch

from test_weekly_coach import handler, sample, server

COACH = {"observation": "Food only.", "comparison": "No records.", "action": "Plan lunch.", "limitation": ""}


def reply(content):
    return io.BytesIO(json.dumps({"choices": [{"message": {"content": content}}]}).encode())


class GroqTests(unittest.TestCase):
    def test_coaching(self):
        result = handler({**sample(), "provider": "groq", "model": "openai/gpt-oss-20b"})
        with patch.object(server, "urlopen", return_value=reply(json.dumps(COACH))) as call:
            result.do_POST()
        self.assertEqual(result.results, [(200, {"coach": COACH})])
        request = call.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.groq.com/openai/v1/chat/completions")
        payload = json.loads(request.data)
        self.assertTrue(payload["response_format"]["json_schema"]["strict"])
        self.assertEqual(payload["reasoning_effort"], "low")
        self.assertNotIn("example-key", request.data.decode())

    def test_empty_reply(self):
        result = handler({**sample(), "provider": "groq"})
        with patch.object(server, "urlopen", return_value=reply(None)):
            result.do_POST()
        self.assertEqual(result.results[0][0], 502)

    def test_unknown_provider(self):
        for provider in ("other", ["groq"], None):
            result = handler({**sample(), "provider": provider})
            with patch.object(server, "urlopen") as call:
                result.do_POST()
            self.assertEqual(result.results[0][0], 400)
            call.assert_not_called()


if __name__ == "__main__":
    unittest.main()
