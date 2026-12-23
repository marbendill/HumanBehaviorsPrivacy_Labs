"""The two practice sites. `site.py news` also serves the lab's start page.

The click ID: news.example writes a new one into its ad link each time the page is served. shop.example, the
advertiser, reads it from the address and stores it in its own first-party cookie, in its own response.
"""
import re
import secrets
import sys
from urllib.parse import parse_qs, urlsplit

from web import Handler, serve

PAGES = {
    "start": {"/": "start.html"},
    "news": {"/": "news.html", "/article": "article.html", "/readout": "readout.html", "/readout.js": "readout.js"},
    "shop": {"/": "shop.html", "/offer": "offer.html"},
}


class Site(Handler):
    def do_GET(self):
        url = urlsplit(self.path)
        site = self.site.removesuffix(".example")
        if url.path == "/site.css":
            return self.page("site.css")
        name = PAGES.get(site, {}).get(url.path)
        if site not in SITES or not name:
            return self.reply("not here", status=404)
        headers = {}
        click_id = parse_qs(url.query).get("clickid", [""])[0]
        if name == "offer.html" and re.fullmatch(r"\w{1,40}", click_id):
            headers["Set-Cookie"] = f"_clickid={click_id}; Max-Age=7776000; Path=/; Secure; SameSite=Lax"
        self.page(name, headers, NEW_CLICK_ID=secrets.token_hex(5))


SITES = {"news": ("news", "start"), "shop": ("shop",)}[sys.argv[1]]
serve(Site)
