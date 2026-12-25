"""Measure k: how many records look the same in the columns an attacker can match on?"""
import sys

import pandas as pd

SHARED = ["age", "zip", "team"]


def group_sizes(table):
    """For every record: the size of the group it is in."""
    return table.groupby(SHARED)["record"].transform("size")


if __name__ == "__main__":
    table = pd.read_csv(sys.argv[1], dtype={"zip": str})
    sizes = group_sizes(table)
    print("records:", len(table), "  groups:", table.groupby(SHARED).ngroups)
    print("k, the smallest group:", sizes.min())
    print("records alone in their group:", (sizes == 1).sum())
