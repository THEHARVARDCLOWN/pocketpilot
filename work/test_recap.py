import importlib.util
import io
import json
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("demo_server", "outputs/pocketpilot-web/server.py")
demo_server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo_server)


class RecapTests(unittest.TestCase):
    def handler(self, payload):
        handler = demo_server.DemoHandler.__new__(demo_server.DemoHandler)
        body = json.dumps(payload).encode()
        handler.path = "/api/recap"
        handler.headers = {"Content-Length": str(len(body))}
        handler.rfile = io.BytesIO(body)
        handler.results = []
        handler.send_json = lambda status, data: handler.results.append((status, data))
        return handler

    def test_generated_text(self):
        handler = self.handler({
            "key": "example-key", "model": "example-model", "month": "2026-12",
            "totalRupees": 85, "expenseCount": 1,
            "categories": [{"name": "Food", "rupees": 85}], "dailyRupees": [85],
        })
        response = {"output": [{"content": [{"type": "output_text", "text": "Food was your only category."}]}]}
        with patch.object(demo_server, "urlopen", return_value=io.BytesIO(json.dumps(response).encode())) as request:
            handler.do_POST()
        self.assertEqual(handler.results, [(200, {"text": "Food was your only category."})])
        self.assertEqual(request.call_count, 1)

    def test_missing_settings(self):
        handler = self.handler({"key": "", "model": "example-model"})
        handler.do_POST()
        self.assertEqual(handler.results[0][0], 400)


if __name__ == "__main__":
    unittest.main()
