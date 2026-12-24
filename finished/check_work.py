"""Looks at your folder and says in plain words what is right and what is missing.
Use:  python3 check_work.py FOLDER      (without FOLDER: the folder in which you stand)"""
import os
import re
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
wrong = 0


def say(ok, good, bad):
    global wrong
    wrong += not ok
    print(("RIGHT  " + good) if ok else ("NOT YET  " + bad))
    return ok


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(); self.words, self.links, self.now = {}, [], []; self.feed(text)

    def handle_starttag(self, tag, attrs):
        self.now.append(tag); self.links += [v for k, v in attrs if tag == "a" and k == "href" and v]

    def handle_endtag(self, tag):
        if tag in self.now:
            while self.now.pop() != tag: pass

    def handle_data(self, data):
        for t in self.now: self.words[t] = self.words.get(t, "") + data.strip()


def free_port():
    with socket.socket() as s: s.bind(("127.0.0.1", 0)); return s.getsockname()[1]


def get(url):
    for _ in range(50):
        try:
            with urllib.request.urlopen(url, timeout=3) as r: return r.status, r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e: return e.code, e.read().decode("utf-8", "replace")
        except OSError: time.sleep(.1)
    return None, ""


def with_server(command, port, folder, work):
    p = subprocess.Popen([sys.executable, *command], cwd=folder, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try: work(f"http://127.0.0.1:{port}")
    finally: p.terminate(); p.wait()


shop = HERE / "shop"
print("1. Your page")
if say((shop / "index.html").exists(), "shop/index.html is there.", "I cannot find shop/index.html. Is the folder called shop, and is the file inside it?"):
    text = (shop / "index.html").read_text(encoding="utf-8"); page = Page(text)
    say(text.lstrip().lower().startswith("<!doctype html"), "The first line says that this is HTML.", "The first line should be <!DOCTYPE html>.")
    for tag, what in (("title", "title (the name on the tab)"), ("h1", "h1 (the big heading)"), ("p", "p (a paragraph)")):
        say(bool(page.words.get(tag)), f"There is a {what}.", f"I see no {what} with text in it. Is the tag closed, for example </{tag}>?")
    own = [x for x in page.links if not re.match(r"[a-z]+:|#", x)]
    say(bool(own), "There is a link to a page of your own.", 'There is no link yet, for example <a href="contact.html">Contact</a>.')

    def visit(url):
        code, _ = get(url + "/index.html"); say(code == 200, "Your page comes from a server with 200.", f"The server answered {code} for index.html, wanted 200.")
        for x in own:
            code, _ = get(url + "/" + x); say(code == 200, f"The link {x} works: 200.", f"The link {x} gives {code}. Is there a file with exactly this name in the folder shop?")
    n = free_port(); with_server(["-m", "http.server", str(n), "--bind", "127.0.0.1"], n, shop, visit)

print("2. The right to run a file")
f = HERE / "start.sh"
if os.name == "nt": print("SKIPPED  Windows has no such rights on files. Do this one in the browser workplace.")
elif say(f.exists(), "start.sh is there.", "start.sh is missing."):
    m = f.stat().st_mode
    say(bool(m & 0o100), "You may run start.sh.", "You may not run start.sh yet. Look with ls -l start.sh, then: chmod u+x start.sh")
    say(not m & 0o022, "Others cannot change it.", "Everybody can change this file. That is too much: chmod 744 start.sh")

print("3. The file that was not found")
r = subprocess.run([sys.executable, str(HERE / "read_orders.py")], cwd=HERE.parent, capture_output=True, text=True)
say(r.returncode == 0 and "3600" in r.stdout, "read_orders.py works from another folder too, total 3600.", "Started from the folder above, read_orders.py stops: " + (r.stderr.strip().splitlines() or ["no error, but the total is not 3600"])[-1])

print("4. The bill")


def bill(url):
    code, text = get(url + "/split?bill=1200&people=3"); say(code == 200 and "400.00" in text, "1200 for 3 people: 400.00 each.", f"1200 for 3 people should give 200 and 400.00, I got {code}.")
    code, _ = get(url + "/split?bill=1200&people=0"); say(code == 400, "0 people: a friendly answer, no crash.", f"0 people gives {code}, wanted 400. Ask before dividing whether there is at least 1 person.")


n = free_port(); with_server(["bill.py", str(n)], n, HERE, bill)
print("\nALL RIGHT" if not wrong else f"\n{wrong} still open. Repair one, then run me again.")
sys.exit(bool(wrong))
