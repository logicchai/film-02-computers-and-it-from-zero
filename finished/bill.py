"""A small server that splits a bill. You do not have to understand this code yet.
Start:  python3 bill.py        Stop:  Ctrl+C        Page:  http://localhost:8010"""
import sys
import traceback
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8010
FORM = """<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><title>Split the bill</title></head>
<body>
<h1>Split the bill</h1>
<form action="/split">
<p>Bill <input name="bill" value="1200"></p>
<p>People <input name="people" value="3"></p>
<button>Split</button>
</form>
<p>{}</p>
</body>
</html>"""


def split(bill, people):
    return bill / people


class Shop(BaseHTTPRequestHandler):
    def answer(self, code, text):
        body = text.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        try:
            if url.path == "/":
                self.answer(200, FORM.format(""))
            elif url.path == "/split":
                box = parse_qs(url.query)
                people = int(box["people"][0])
                if people < 1:
                    self.answer(400, FORM.format("Please write at least 1 person."))
                    return
                each = split(int(box["bill"][0]), people)
                self.answer(200, FORM.format(f"Each person pays {each:.2f}"))
            else:
                self.answer(404, "<h1>404</h1><p>There is nothing at this address.</p>")
        except Exception:
            print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "ERROR while answering", self.path, file=sys.stderr)
            traceback.print_exc()
            self.answer(500, "<h1>500</h1><p>Something broke on the server. The reason is in its log.</p>")


if __name__ == "__main__":
    print(f"Open http://localhost:{PORT}   (stop with Ctrl+C)")
    try:
        ThreadingHTTPServer(("127.0.0.1", PORT), Shop).serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
