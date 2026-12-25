"""Checks that the lab works and that it is cut off. Each check drives the lab's own Chrome, reads what the servers
received and what the browser stored, and compares that with what should happen.

    docker compose exec browser check

It starts the lab over before and after, so your own visits and cookies are gone when it is done.
"""
import re
import shutil
import socket
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

import servers
from desk import FLAGS, FREE, PAUSED, PROFILES, START, blocker_flags

A, B = "https://recipes.example/", "https://trails.example/"
BLOCKED = "fetch('https://bidwick.example/', {mode: 'no-cors'}).then(() => false, () => true)"
failed = 0


def report(what: str, good, got: str) -> None:
    global failed
    print(f"{'PASS' if good else 'FAIL'}  {what}")
    if not good:
        failed += 1
        print("      got: " + got.replace("\n", "\n           "))


def evidence(browser) -> str:
    """What the servers received and what the browser holds, as text."""
    lines = [f"load {line}" for line in servers.tally()]
    lines += [f"{r['method']} {r['host']}{r['path']} in={r['cookie'] or '-'} sent={r['sent'] or '-'}" for r in servers.log()]
    for c in sorted(browser.cookies(), key=lambda c: (c["domain"], c["name"])):
        life = "session" if c["expires"] < 0 else f"{(c['expires'] - time.time()) / 86400:.0f} days"
        lines.append(f"cookie {c['domain']} {c['name']}={c['value']} {life}")
    return "\n".join(lines)


def wait_for(true, what: str, seconds: int = 60) -> None:
    end = time.time() + seconds
    while not true():
        if time.time() > end:
            print(f"      waited {seconds} seconds for {what}")
            return
        time.sleep(0.1)


def visits(play, pages: list, blocker: bool = False) -> str:
    """Load the pages one after another, starting from nothing. None in the list means: a new, empty browser."""
    servers.reset()
    browser = None
    for page in [None, *pages]:
        if page is None:
            if browser:
                browser.close()
            shutil.rmtree(PROFILES, ignore_errors=True)
            browser = play.chromium.launch_persistent_context(
                str(PROFILES / "check"), headless=False, no_viewport=True,
                ignore_default_args=["--enable-automation", "--disable-extensions"],
                args=[*FLAGS, *(blocker_flags() if blocker else [])], timeout=120_000)
            browser.set_default_timeout(120_000)
            if blocker:
                browser.pages[0].goto(START)
                wait_for(lambda: browser.pages[0].evaluate(BLOCKED), "the blocker to load its list")
                servers.reset()
        else:
            before = len(servers.log())
            browser.pages[0].goto(page, wait_until="load")  # every picture and script of the page has arrived
            if page == B and not blocker:  # the fingerprint is worked out after that, on a slow computer much later
                wait_for(lambda: any(r["path"] == "/report" for r in servers.log()[before:]), "the fingerprinting script's report")
            time.sleep(1)  # room for a request that should not be there
    got = evidence(browser)
    browser.close()
    return got


ID = r"[0-9a-f]{16}"
# what it shows, the pages, with the blocker, what the evidence must look like
STORIES = [
    ("site A: 13 requests, 8 of them to 4 other domains", [A], False,
     r"^load recipes\.example: 13 requests received, 8 by other domains: filenook\.example 2, idmatch\.example 1, larkspan\.example 3, tallowick\.example 2\n"),
    ("site A again: a fifth domain joins, and the two shared files come from the browser's own copy", [A, A], False,
     r"^load .*\nload recipes\.example: 12 requests received, 7 by other domains: bidwick\.example 1, idmatch\.example 1, larkspan\.example 3, tallowick\.example 2\n"),
    ("site B: 12 requests, 6 of them to 3 other domains, and 2 more to an alias of the analytics company", [B], False,
     r"^load trails\.example: 12 requests received, 6 by other domains: idmatch\.example 1, larkspan\.example 3, printmoss\.example 2\n"
     r"[\s\S]*GET stats\.trails\.example/count\.js [\s\S]*GET stats\.trails\.example/hit\.gif\?"),
    ("the ad company gets the same ID on both sites, the analytics company a different one", [A, B], False,
     rf"GET larkspan\.example/view\?site=recipes\.example in=- [\s\S]*GET larkspan\.example/view\?site=trails\.example in=ls_uid=({ID}) "
     rf"[\s\S]*cookie idmatch\.example im_uid=\1 365 days\ncookie larkspan\.example ls_uid=\1 365 days\n"
     rf"cookie recipes\.example tw_id=({ID}) 400 days\ncookie recipes\.example units=metric session\ncookie trails\.example tw_id=(?!\2){ID} 400 days$"),
    ("a new, empty browser gets a new ad ID, but the fingerprint is the same number", [B, None, B], False,
     rf'match\?partner=larkspan&uid=({ID}) [\s\S]*"device":"({ID})"[\s\S]*match\?partner=larkspan&uid=(?!\1){ID} [\s\S]*"device":"\2"'),
    ("with the blocker, site A still reaches 1 other domain and site B none, but the alias gets through", [A, B], True,
     r"^load recipes\.example: 7 requests received, 2 by other domains: filenook\.example 2\nload trails\.example: 6 requests received, 0 by other domains: none\n"
     rf"[\s\S]*GET stats\.trails\.example/hit\.gif\?[\s\S]*cookie trails\.example tw_id={ID} 400 days$"),
]


def works() -> None:
    name, aliases, addresses = socket.gethostbyname_ex("stats.trails.example")
    report("stats.trails.example is another name for tallowick.example",
           name == "tallowick.example" and "stats.trails.example" in aliases, f"{aliases} {name} {addresses}")
    with sync_playwright() as play:
        for what, pages, blocker, expect in STORIES:
            got = visits(play, pages, blocker)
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
    routes = [line.split() for line in Path("/proc/net/route").read_text().splitlines()[1:]]
    report("the lab's browser has no route out", all(r[1] != "00000000" for r in routes), str(routes))


if __name__ == "__main__":
    FREE.unlink(missing_ok=True)
    PAUSED.touch()
    try:
        wait_for(FREE.exists, "the desk to close its own Chrome")
        print("== the lab works (watch the lab's screen: the browser drives itself)")
        works()
        print("== the lab is cut off")
        cut_off()
    finally:
        PAUSED.unlink(missing_ok=True)
    print(f"{failed} check(s) failed" if failed else "all checks passed")
    sys.exit(1 if failed else 0)
