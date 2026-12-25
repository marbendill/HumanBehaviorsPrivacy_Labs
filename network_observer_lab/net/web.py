"""A made-up library's web site. The same pages, byte for byte, over plain HTTP (port 80) and over HTTPS (port 443, TLS 1.3).

    python3 web.py library      python3 web.py updates      (the second one only says "nothing new" to an update checker)

Everything the server is asked is written to /log/requests.txt, so the lab can prove that a request the network could not
read did arrive here. Each connection carries one page and is then closed, which makes the capture easier to follow.
"""
import random
import ssl
import sys
import threading
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

NAME = sys.argv[1]
SHELL = (Path(__file__).parent / "shell.html").read_text()


def star_map() -> str:
    """A big picture made of 1,000 drawn stars: a page that is much heavier than the others."""
    dice = random.Random(15)
    dots = "".join(f"<circle cx={dice.randrange(1000)} cy={dice.randrange(420)} r={dice.choice([1, 2, 3])} />" for _ in range(1000))
    return f"<svg viewBox='0 0 1000 420'>{dots}</svg>"


def home(ask: dict) -> str:
    return """<h1>What are you looking for?</h1>
<form action=/search><input name=q id=q autocomplete=off><button id=go>Search</button></form>
<p>Or open a book: <a id=naps href=/books/naps>The Book of Naps</a> or <a id=stars href=/books/stars>A Map of the Stars</a></p>"""


def search(ask: dict) -> str:
    return f"""<h1>Results for "{escape(ask.get('q', ''))}"</h1>
<p><b>When You Cannot Sleep</b>, one copy on the shelf</p>
<form method=post action=/hold><input name=name id=name placeholder="Your name" autocomplete=off>
<input name=card id=card placeholder="Card number" autocomplete=off><button id=hold>Hold it for me</button></form>"""


def hold(ask: dict) -> str:
    return f"<h1>Your book is on hold</h1><p>We will keep it for {escape(ask.get('name', ''))} until Friday.</p>"


PAGES = {
    "/": home, "/search": search, "/hold": hold,
    "/books/naps": lambda ask: "<h1>The Book of Naps</h1><p>Lie down. Close your eyes. Try again tomorrow.</p>",
    "/books/stars": lambda ask: "<h1>A Map of the Stars</h1>" + star_map(),
}


class Site(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def answer(self, sent: str = ""):
        where = urlsplit(self.path)
        known = where.path in PAGES and self.headers.get("Host", "").split(":")[0] == "library.example"
        ask = {k: v[0] for k, v in parse_qs(where.query + "&" + sent).items()}
        body = SHELL.replace("PAGE", PAGES[where.path](ask)) if known else "nothing new\n"
        kind = "https" if isinstance(self.connection, ssl.SSLSocket) else "http"
        with open("/log/requests.txt", "a") as log:
            log.write(f"{kind} {self.command} {self.path} {sent}".rstrip() + "\n")
        head = [f"HTTP/1.1 {'200 OK' if known or NAME == 'updates' else '404 Not Found'}", "Content-Type: text/html; charset=utf-8",
                f"Content-Length: {len(body.encode())}", "Cache-Control: no-store", "Connection: close"]
        if known and "Cookie" not in self.headers:
            head.append("Set-Cookie: reader=r-2048; Path=/")
        self.wfile.write(("\r\n".join(head) + "\r\n\r\n" + body).encode())
        self.close_connection = True

    def do_GET(self):
        self.answer()

    def do_POST(self):
        self.answer(self.rfile.read(int(self.headers["Content-Length"])).decode())


tls = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
tls.minimum_version = ssl.TLSVersion.TLSv1_3
tls.load_cert_chain(f"/certs/{NAME}.pem", f"/certs/{NAME}.key")
https = ThreadingHTTPServer(("0.0.0.0", 443), Site)
https.socket = tls.wrap_socket(https.socket, server_side=True, do_handshake_on_connect=False)
threading.Thread(target=https.serve_forever, daemon=True).start()
ThreadingHTTPServer(("0.0.0.0", 80), Site).serve_forever()
