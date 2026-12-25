"""Make a safer release: coarser columns, and the records still in a small group left out.

    python3 publish.py <age band> <ZIP digits> <new file>
"""
import sys

import pandas as pd
from coarser import K, coarsen
from groups import group_sizes

band, digits, new_file = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]

release = pd.read_csv("release.csv", dtype={"zip": str})
coarse = coarsen(release, band, digits)
safer = coarse[group_sizes(coarse) >= K]  # suppression: what is still too rare is dropped
safer.to_csv(new_file, index=False)

print("records left out:", len(release) - len(safer), "of", len(release))
print(safer.head(4).to_string(index=False))
