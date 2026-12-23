"""The tracker, and the evidence panel that shows what it received.

https://tracker.example (and https://metrics.news.example, the same server through a CNAME):
  GET /pixel.gif   an invisible image: gives a browser without an ID cookie a new ID
  GET /pixel.js    the pixel script a page loads
  POST /event      what the pixel script reports (also gives a new ID when there is none)
  POST /readout    the browser features a practice page read; no cookie is set
  GET /collect     the request a page sends to the site's own name; no cookie is set
http://panel: the evidence panel. The rows are this server's log. The lab's browser also reports two things about
itself: the page it opened, and the cookies it holds now.
"""
import json
import secrets
import threading
import time
from http.cookies import SimpleCookie

from web import Handler, serve

GIF = bytes.fromhex("47494638396101000100800000000000ffffff21f90401000000002c00000000010001000002024401003b")
log, jar, lock = [], [], threading.Lock()


def add(entry: dict) -> None:
    with lock:
        log.append({"t": time.time(), **entry})
        log.sort(key=lambda e: e["t"])  # a page is reported with the time it started to open


class Tracker(Handler):
    def received(self, set_id: bool, text: str = "") -> dict:
        """Log this request as it came in; the headers of the answer."""
        cookie = self.headers.get("Cookie", "")
        new = f"uid={secrets.token_hex(4)}" if set_id and "uid" not in SimpleCookie(cookie) else ""
        try:
            sent = json.loads(text) if text else {}
        except ValueError:
            sent = {"text": text}
        add({"kind": "request", "method": self.command, "host": self.site, "path": self.path,
             "referer": self.headers.get("Referer", ""), "cookie": cookie, "setCookie": new, "sent": sent})
        return {"Set-Cookie": f"{new}; Max-Age=31536000; Path=/; Secure; HttpOnly; SameSite=None"} if new else {}

    def do_GET(self):
        if self.site == "panel":
            if self.path == "/log":
                with lock:
                    return self.reply(json.dumps({"log": log, "jar": jar}), "application/json")
            return self.page("panel.html") if self.path == "/" else self.reply(status=404)
        if self.path == "/pixel.gif":
            return self.reply(GIF, "image/gif", headers=self.received(set_id=True))
        if self.path == "/pixel.js":
            self.received(set_id=False)
            return self.page("pixel.js")
        if self.path == "/collect":
            self.received(set_id=False)
            return self.reply(GIF, "image/gif")
        self.reply(status=404)

    def do_POST(self):
        global jar
        text = self.body().decode()
        if self.site == "panel":
            if self.path == "/reset":
                with lock:
                    log.clear()
                    jar = []
            elif self.path == "/jar":
                jar = json.loads(text)
            elif self.path == "/browser":
                add(json.loads(text))
            return self.reply()
        if self.path in ("/event", "/readout"):
            return self.reply(headers=self.received(set_id=self.path == "/event", text=text))
        self.reply(status=404)


serve(Tracker)
