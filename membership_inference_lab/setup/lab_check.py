"""The lab's own check.

    check          does the lab work, and is it cut off?
    check files    is your copy of the programs set up for Part 2, and are your files there? (Not: are your answers right.)
"""
import csv
import hashlib
import json
import re
import socket
import subprocess
import sys
import tempfile
from pathlib import Path

HOME, LAB = Path("/lab"), Path("/opt/lab")
WORK = HOME / "work"
PEOPLE, INPUTS = 1000, 40                      # the table of Part 2
failed = 0


def report(ok, text, hint=""):
    global failed
    failed += not ok
    print("PASS " if ok else "FAIL ", text, flush=True)
    if not ok and hint:
        print("      ", hint)


def run(folder, *command):
    done = subprocess.run(["python3", *command], cwd=folder, capture_output=True, text=True)
    return done.stdout + done.stderr


def the_lab():
    print("== the lab works")
    with tempfile.TemporaryDirectory() as folder:  # on fresh copies, so nothing of yours is touched
        subprocess.run(f"cp {LAB}/programs/*.py {folder}", shell=True, check=True)
        made = hashlib.sha256(run(folder, "make_data.py").encode()).hexdigest()
        here = hashlib.sha256((HOME / "clinic.csv").read_bytes()).hexdigest()
        report(made == here and made.startswith("44e22579"), "the table of Part 1 is the same as in this guide")
        report(run(folder, "test_lab.py").count("ok   ") == 17, "the lab's own 17 tests pass")
        said = run(folder, "overfit.py", "1")
        report(re.search(r"1002 people .* 100%\n.* 998 people .* 65%", said), "a model can be trained, and gets the same numbers as in this guide")
        said = run(folder, "attack.py", "1")
        report("750 of 1002" in said and "514 of  998" in said, "the attack gets the same numbers as in this guide")
        picture = WORK / "plots_part1" / "losses.png"
        report("Picture:" in said and picture.exists() and picture.read_bytes().startswith(b"\x89PNG"),
               "the lab can save pictures in your work folder",
               "On your own computer, in the membership_inference_lab folder, run: chmod a+rwx work")
    with open(HOME / "part2" / "helpline.csv") as table:
        rows = list(csv.reader(table))
    report(len(rows) == PEOPLE + 1 and {len(row) for row in rows} == {INPUTS + 1},
           f"part2/helpline.csv loads: {PEOPLE:,} people, {INPUTS} columns and an answer")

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
    print("all checks passed" if not failed else f"checks that failed: {failed}. See Troubleshooting in the guide")


LOOK = """
import json, clinic, model, train, dp_train
x, y = clinic.load()
print(json.dumps([*x.shape, float(x.min()), float(x.max()), model.IN,
                  [train.RATE, train.SHARE, train.BATCH], [dp_train.RATE, dp_train.SHARE, dp_train.BATCH]]))
"""


def your_files():
    print("== your Part 2 files (this does not say whether your answers are right)")
    said = run(WORK, "-c", LOOK)
    try:
        people, columns, low, high, inputs, plain, private = json.loads(said)
    except ValueError:
        last = (said.strip().splitlines() or ["no output"])[-1]
        report(False, "your copies of the programs run", f"Python says: {last}")
    else:
        report((people, columns) == (PEOPLE, INPUTS), f"work/clinic.py loads {people:,} people with {columns} columns",
               f"Part 2 has {PEOPLE:,} people with {INPUTS} columns: is the path in load() the one of helpline.csv?")
        report(low >= -1 and high <= 1, f"every column goes from -1 to 1 (yours: {low:.2f} to {high:.2f})",
               "LOW and HIGH in work/clinic.py have to be the lowest and highest values in columns.csv")
        report(inputs == columns, f"work/model.py takes {inputs} numbers, and there are {columns}", "Change IN in work/model.py")
        report(plain == private, "work/train.py and work/dp_train.py use the same RATE, SHARE and BATCH",
               f"train.py: {plain}   dp_train.py: {private}")
        expected = plain[1] * people / 2
        report(abs(plain[2] - expected) <= 0.1 * expected, f"BATCH is about SHARE x the people in the training set ({plain[2]})",
               "See step A and its hint. The same number goes in train.py and in dp_train.py")
    for name in ("plots_part2/losses.png", "plots_part2/roc.png", "plots_part2/compare.png", "compare.txt", "details.txt", "stronger.txt", "group.txt"):
        path = WORK / name
        there = path.exists() and path.stat().st_size > 200
        report(there, f"work/{name} is there" if there else f"work/{name} is not there yet, or it's empty")


your_files() if sys.argv[1:] == ["files"] else the_lab()
sys.exit(bool(failed))
