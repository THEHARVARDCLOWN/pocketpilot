from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from pathlib import Path
import base64
from urllib.parse import parse_qs, urlparse

ROOT = Path("outputs/pocketpilot-web").resolve()
DEST = Path("work/mobile_capture").resolve()
DEST.mkdir(parents=True, exist_ok=True)
NAMES = {"home", "inbox", "recap", "coach"}

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if urlparse(self.path).path == "/capture-ui":
            body = b"""<!doctype html><meta charset=utf-8><title>Local capture export</title>
            <form method=post action=/capture-save>
            <label>Screen <select name=name><option>home</option><option>inbox</option>
            <option>recap</option><option>coach</option></select></label>
            <label>Screenshot <textarea name=image rows=5 cols=35></textarea></label>
            <button type=submit>Save capture</button></form>"""
            self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8")
            self.end_headers(); self.wfile.write(body)
        else:
            super().do_GET()
    def do_POST(self):
        if self.path != "/capture-save":
            self.send_error(404); return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length < 4000000: raise ValueError()
            form = parse_qs(self.rfile.read(length).decode())
            name = form["name"][0]
            data = base64.b64decode(form["image"][0], validate=True)
            if name not in NAMES or not data.startswith(b"\xff\xd8"): raise ValueError()
            (DEST / (name + ".jpg")).write_bytes(data)
            body = ("Saved " + name).encode()
            self.send_response(200); self.end_headers(); self.wfile.write(body)
        except Exception:
            self.send_error(400, "Invalid capture")

if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1",8767), partial(Handler,directory=str(ROOT))).serve_forever()
