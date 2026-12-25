"""What k does not measure: is there a group where every record has the same topic?"""
import sys

import pandas as pd
from attack import SHARED

safer = pd.read_csv(sys.argv[1])
groups = safer.groupby(SHARED)["topic"].agg(records="size", topics="nunique", one="first")
same = groups[groups["topics"] == 1].reset_index()
print("groups:", len(groups), "  groups with only one topic:", len(same))
for g in same.itertuples():
    print(f"  {g.age}, {g.zip}, {g.team}: {g.records} records, all {g.one}")
