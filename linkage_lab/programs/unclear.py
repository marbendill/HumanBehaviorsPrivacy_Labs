"""The matches that are not one to one: the attacker can only guess."""
import pandas as pd
from attack import SHARED, link

release = pd.read_csv("release.csv", dtype={"zip": str})
runners = pd.read_csv("runners.csv", dtype={"zip": str})
pairs = link(release, runners)

print("records with more than one name:", pairs[pairs["names"] > 1]["record"].nunique())
print("names with more than one record:", pairs[pairs["records"] > 1]["name"].nunique())
unclear = pairs[pairs["names"] > 1].sort_values("record")
print(unclear[["record", *SHARED, "topic", "name"]].head(4).to_string(index=False))
