"""You know one thing: this runner was in the program. What does the safer release add?

    python3 coworker.py <file> <age band> <ZIP digits> "<name>"
"""
import sys

import pandas as pd
from attack import SHARED
from coarser import coarsen

safer = pd.read_csv(sys.argv[1], dtype={"zip": str})
runners = pd.read_csv("runners.csv", dtype={"zip": str})
runners = coarsen(runners, int(sys.argv[2]), int(sys.argv[3]))

person = runners[runners["name"] == sys.argv[4]]
print(person[["name", *SHARED]].to_string(index=False))
group = safer.merge(person, on=SHARED)
print("records this could be:", len(group))
print(group["topic"].value_counts().to_string(header=False))
