"""Every server of the lab. One program: which site it plays depends on the name it was asked for (the Host header).

IDs are made from a counter, not at random, so the lab gives the same IDs after every reset. A real tracker would
use a random value; everything else (headers, cookies, redirects) works as it does on the web.
On port 80 each server also answers two addresses of the lab itself: POST /reset and GET /log.
"""
import hashlib
import json
import ssl
import threading
import time
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

PAGES = Path(__file__).parent / "pages"
TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml"}
GIF = bytes.fromhex("47494638396101000100800000000000ffffff21f90401000000002c00000000010001000002024401003b")
YEAR = 365 * 24 * 3600

# host -> path -> file. Files of filenook.example may be cached for a day, as shared files usually are.
FILES = {
    "start": {"/": "start.html", "/owners": "owners.html", "/site.css": "site.css"},
    "recipes.example": {"/": "recipes.html", "/site.css": "site.css", "/menu.js": "menu.js"},
    "static.recipes.example": {"/soup.svg": "soup.svg", "/bread.svg": "bread.svg"},
    "trails.example": {"/": "trails.html", "/site.css": "site.css", "/ridge.svg": "ridge.svg", "/elevation.js": "elevation.js"},
    "filenook.example": {"/cards.css": "cards.css", "/icons.svg": "icons.svg"},
    "tallowick.example": {"/count.js": "count.js"},
    "stats.trails.example": {"/count.js": "count.js"},
    "larkspan.example": {"/ad.js": "ad.js", "/banner.svg": "banner.svg"},
    "printmoss.example": {"/check.js": "check.js"},
}

lock, log, counts = threading.Lock(), [], {}


def next_number(name: str) -> int:
    with lock:
        counts[name] = counts.get(name, 0) + 1
        return counts[name]


def new_id(owner: str) -> str:
    return hashlib.sha256(f"{owner} {next_number(owner)}".encode()).hexdigest()[:16]


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
        pass

    def reply(self, body=b"", kind="text/plain", status=200, headers=None):
        body = body.encode() if isinstance(body, str) else body
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        for name, value in {"Cache-Control": "no-cache", **(headers or {})}.items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)

    def handle_one(self, text=""):
        host = self.headers.get("Host", "").split(":")[0]
        url = urlsplit(self.path)
        if "." not in host and url.path in ("/reset", "/log"):
            with lock:
                if url.path == "/reset":
                    log.clear()
                    counts.clear()
                return self.reply(json.dumps(log), "application/json")
        with lock:
            log.append({"t": time.time(), "method": self.command, "host": host, "path": self.path,
                        "referer": self.headers.get("Referer", ""), "cookie": self.headers.get("Cookie", ""), "sent": text})
        query = {k: v[0] for k, v in parse_qs(url.query).items()}
        cookies = SimpleCookie(self.headers.get("Cookie", ""))
        special = {
            ("tallowick.example", "/hit.gif"): self.hit, ("stats.trails.example", "/hit.gif"): self.hit,
            ("larkspan.example", "/view"): self.view, ("idmatch.example", "/match"): self.match,
            ("bidwick.example", "/win"): self.win, ("printmoss.example", "/report"): self.hit,
        }.get((host, url.path))
        if special:
            return special(query, cookies)
        name = FILES.get(host, {}).get(url.path)
        if not name:
            return self.reply("not here", status=404)
        text = (PAGES / name).read_text()
        if name == "count.js":  # analytics: a new visitor number, used only if this browser has none yet
            text = text.replace("{{NEW_ID}}", new_id("tallowick"))
        if name == "ad.js":  # every second visit to a site, a second company buys the ad slot
            text = text.replace("{{BUYER}}", "bidwick" if next_number(self.headers.get("Referer", "")) % 2 == 0 else "")
        headers = {"Cache-Control": "public, max-age=86400"} if host == "filenook.example" else {}
        self.reply(text, TYPES[Path(name).suffix], headers=headers)

    # --- the third parties' own addresses ---
    def hit(self, query, cookies):
        """Analytics and the fingerprinting company only listen: no cookie is set here."""
        self.reply(GIF, "image/gif")

    def view(self, query, cookies):
        """The ad company's pixel: gives a new browser an ID, then sends it on to the company's second domain."""
        uid = cookies["ls_uid"].value if "ls_uid" in cookies else new_id("larkspan")
        self.reply(status=302, headers={
            "Location": f"https://idmatch.example/match?partner=larkspan&uid={uid}",
            "Set-Cookie": f"ls_uid={uid}; Max-Age={YEAR}; Path=/; Secure; HttpOnly; SameSite=None"})

    def match(self, query, cookies):
        """The second domain stores the same ID: cookie syncing."""
        self.reply(GIF, "image/gif", headers={
            "Set-Cookie": f"im_uid={query.get('uid', '')}; Max-Age={YEAR}; Path=/; Secure; HttpOnly; SameSite=None"})

    def win(self, query, cookies):
        uid = cookies["bw_id"].value if "bw_id" in cookies else new_id("bidwick")
        self.reply(GIF, "image/gif", headers={
            "Set-Cookie": f"bw_id={uid}; Max-Age={90 * 24 * 3600}; Path=/; Secure; HttpOnly; SameSite=None"})

    def do_GET(self):
        self.handle_one()

    def do_POST(self):
        self.handle_one(self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode())


class Server(ThreadingHTTPServer):
    daemon_threads = True

    def handle_error(self, request, client_address):  # a browser that hangs up early is not an error
        pass


tls = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
tls.load_cert_chain("/certs/site.pem", "/certs/site.key")
https = Server(("0.0.0.0", 443), Handler)
https.socket = tls.wrap_socket(https.socket, server_side=True, do_handshake_on_connect=False)
threading.Thread(target=https.serve_forever, daemon=True).start()
Server(("0.0.0.0", 80), Handler).serve_forever()
