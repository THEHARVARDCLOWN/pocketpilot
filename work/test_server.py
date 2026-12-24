"""Checks that the demo server only answers this computer and survives odd AI replies."""
import http.client
import importlib.util
import io
import json
import threading
import unittest
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch

folder = Path(__file__).resolve().parents[1] / "outputs/pocketpilot-web"
spec = importlib.util.spec_from_file_location("demo_server", folder / "server.py")
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)
RECAP = json.dumps({"key": "test", "model": "m", "provider": "groq", "month": "2026-12", "totalRupees": 1,
                    "expenseCount": 1, "categories": [], "dailyRupees": []})


class QuietHandler(server.DemoHandler):
    def log_message(self, *args):
        pass


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.web = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(folder)))
        threading.Thread(target=cls.web.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.web.shutdown()
        cls.web.server_close()

    def ask(self, method, path, body=None, headers=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.web.server_port, timeout=5)
        connection.request(method, path, body, headers or {})
        response = connection.getresponse()
        status, text = response.status, response.read()
        connection.close()
        return status, text

    def recap(self, reply, headers=None):
        with patch.object(server, "urlopen", return_value=io.BytesIO(reply)) as sent:
            return self.ask("POST", "/api/recap", RECAP, headers), sent.called

    def test_own_page_is_answered(self):
        reply = b'{"choices":[{"message":{"content":"Hello"}}]}'
        for origin in ("http://127.0.0.1:8766", "http://localhost:8766"):
            (status, text), _ = self.recap(reply, {"Origin": origin})
            self.assertEqual((status, json.loads(text)), (200, {"text": "Hello"}))

    def test_other_sites_are_refused(self):
        for headers in ({"Origin": "https://example.com"}, {"Origin": "null"}, {"Host": "example.com"}, {"Origin": "http://127.0.0.1.example.com"}):
            (status, _), sent = self.recap(b"{}", headers)
            self.assertEqual((status, sent), (403, False), headers)

    def test_odd_replies_give_an_error(self):
        for reply in (b"[1]", b"null", b'{"choices":[1]}', b'{"choices":{"a":1}}', b"not json"):
            (status, text), _ = self.recap(reply)
            self.assertEqual(status, 502, reply)
            self.assertIn("error", json.loads(text))

    def test_folders_are_not_listed(self):
        self.assertEqual(self.ask("GET", "/assets/")[0], 404)
        self.assertEqual(self.ask("GET", "/")[0], 200)


if __name__ == "__main__":
    unittest.main()
