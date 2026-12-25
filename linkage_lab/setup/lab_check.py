"""The lab's own check.

    check          does the lab work, and is it cut off?
    check files    do your two Part 2 files load, and do they have the right columns? (Not: are your answers right.)
"""
import hashlib
import re
import socket
import subprocess
import sys
import tempfile
from pathlib import Path

import pandas as pd

HOME, LAB = Path("/home/lab"), Path("/opt/lab")
failed = 0


def report(ok, text, hint=""):
    global failed
    failed += not ok
    print("PASS " if ok else "FAIL ", text)
    if not ok and hint:
        print("      ", hint)


def run(folder, *command):
    done = subprocess.run(["python3", *command], cwd=folder, capture_output=True, text=True)
    return done.stdout + done.stderr


def the_lab():
    print("== the lab works")
    with tempfile.TemporaryDirectory() as folder:  # on fresh copies, so nothing of yours is touched
        subprocess.run(f"cp {LAB}/programs/*.py {folder}", shell=True, check=True)
        run(folder, "make_data.py")
        made = [hashlib.sha256(Path(folder, f).read_bytes()).hexdigest()[:8] for f in ("release.csv", "runners.csv")]
        report(made == ["24abef4c", "fa8c8f6d"], "the tables of Part 1 are the same as in this guide")
        report(re.search(r"one name: +49\b", run(folder, "attack.py")), "the attack finds 49 matches, one record to one name")
        made = run(folder, "publish.py", "10", "3", "safer_a.csv") + run(folder, "groups.py", "safer_a.csv")
        report("left out: 0 " in made and "smallest group: 5" in made, "a safer release can be made and measured")
    for name, rows, columns in [("clinic.csv", 240, "record birth_year neighborhood job reason visits"),
                                ("cleanup.csv", 260, "name birthday neighborhood job shift")]:
        table = pd.read_csv(HOME / "part2" / name)
        report(len(table) == rows and list(table) == columns.split(), f"part2/{name} loads: {rows} rows")
    try:
        with tempfile.NamedTemporaryFile(dir=HOME / "work"):
            saved = True
    except OSError:
        saved = False
    report(saved, "the lab can save files in your work folder",
           "On your own computer, in the linkage_lab folder, run: chmod a+rwx work")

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


def your_files():
    print("== your Part 2 files (this does not say whether your answers are right)")
    for name, columns in [("claims.csv", ["record", "name"]),
                          ("safer.csv", ["birth_year", "neighborhood", "job", "reason"])]:
        path = HOME / "work" / name
        if not path.exists():
            report(False, f"work/{name} is not there yet")
            continue
        try:
            table = pd.read_csv(path)
        except (OSError, ValueError) as error:
            report(False, f"work/{name} does not load: {error}")
            continue
        missing = [c for c in columns if c not in table]
        report(not missing and len(table), f"work/{name} loads: {len(table)} rows, columns: {', '.join(map(str, table))}",
               f"missing columns: {', '.join(missing)}" if missing else "the file has no rows")


your_files() if sys.argv[1:] == ["files"] else the_lab()
sys.exit(bool(failed))
