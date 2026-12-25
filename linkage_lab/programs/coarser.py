"""Generalize: say less in each column. Then try some recipes and see what each one costs."""
import pandas as pd
from groups import group_sizes

K = 5  # every record should look like at least four others


def coarsen(table, band, digits):
    """The same table with ages in bands and only the first digits of the ZIP code."""
    out = table.copy()
    low = table["age"] // band * band
    out["age"] = low.astype(str) + "-" + (low + band - 1).astype(str)
    out["zip"] = table["zip"].str[:digits].str.ljust(5, "*")
    return out


if __name__ == "__main__":
    release = pd.read_csv("release.csv", dtype={"zip": str})
    print("age band  ZIP digits  smallest group  records in groups under 5")
    for band, digits in [(5, 5), (10, 5), (10, 4), (20, 4), (10, 3)]:
        sizes = group_sizes(coarsen(release, band, digits))
        small = (sizes < K).sum()
        share = f"{small} of {len(release)} = {small / len(release):.0%}"
        print(f"{band:8}  {digits:10}  {sizes.min():14}  {share:>17}")
