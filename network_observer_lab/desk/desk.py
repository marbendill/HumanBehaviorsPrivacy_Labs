"""The lab's screen: a real Wireshark window on the left and a real browser on the right.

It keeps both open. Close one of them and it comes back a few seconds later as new: the browser without cookies, remembered
names or settings, Wireshark without its old capture.
"""
import json
import os
import shutil
import subprocess
import time
from pathlib import Path

WIDTH, HEIGHT = map(int, os.environ["SCREEN"].split("x"))
SPLIT, BAR = round(WIDTH * 0.63), 24  # Wireshark's share of the screen; the height of Wireshark's title bar
HOME = Path.home()
PROFILE, SETTINGS = HOME / "browser-profile", HOME / ".config" / "wireshark"
START = "file:///app/start.html"
PAUSED, READY = Path("/tmp/paused"), Path("/tmp/ready")  # check.py needs the screen for itself; both windows are open
ENV = {**os.environ, "XDG_RUNTIME_DIR": "/tmp"}
# A real browser talks to its maker in the background (updates, spelling lists, form hints). That is switched off here, so
# the capture holds only what you did. A capture on your own computer shows a lot more.
QUIET = ["--disable-background-networking", "--disable-component-update", "--disable-sync", "--disable-default-apps",
         "--disable-domain-reliability", "--no-first-run", "--no-default-browser-check", "--no-pings", "--disable-infobars",
         "--disable-features=AutofillServerCommunication,OptimizationHints,MediaRouter,Translate",
         "--host-resolver-rules=MAP *.gvt1.com ~NOTFOUND, MAP *.googleapis.com ~NOTFOUND, MAP *.google.com ~NOTFOUND"]


def start(*command) -> subprocess.Popen:
    return subprocess.Popen(command, env=ENV, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)


def windows(name: str) -> list[str]:
    """The windows whose class holds this name."""
    done = subprocess.run(["wmctrl", "-lx"], capture_output=True, text=True)
    return [line.split()[0] for line in done.stdout.splitlines() if name in line.split()[2].lower()]


def place(name: str, x: int, width: int, height: int) -> None:
    """Wait for a program's window and put it in its half of the screen."""
    for _ in range(300):
        if found := windows(name):
            time.sleep(0.5)
            subprocess.run(["wmctrl", "-ir", found[0], "-b", "remove,maximized_vert,maximized_horz"], check=False)
            subprocess.run(["wmctrl", "-ir", found[0], "-e", f"0,{x},0,{width},{height}"], check=False)
            return
        time.sleep(0.2)


def browser(dns_server: str = "", port: int = 0) -> None:
    """A browser with an empty profile. check.py may give it an encrypted name server, and a port to ask which page is open."""
    shutil.rmtree(PROFILE, ignore_errors=True)
    # No guesses about the next page, no search suggestions: both would add traffic nobody asked for.
    (PROFILE / "Default").mkdir(parents=True)
    (PROFILE / "Default" / "Preferences").write_text(json.dumps(
        {"search": {"suggest_enabled": False}, "net": {"network_prediction_options": 2},
         "browser": {"enable_spellchecking": False}, "spellcheck": {"dictionaries": []}}))
    if dns_server:
        (PROFILE / "Local State").write_text(json.dumps({"dns_over_https": {"mode": "secure", "templates": dns_server}}))
    # --test-type only hides the warning bar about running without the browser's sandbox, as containers do.
    start("chromium", f"--user-data-dir={PROFILE}", "--no-sandbox", "--test-type", "--password-store=basic", *QUIET,
          *([f"--remote-debugging-port={port}"] if port else []), START)
    place("chromium", SPLIT, WIDTH - SPLIT, HEIGHT)


def wireshark() -> None:
    shutil.rmtree(SETTINGS, ignore_errors=True)
    shutil.copytree("/app/wireshark", SETTINGS)
    # The list of network interfaces shows eth0 only: the others carry nothing here.
    listed = subprocess.run(["dumpcap", "-D"], capture_output=True, text=True).stdout.splitlines()
    others = [line.split(". ", 1)[1].split()[0] for line in listed if ". " in line]
    with open(SETTINGS / "preferences", "a") as settings:
        settings.write("capture.devices_hide: " + ",".join(name for name in others if name != "eth0") + "\n")
    start("wireshark")
    place("wireshark", 0, SPLIT, HEIGHT - BAR)


def stop(program: str) -> None:
    """Ask a program to close, wait until it has, and insist after five seconds."""
    for tries in range(50):
        if subprocess.run(["pkill", *(["-9"] if tries > 25 else []), "-f", program], check=False).returncode:
            return
        time.sleep(0.2)


BROWSER, WIRESHARK = "/chromium/chromium", "bin/(wireshark|dumpcap)|^wireshark"


def close_all() -> None:
    stop(BROWSER)
    stop(WIRESHARK)
    for old in Path("/tmp").glob("wireshark_*"):
        old.unlink()


def main() -> None:
    PAUSED.unlink(missing_ok=True)
    close_all()
    while True:
        if not PAUSED.exists():
            if not windows("wireshark"):
                stop(WIRESHARK)
                wireshark()
            if not windows("chromium"):
                stop(BROWSER)
                browser()
            READY.touch()
        time.sleep(1)


if __name__ == "__main__":
    main()
