"""The lab's desk: a real Chromium (left) and the evidence panel (right) on one virtual screen.

It keeps both windows open, tells the panel which pages were opened and which cookies the browser holds, and does
what the panel's buttons ask for. If a window is closed, it comes back by itself.
"""
import json
import os
import shutil
import subprocess
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import Error, sync_playwright

WIDTH, HEIGHT = map(int, os.environ["SCREEN"].split("x"))
SITE_WIDTH = round(WIDTH * 0.61)
PROFILES = Path("/tmp/profiles")
PAUSED, READY = Path("/tmp/paused"), Path("/tmp/ready")  # check.py needs the screen for itself; the desk is open
START = "http://start/"


def tell(path: str, data=None) -> None:
    urllib.request.urlopen(urllib.request.Request(f"http://panel{path}", json.dumps(data).encode(), method="POST"), timeout=5)


def reset() -> None:
    """The starting state: no browser running, an empty browser profile, an empty tracker log."""
    subprocess.run(["pkill", "-f", "/ms-playwright/"], check=False)
    time.sleep(0.5)
    shutil.rmtree(PROFILES, ignore_errors=True)
    tell("/reset")


class Desk:
    def __init__(self, play, block_cookies: bool = False, block_list: bool = False):
        site = PROFILES / "site"
        if not site.exists():
            # Chromium's own setting: 0 allows third-party cookies, 1 blocks them.
            (site / "Default").mkdir(parents=True)
            (site / "Default" / "Preferences").write_text(json.dumps({
                "profile": {"cookie_controls_mode": int(block_cookies), "block_third_party_cookies": block_cookies}}))
        blocker = []
        if block_list:  # from a copy: Chromium writes its index of the list next to it
            copy = shutil.copytree("/app/blocker", PROFILES / "blocker", dirs_exist_ok=True)
            blocker = [f"--load-extension={copy}", f"--disable-extensions-except={copy}"]
        self.jar, self.asked = None, None
        self.context = self.window(play, site, 0, SITE_WIDTH, HEIGHT / 720, blocker)
        self.context.on("page", lambda page: page.on("domcontentloaded", self.opened))
        self.page = self.context.pages[0]
        self.page.on("domcontentloaded", self.opened)
        panel = self.window(play, PROFILES / "panel", SITE_WIDTH, WIDTH - SITE_WIDTH, HEIGHT / 1080,
                            ["--app=http://panel/" + ("#blocking" if block_list else "")])
        self.panel = panel.pages[0]
        panel.expose_function("ask", self.ask)
        self.panel.locator("nav button").first.wait_for()
        self.page.goto(START)

    @staticmethod
    def window(play, profile: Path, x: int, width: int, scale: float, more: list[str]):
        # --test-type only hides the warning bar about running without Chromium's sandbox, as containers do.
        return play.chromium.launch_persistent_context(
            str(profile), headless=False, no_viewport=True, ignore_default_args=["--enable-automation", "--disable-extensions"],
            args=["--test-type", f"--force-device-scale-factor={scale}", f"--window-position={round(x / scale)},0",
                  f"--window-size={round(width / scale)},{round(HEIGHT / scale)}", *more])

    def ask(self, what: str) -> None:
        self.asked = what

    def opened(self, page) -> None:
        """Tell the panel which page opened and when it started to open (the browser's own clock)."""
        if ".example" in page.url:
            tell("/browser", {"kind": "page", "url": page.url, "t": page.evaluate("performance.timeOrigin") / 1000})

    def cookies(self) -> list[dict]:
        return [{k: c[k] for k in ("domain", "name", "value")} for c in self.context.cookies()]

    def wait(self, seconds: float) -> None:
        """Let time pass, keeping the panel's list of the browser's cookies current."""
        end = time.time() + seconds
        while True:
            jar = self.cookies()
            if jar != self.jar:
                if self.jar and not jar:
                    tell("/browser", {"kind": "cleared", "t": time.time()})
                self.jar = jar
                tell("/jar", jar)
            if time.time() >= end:
                return
            self.panel.wait_for_timeout(100)

    def stay_open(self) -> str:
        """Do what the panel's buttons ask, until one of them needs a new browser: that request."""
        while True:
            self.wait(0.2)
            asked, self.asked = self.asked, None
            if asked == "start page":
                self.context.pages[-1].goto(START)
            elif asked == "clear cookies":
                self.context.clear_cookies()
            elif asked:
                return asked


def main() -> None:
    PAUSED.unlink(missing_ok=True)
    blocking, fresh = False, True
    while True:
        if PAUSED.exists():
            blocking, fresh = False, True
            time.sleep(0.5)
            continue
        try:
            if fresh:
                reset()
                fresh = False
            with sync_playwright() as play:
                desk = Desk(play, blocking, blocking)
                READY.touch()
                asked = desk.stay_open()
            blocking = {"blocking on": True, "blocking off": False}.get(asked, blocking)
            fresh = True
        except (Error, OSError) as error:  # a window was closed: open the desk again, with the same profile
            print(f"opening the desk again: {str(error).splitlines()[0]}")
            time.sleep(1)


if __name__ == "__main__":
    main()
