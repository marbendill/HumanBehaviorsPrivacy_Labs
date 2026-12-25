"""The lab's own check.

    check          does the lab work, and is it cut off?
    check files    do your Part 2 files load, and is everything in them? (Not: are your answers right.)
"""
import csv
import math
import socket
import subprocess
import sys
import tempfile
from pathlib import Path

HOME, LAB = Path("/home/lab"), Path("/opt/lab")
failed = 0


def report(ok, text, hint=""):
    global failed
    failed += not ok
    print("PASS " if ok else "FAIL ", text)
    if not ok and hint:
        print("      ", hint)


def run(folder, command):
    done = subprocess.run(command, shell=True, cwd=folder, capture_output=True, text=True)
    return done.stdout + done.stderr


def the_lab():
    print("== the lab works")
    with tempfile.TemporaryDirectory() as folder:  # on fresh copies, so nothing of yours is touched
        run(folder, f"cp {LAB}/programs/* . && mkdir work")
        report(run(folder, "python3 make_riders.py | cmp - riders.csv && echo same") == "same\n",
               "the riders of Part 1 are the same as in this guide")
        report("our estimate   15.40%" in run(folder, "python3 survey.py 1"), "the survey with seed 1 gives 15.40%")
        report(run(folder, "python3 test_dp.py").endswith("all checks passed\n"),
               "the coins and the noise behave the way the formulas say")
        table = run(folder, "python3 sweep.py | tee work/sweep.csv")
        report("\n1,0.228,4.060\n" in table, "the experiment gives the numbers in this guide")
        run(folder, "python3 plot.py < work/sweep.csv")
        report(is_png(Path(folder, "work/sweep.png")), "the lab can draw a plot")
        report(run(folder, "python3 opendp_look.py").count("epsilon 1.0") == 2, "OpenDP runs")
    with open(HOME / "part2/members.csv") as file:
        rows = list(csv.DictReader(file))
    report(len(rows) == 1500 and list(rows[0]) == ["member", "books", "kept_book"], "part2/members.csv loads: 1500 rows")
    try:
        with tempfile.NamedTemporaryFile(dir=HOME / "work"):
            saved = True
    except OSError:
        saved = False
    report(saved, "the lab can save files in your work folder",
           "On your own computer, in the differential_privacy_lab folder, run: chmod -R a+rwX work")

    print("== the lab is cut off")
    try:
        socket.create_connection(("1.1.1.1", 80), 3).close()
        out = True
    except OSError:
        out = False
    report(not out, "the lab cannot reach the internet")
    for name in ("example.com", "host.docker.internal"):
        try:
            found = bool(socket.getaddrinfo(name, 80))
        except OSError:
            found = False
        report(not found, f"the name {name} does not exist in the lab")
    report(len(Path("/proc/net/route").read_text().splitlines()) == 1, "the lab has no route out")
    print("all checks passed" if not failed else f"{failed} checks failed: see Troubleshooting in the guide")


def is_png(path):
    return path.is_file() and path.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"


def number(text):
    try:
        return float(text) if math.isfinite(float(text)) else None
    except (TypeError, ValueError):
        return None


def your_files():
    print("== your Part 2 files (this does not say whether your answers are right)")
    path = HOME / "work/results.csv"
    needed = ["epsilon", "survey_miss", "count_miss", "sum_a_miss", "sum_b_miss"]
    if not path.exists():
        report(False, "work/results.csv is not there yet")
    else:
        try:
            with open(path, encoding="utf-8-sig", newline="") as file:
                rows = list(csv.DictReader(file))
        except (OSError, ValueError, csv.Error) as error:
            rows = []
            report(False, f"work/results.csv does not load: {error}")
        else:
            missing = [c for c in needed if not rows or c not in rows[0]]
            report(not missing, "work/results.csv has the five columns", f"missing: {', '.join(missing)}")
            if not missing:
                values = [[number(row[c]) for c in needed] for row in rows]
                bad = sum(None in v or min(v) < 0 or v[0] == 0 for v in values)
                report(not bad, "every cell has a number that can be right", f"rows with a problem: {bad}")
                different = len({v[0] for v in values})
                report(different >= 7, f"it has {different} different epsilons (at least 7)")
    report(is_png(HOME / "work/results.png"), "work/results.png is a picture", "it isn't there yet, or it isn't a PNG")


your_files() if sys.argv[1:] == ["files"] else the_lab()
sys.exit(bool(failed))
