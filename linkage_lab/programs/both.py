"""What if both safer files get out? Put them side by side and keep the finer detail of each.

    python3 both.py "<name>"
"""
import sys

import pandas as pd
from attack import SHARED, link
from coarser import coarsen
from groups import group_sizes

a = pd.read_csv("safer_a.csv")
b = pd.read_csv("safer_b.csv")
runners = pd.read_csv("runners.csv", dtype={"zip": str})

both = a.drop(columns="zip").merge(b[["record", "zip"]], on="record")  # the age from A, the ZIP code from B
sizes = group_sizes(both)
print("records in both files:", len(both), "  k:", sizes.min(), "  in groups under 5:", (sizes < 5).sum())

print(sys.argv[1], "was in the program. Records that could be theirs:")
for text, table, recipe in [("A only", a, (10, 3)), ("B only", b, (20, 4)), ("A and B", both, (10, 4))]:
    pairs = link(table, coarsen(runners, *recipe))
    print(f"  {text:8}", (pairs["name"] == sys.argv[1]).sum())

# No record number? The team, the topic and the exact number of sessions still line the files up.
decade = b["age"].str[:2].astype(int)
b2 = pd.concat([b.assign(age=(decade + x).astype(str) + "-" + (decade + x + 9).astype(str)) for x in (0, 10)])
fits = b2.merge(a, on=["age", "team", "topic", "sessions"])
print("without the record number, records of B that fit just one of A:", (fits.groupby("record_x").size() == 1).sum(), "of", len(b))
