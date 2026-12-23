"""Checks that the lab works and that it is cut off. Each check drives the lab's own browser, the way you would,
and compares what the tracker received and what the browser holds with what should happen.

    docker compose exec browser check

It starts the lab over before and after, so your own log and cookies are gone when it is done.
"""
import json
import re
import socket
import sys
import time
import urllib.request

from playwright.sync_api import sync_playwright

from desk import PAUSED, START, Desk, reset

ID = r"\w{8}"
failed = 0


def report(what: str, good, got: str) -> None:
    global failed
    print(f"{'PASS' if good else 'FAIL'}  {what}")
    if not good:
        failed += 1
        print("      got: " + got.replace("\n", "\n           "))


def evidence(desk: Desk) -> str:
    """What the tracker received and what the browser holds, as text."""
    lines = []
    for e in json.load(urllib.request.urlopen("http://panel/log", timeout=5))["log"]:
        if e["kind"] == "request":
            said = "".join(f" {k}={e['sent'][k]!r}" for k in ("event", "button", "page", "value") if k in e["sent"])
            lines.append(f"{e['method']} {e['host']}{e['path']} from={e['referer'] or '-'} in={e['cookie'] or '-'} set={e['setCookie'] or '-'}{said}")
        else:
            lines.append(f"[{e['kind']}] {e.get('url', '')}".strip())
    lines.append(f"address: {desk.page.url}")
    lines.append("cookies: " + (" ".join(f"{c['domain']}:{c['name']}={c['value']}" for c in desk.cookies()) or "none"))
    return "\n".join(lines)


def visit(desk: Desk, link: str, wait_for: str) -> None:
    desk.page.goto(START)
    desk.page.click(link)
    desk.page.locator(wait_for).wait_for()
    desk.wait(1.5)


def two_sites(desk: Desk) -> None:
    visit(desk, "#site-a", "text=City opens its new library")
    visit(desk, "#site-b", "text=Desk lamps")


def article(desk: Desk) -> None:
    visit(desk, "#article", "#guide")
    desk.page.click("#guide")
    desk.wait(1)
    desk.page.click("#ad")
    desk.page.locator("text=Warm light, no flicker").wait_for()
    desk.wait(1)


def readout(desk: Desk) -> None:
    visit(desk, "#site-a", "text=City opens its new library")
    visit(desk, "#readout", "text=one test image read")
    desk.context.clear_cookies()
    desk.wait(1)
    desk.page.reload()
    desk.page.locator("text=one test image read").wait_for()
    desk.wait(1)


def everything(desk: Desk) -> None:
    two_sites(desk)
    article(desk)


# what it shows, the steps, third-party cookies blocked, list blocker on, what the evidence must look like
STORIES = [
    ("one tracker cookie follows the browser across two sites", two_sites, False, False,
     rf"GET tracker\.example/pixel\.gif from=https://news\.example/ in=- set=uid=({ID})\n[\s\S]*"
     rf"GET tracker\.example/pixel\.gif from=https://shop\.example/ in=uid=\1 set=-\n[\s\S]*cookies: tracker\.example:uid=\1\s*$"),
    ("the pixel reports the button press, and the click ID lands in the shop's own cookie", article, False, False,
     r"POST tracker\.example/event from=https://news\.example/ .*event='Button press' button='Email me the migraine guide' "
     r"page='Living with migraines'\n[\s\S]*address: https://shop\.example/offer\?clickid=(\w{10})\ncookies: .*shop\.example:_clickid=\1\b"),
    ("the fingerprint stays the same after the cookies are cleared", readout, False, False,
     rf"POST tracker\.example/readout from=https://news\.example/ in=uid={ID} set=- value='(\w{{16}})'\n\[cleared\]\n.*\n"
     r"POST tracker\.example/readout from=https://news\.example/ in=- set=- value='\1'\n[\s\S]*cookies: none\s*$"),
    ("with only third-party cookies blocked, the tracker is still asked but gets no ID back", two_sites, True, False,
     rf"GET tracker\.example/pixel\.gif from=https://news\.example/ in=- set=uid=({ID})\n[\s\S]*"
     rf"GET tracker\.example/pixel\.gif from=https://shop\.example/ in=- set=uid=(?!\1){ID}\n[\s\S]*cookies: none\s*$"),
    ("with blocking on, tracker.example gets nothing, but the CNAME and the click ID get through", everything, True, True,
     r"^(?![\s\S]* tracker\.example/)(?![\s\S]*uid=)[\s\S]*\] https://news\.example/\nGET metrics\.news\.example/collect "
     r"from=https://news\.example/ in=- set=-\n[\s\S]*address: https://shop\.example/offer\?clickid=(\w{10})\n"
     r"cookies: shop\.example:_clickid=\1\s*$"),
]


def works() -> None:
    name, aliases, addresses = socket.gethostbyname_ex("metrics.news.example")
    got = f"{aliases} {name} {addresses}"
    report("metrics.news.example is another name for tracker.example",
           name == "tracker.example" and "metrics.news.example" in aliases, got)
    with sync_playwright() as play:
        for what, steps, cookies, blocker, expect in STORIES:
            reset()
            desk = Desk(play, cookies, blocker)
            desk.wait(1)
            steps(desk)
            got = evidence(desk)
            report(what, re.search(expect, got), got)


def cut_off() -> None:
    try:
        socket.create_connection(("1.1.1.1", 80), timeout=5).close()
        got = "connected"
    except OSError:
        got = ""
    report("the lab's browser cannot reach the internet", not got, got)
    for name in ("example.com", "host.docker.internal"):
        try:
            got = str(socket.gethostbyname(name))
        except OSError:
            got = ""
        report(f"the name {name} does not exist in the lab", not got, got)
    routes = [line.split() for line in open("/proc/net/route").readlines()[1:]]
    report("the lab's browser has no route out", all(r[1] != "00000000" for r in routes), str(routes))


PAUSED.touch()
try:
    print("== the lab works (watch the lab's screen: the browser drives itself)")
    works()
    print("== the lab is cut off")
    cut_off()
    reset()
finally:
    PAUSED.unlink(missing_ok=True)
print(f"{failed} check(s) failed" if failed else "all checks passed")
sys.exit(1 if failed else 0)
