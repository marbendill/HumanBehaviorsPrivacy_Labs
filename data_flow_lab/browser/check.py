"""Checks that the lab works and that it is cut off. It reads the app's pages and fills in a worksheet the way you
would, in a hidden browser of its own, so your sheets and the lab's screen stay as they are.

    docker compose exec browser check
"""
import csv
import socket
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import Error, sync_playwright

from desk import READY, SHEET, START, save

APP, PHONE = "https://stallfinch.example", "https://phone.example"
failed = 0

# The five flows of the guide's Part 1: sender, recipient, about whom, information, on what terms, found in
FLOWS = [
    ("Driver", "StallFinch app", "Driver", "Name, email, plate, permit", "To set up the account", "Policy 1"),
    ("Driver", "StallFinch app", "Driver", "Phone location", "Only while the app is open", "Policy 2"),
    ("StallFinch app", "Campus Parking Office", "Driver", "Plate, arrive and leave times", "To check permits and time limits", "Policy 3"),
    ("StallFinch app", "Student Success Office", "Driver", "Arrive and leave times", "To find students who may miss class", "Policy 4"),
    ("StallFinch app", "Trusted partners", "Driver", "Visits", "To improve your experience", "Policy 5"),
]


def report(what: str, good, got) -> None:
    global failed
    print(f"{'PASS' if good else 'FAIL'}  {what}")
    if not good:
        failed += 1
        print("      got: " + str(got).replace("\n", "\n           "))


def text(page, url: str) -> str:
    page.goto(url)
    return page.locator("main").inner_text()


def app(page) -> None:
    said = text(page, START) + text(page, f"{APP}/policy")
    parts = page.locator("h2").count()
    report("the start page and the app's policy open, and the policy has its six parts",
           "were made up for this lab" in said and parts == 6, said)
    text(page, f"{APP}/signup")
    page.locator("button").click()
    page.wait_for_timeout(1000)  # long enough for the next page to open, if it were going to
    before = page.url
    page.locator("#agree").click()
    page.locator("button").click()
    report("there is no account without the tick in the one box",
           before.endswith("/signup") and page.locator("text=You are parked in Lot C").count() == 1, before)
    text(page, f"{APP}/settings")
    switches = [box.is_checked() for box in page.locator(".row input").all()]
    report("the settings page has four switches, all on", switches == [True] * 4, switches)
    said = text(page, PHONE)
    report("the phone's page of permissions opens", said.count("llowed") == 4, said)


def rows(page) -> list[list[str]]:
    return page.evaluate("[...document.querySelectorAll('#table tbody tr')].map((r) => [...r.children].map((c) => c.textContent))")


def worksheet(page, play) -> None:
    page.goto(SHEET)
    page.fill("#write [name=info]", "Phone location")
    page.click("#save")
    said = page.locator("#message").inner_text()
    report("the worksheet refuses a kind of data on its own",
           said == "Not a flow yet. Missing: sender, recipient, about whom, on what terms.", said)
    for flow in FLOWS:
        for name, value in zip(("sender", "recipient", "subject", "info", "terms", "found"), flow):
            page.fill(f"#write [name={name}]", value)
        if flow[1] == "Trusted partners":
            page.check("#write [name=unnamed]")
        page.click("#save")
    drawn = page.evaluate("""[document.querySelectorAll('#diagram svg > path').length, document.querySelectorAll('#diagram .node').length,
        [...document.querySelectorAll('#diagram .node.unnamed')].map((n) => n.textContent).join()]""")
    report("it draws five flows between five boxes, and the unnamed recipient is dashed", drawn == [5, 5, "Trusted partners"], drawn)
    page.click("#flow3 i")
    page.fill("#judge [name=context]", "Campus parking")
    page.fill("#judge [name=norm]", "Officers check who is parked, and for how long")
    page.click("[data-verdict='fits']")
    page.click("#close")
    kept = rows(page)[2]
    page.click("[data-sheet='2']")
    other = rows(page)
    page.click("[data-sheet='1']")
    page.reload()
    page.locator("#flow3").wait_for()
    again = rows(page)
    report("it keeps a verdict, and the Part 2 sheet is a sheet of its own", "fits" in kept and other == [] and len(again) == 5 and again[2] == kept, (kept, other, again))
    with tempfile.TemporaryDirectory() as folder:
        save(play, page.evaluate("flows"), "1", Path(folder))
        table = list(csv.reader(open(Path(folder) / "part-1.csv", encoding="utf-8-sig")))
        picture = (Path(folder) / "part-1.png").stat().st_size
    report("Save writes a table and a picture", len(table) == 6 and table[5][3] == "no" and table[3][10] == "fits" and picture > 20_000, (table, picture))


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
    report("the lab's browser has no route out", all(r[1] != "00000000" for r in routes), routes)


print("== the lab works")
report("the lab's screen is on, with its two windows open", READY.exists(), "not ready: wait ten seconds and run the check again")
with sync_playwright() as play:
    browser = play.chromium.launch()
    try:
        page = browser.new_context(viewport={"width": 1280, "height": 720}).new_page()
        page.set_default_timeout(20_000)
        app(page)
        page.set_viewport_size({"width": 780, "height": 680})
        worksheet(page, play)
    except Error as error:
        report("the pages answer in time", False, error)
    browser.close()
print("== the lab is cut off")
cut_off()
print(f"{failed} check(s) failed" if failed else "all checks passed")
sys.exit(1 if failed else 0)
