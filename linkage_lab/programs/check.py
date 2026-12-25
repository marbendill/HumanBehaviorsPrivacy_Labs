"""Were the attacker's claims right? We made the data, so we have the answer key."""
import pandas as pd

claims = pd.read_csv("claims.csv", dtype={"zip": str})
key = pd.read_csv("answer_key.csv").rename(columns={"name": "really"})
runners = pd.read_csv("runners.csv")

claims = claims.merge(key, on="record")
right = claims["name"] == claims["really"]
print("claims:", len(claims), "  right:", right.sum(), "  wrong:", (~right).sum())

wrong = claims[~right]
print("wrong claims, and who the record really is:")
print(wrong[["record", "age", "team", "topic", "name", "really"]].to_string(index=False))
print("of those real people, on the runner list:", wrong["really"].isin(runners["name"]).sum())
