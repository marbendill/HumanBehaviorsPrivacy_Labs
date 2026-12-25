"""The same attack on a safer release. The runners get the same bands."""
import sys

import pandas as pd
from attack import link
from coarser import coarsen

safer = pd.read_csv(sys.argv[1], dtype={"zip": str})
runners = pd.read_csv("runners.csv", dtype={"zip": str})
pairs = link(safer, coarsen(runners, int(sys.argv[2]), int(sys.argv[3])))

one = pairs[(pairs["names"] == 1) & (pairs["records"] == 1)]
print("runners with a match:", pairs["name"].nunique(), "of", len(runners))
print("fewest records one name can point to:", pairs["records"].min())
print("one record, one name:", len(one))
