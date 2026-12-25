"""The lab's desk: the app (left) and the flow worksheet (right), two real Chromium windows on one virtual screen.

It keeps both windows open and does what the worksheet's buttons ask for. If a window is closed, it comes back by
itself. Every change to a sheet is written to /work/sheets.json at once, and /work stays when the lab is stopped.
"""
import csv
import json
import os
import shutil
import subprocess
import time
from pathlib import Path

from playwright.sync_api import Error, sync_playwright

WIDTH, HEIGHT = map(int, os.environ["SCREEN"].split("x"))
SCALE = HEIGHT / 720  # everything is laid out on a 1280x720 screen and painted larger
APP_WIDTH = round(WIDTH * 0.39)
PROFILES, READY = Path("/tmp/profiles"), Path("/tmp/ready")
SHEETS, SAVED = Path("/work/sheets.json"), Path("/work/my-flows")
START, SHEET = "https://start.example/", "https://worksheet.example/"
COLUMNS = {"sender": "Sender", "recipient": "Recipient", "unnamed": "Recipient named?", "subject": "About whom",
           "info": "Information", "terms": "On what terms", "found": "Found in", "context": "Context",
           "norm": "What people expect here", "verdict": "Verdict", "decided": "Value that decided it", "problem": "Problem"}


def save(play, flows: list[dict], sheet: str, folder: Path = SAVED) -> None:
    """One sheet as a table (.csv, opens in any spreadsheet) and as a picture (.png): the drawing and the table."""
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / f"part-{sheet}.csv", "w", newline="", encoding="utf-8-sig") as file:  # -sig: Excel reads accents
        table = csv.writer(file)
        table.writerow(["Flow", *COLUMNS.values()])
        for i, flow in enumerate(flows, 1):
            table.writerow([i, *(("no" if flow["unnamed"] else "yes") if key == "unnamed" else flow.get(key, "") for key in COLUMNS)])
    browser = play.chromium.launch()
    page = browser.new_context(viewport={"width": 1500, "height": 800}, device_scale_factor=2).new_page()
    page.add_init_script(f"localStorage.setItem('sheet', {json.dumps(sheet)}); localStorage.setItem('flows-{sheet}', {json.dumps(json.dumps(flows))})")
    page.goto(SHEET + "?picture")
    page.wait_for_function("document.body.dataset.drawn")
    page.screenshot(path=folder / f"part-{sheet}.png", full_page=True)
    browser.close()


class Desk:
    def __init__(self, play):
        self.play, self.asked = play, []
        self.app = self.window("app", 0, APP_WIDTH, [])
        self.sheet = self.window("sheet", APP_WIDTH, WIDTH - APP_WIDTH, ["--app=" + SHEET]).pages[0]
        if SHEETS.exists():
            self.sheet.evaluate("kept => Object.assign(localStorage, kept)", json.loads(SHEETS.read_text()))
        self.sheet.context.expose_function("ask", self.asked.append)
        self.sheet.context.expose_function("keepSheets", self.keep)
        self.sheet.reload()
        self.sheet.locator("#tools button").first.wait_for()
        self.app.pages[0].goto(START)

    def window(self, name: str, left: int, width: int, more: list[str]):
        # --test-type only hides the warning bar about running without Chromium's sandbox, as containers do.
        return self.play.chromium.launch_persistent_context(
            str(PROFILES / name), headless=False, no_viewport=True, ignore_default_args=["--enable-automation"],
            args=["--test-type", f"--force-device-scale-factor={SCALE}", f"--window-position={round(left / SCALE)},0",
                  f"--window-size={round(width / SCALE)},{round(HEIGHT / SCALE)}", *more])

    @staticmethod
    def keep(sheets: dict) -> None:
        new = SHEETS.with_suffix(".new")
        new.write_text(json.dumps(sheets))
        new.replace(SHEETS)  # in one step, so a stop in the middle cannot leave half a file

    def place(self, left: int, width: int) -> None:
        here = self.sheet.context.new_cdp_session(self.sheet)
        window = here.send("Browser.getWindowForTarget")["windowId"]
        here.send("Browser.setWindowBounds", {"windowId": window, "bounds": {
            "left": round(left / SCALE), "top": 0, "width": round(width / SCALE), "height": round(HEIGHT / SCALE)}})
        here.detach()

    def stay_open(self) -> None:
        """Do what the worksheet's buttons ask, until a window is closed."""
        while self.app.pages:
            self.sheet.wait_for_timeout(100)
            while self.asked:
                what = self.asked.pop(0)
                if what == "start page":
                    self.app.pages[-1].goto(START)
                elif what == "full sheet":
                    self.place(0, WIDTH)
                elif what == "side by side":
                    self.place(APP_WIDTH, WIDTH - APP_WIDTH)
                elif what == "save":
                    sheet, flows = self.sheet.evaluate("[sheet, flows]")
                    save(self.play, flows, sheet)
                    self.sheet.evaluate("saved()")


def main() -> None:
    while True:
        subprocess.run(["pkill", "-f", "/ms-playwright/"], check=False)
        time.sleep(0.5)
        shutil.rmtree(PROFILES, ignore_errors=True)
        try:
            with sync_playwright() as play:
                desk = Desk(play)
                READY.touch()
                desk.stay_open()
        except (Error, OSError) as error:  # a window was closed: open the desk again, with the same sheets
            print(f"opening the desk again: {str(error).splitlines()[0]}")
        READY.unlink(missing_ok=True)
        time.sleep(1)


if __name__ == "__main__":
    main()
