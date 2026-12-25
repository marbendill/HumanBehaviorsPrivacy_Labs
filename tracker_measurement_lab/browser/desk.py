"""The lab's desk: a real Chrome on the virtual screen and, below it, a bar with the lab's two buttons.

Both buttons close Chrome, delete everything it stored and start the servers' counters over. Only the settings of the
developer tools are carried over (Disable cache, the columns of the Network panel), so you set them once. If the
Chrome window is closed, it comes back by itself.
"""
import json
import os
import shutil
import subprocess
import tkinter
from pathlib import Path

import servers

WIDTH, HEIGHT = map(int, os.environ["SCREEN"].split("x"))
BAR = 48  # pixels at the bottom of the screen
SCALE = 1.5  # makes the page and the developer tools large enough to read in a browser window on your computer
PROFILES = Path("/tmp/profiles")
READY = Path("/tmp/ready")  # the desk is open
PAUSED, FREE = Path("/tmp/paused"), Path("/tmp/free")  # check.py needs the browser for itself; the desk has closed its own
START = "http://start/"
KEPT = ("cache-disabled", "network-log-columns", "data-grid-network-log-column-weights")
BOOKMARKS = {"Start page": START, "Domain owners": "http://start/owners", "Extensions": "chrome://extensions/"}

# --use-angle and --enable-unsafe-swiftshader: graphics without a graphics card. The first two only hide warning bars:
# that Chrome runs without its own sandbox, as containers do, and that this version is made for testing.
FLAGS = ["--test-type", "--disable-infobars", "--no-first-run", "--no-default-browser-check", "--password-store=basic", "--disable-sync",
         "--disable-background-networking", "--disable-component-update", "--disable-search-engine-choice-screen",
         "--disable-features=Translate,OptimizationHints,MediaRouter", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"]


def blocker_flags() -> list[str]:
    """The blocker, from a copy: Chrome writes its index of the list next to it."""
    copy = shutil.copytree("/app/blocker", PROFILES / "blocker", dirs_exist_ok=True)
    return [f"--load-extension={copy}", f"--disable-extensions-except={copy}"]


def close_chrome() -> None:
    subprocess.run(["pkill", "-f", "/ms-playwright/.*--user-data-dir"], check=False)
    for _ in range(50):
        if subprocess.run(["pgrep", "-f", "/ms-playwright/.*--user-data-dir"], capture_output=True).returncode:
            return
        subprocess.run(["sleep", "0.1"])
    subprocess.run(["pkill", "-9", "-f", "/ms-playwright/"], check=False)


def new_profile(folder: Path, tools: dict) -> None:
    """An empty profile. Third-party cookies are allowed, as in a normal Chrome window."""
    settings = {"currentDockState": '"right"', "help.show-release-note": "false", "network-log-show-overview": "false",
                "data-grid-network-log-column-weights": json.dumps({"name": 16, "status": 6, "domain": 17, "type": 8, "initiator": 9, "size": 9, "time": 6}),
                "inspector-view.split-view-state": json.dumps({"vertical": {"size": round(WIDTH * 0.66 / SCALE)}}), **tools}
    (folder / "Default").mkdir(parents=True)
    (folder / "Default" / "Preferences").write_text(json.dumps({
        "devtools": {"preferences": settings, "synced_preferences_sync_disabled": settings},
        "bookmark_bar": {"show_on_all_tabs": True, "show_apps_shortcut": False},
        "profile": {"cookie_controls_mode": 0, "block_third_party_cookies": False}}))
    marks = [{"type": "url", "id": str(n), "name": name, "url": url} for n, (name, url) in enumerate(BOOKMARKS.items(), 10)]
    (folder / "Default" / "Bookmarks").write_text(json.dumps({"version": 1, "roots": {
        "bookmark_bar": {"type": "folder", "id": "1", "name": "Bookmarks bar", "children": marks},
        "other": {"type": "folder", "id": "2", "name": "Other bookmarks", "children": []},
        "synced": {"type": "folder", "id": "3", "name": "Mobile bookmarks", "children": []}}}))


def tools_settings(folder: Path) -> dict:
    """What you set in the developer tools, from the profile that is about to be deleted."""
    try:
        devtools = json.loads((folder / "Default" / "Preferences").read_text())["devtools"]
    except (OSError, ValueError, KeyError):
        return {}
    found = {**devtools.get("preferences", {}), **devtools.get("synced_preferences_sync_disabled", {})}
    return {k: v for k, v in found.items() if k in KEPT}


class Desk:
    def __init__(self):
        self.chrome, self.blocker, self.profile = None, False, PROFILES / "site"
        self.root = tkinter.Tk()
        self.root.overrideredirect(True)
        self.root.geometry(f"{WIDTH}x{BAR}+0+{HEIGHT - BAR}")
        self.root.configure(bg="#13475E")
        self.buttons = []
        for text, blocker in (("Start over", False), ("Start over with the blocker", True)):
            button = tkinter.Button(self.root, text=text, font=("Lato", 15, "bold"), bg="#EAF2F2", fg="#0B2C3B", relief="flat",
                                    padx=18, pady=2, command=lambda b=blocker: self.start_over(b))
            button.pack(side="left", padx=(12, 0), pady=6)
            self.buttons.append(button)
        self.said = tkinter.Label(self.root, font=("Lato", 15), bg="#13475E", fg="#FFFFFF")
        self.said.pack(side="right", padx=18)

    def say(self, text: str, busy: bool = False) -> None:
        self.said.configure(text=text)
        for button in self.buttons:
            button.configure(state="disabled" if busy else "normal")
        self.root.update()

    def start_over(self, blocker: bool) -> None:
        self.say("Starting over...", busy=True)
        close_chrome()
        tools = tools_settings(self.profile)
        shutil.rmtree(PROFILES, ignore_errors=True)
        servers.reset()
        new_profile(self.profile, tools)
        self.blocker = blocker
        self.open()
        self.root.update()  # clicks made while it was busy do nothing
        self.say("Blocker: ON (a list of 5 domains)" if blocker else "Blocker: off")

    def open(self) -> None:
        binary = next(Path("/ms-playwright").glob("chromium-*/chrome-linux*/chrome"))
        self.chrome = subprocess.Popen(
            [str(binary), f"--user-data-dir={self.profile}", "--no-sandbox", *FLAGS, f"--force-device-scale-factor={SCALE}",
             "--window-position=0,0", f"--window-size={round(WIDTH / SCALE)},{round((HEIGHT - BAR) / SCALE)}",
             *(blocker_flags() if self.blocker else []), START], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def tick(self) -> None:
        if PAUSED.exists():
            if self.chrome:
                self.say("The check is running. Please wait...", busy=True)
                close_chrome()
                self.chrome = None
            FREE.touch()
        elif not self.chrome:  # the check is done
            self.start_over(False)
        elif self.chrome.poll() is not None:  # the window was closed
            self.open()
        self.root.after(500, self.tick)


if __name__ == "__main__":
    desk = Desk()
    desk.start_over(False)
    READY.touch()
    desk.tick()
    desk.root.mainloop()
