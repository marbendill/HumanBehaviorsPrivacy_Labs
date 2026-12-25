"""The linkage attack: put names on records through the columns both tables have."""
import pandas as pd

SHARED = ["age", "zip", "team"]


def link(release, runners):
    """Every pair of a record and a runner that agree on all shared columns."""
    pairs = release.merge(runners, on=SHARED)
    pairs["names"] = pairs.groupby("record")["name"].transform("size")
    pairs["records"] = pairs.groupby("name")["record"].transform("size")
    return pairs


if __name__ == "__main__":
    release = pd.read_csv("release.csv", dtype={"zip": str})
    runners = pd.read_csv("runners.csv", dtype={"zip": str})
    pairs = link(release, runners)
    one = pairs[(pairs["names"] == 1) & (pairs["records"] == 1)]  # one record, one name
    print("records in the release:     ", len(release))
    print("records with a match:       ", pairs["record"].nunique())
    print("one record, one name:       ", len(one))
    print(one[["record", *SHARED, "topic", "name"]].head(5).to_string(index=False))
    one.to_csv("claims.csv", index=False)
