"""How much detail is gone? 0 = the exact value is still there, 1 = the column says nothing."""
import sys

import pandas as pd
from coarser import coarsen

safer = pd.read_csv(sys.argv[1])
release = pd.read_csv("release.csv", dtype={"zip": str})
coarse = coarsen(release, int(sys.argv[2]), int(sys.argv[3]))
dropped = ~release["record"].isin(safer["record"])

losses = []
for column in ["age", "zip", "team"]:
    # How many exact values could this coarse value stand for, out of all values in the column?
    could_be = release.groupby(coarse[column])[column].transform("nunique")
    loss = (could_be - 1) / (release[column].nunique() - 1)
    loss = loss.mask(dropped, 1.0)  # a record left out has lost everything
    losses.append(loss.mean())
    print(f"{column:5} {loss.mean():.2f}")
print(f"mean  {sum(losses) / len(losses):.2f}")
