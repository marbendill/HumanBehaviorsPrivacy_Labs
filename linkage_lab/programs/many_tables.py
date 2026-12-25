"""Is that number luck? Make ten pairs of tables the same way and attack each one."""
import pandas as pd
from attack import link
from make_data import make

print("seed  one to one  wrong")
for seed in range(1, 11):
    release, runners, key = [pd.DataFrame(rows) for rows in make(seed).values()]
    pairs = link(release, runners)
    one = pairs[(pairs["names"] == 1) & (pairs["records"] == 1)]
    really = one["record"].map(key.set_index("record")["name"])
    wrong = (one["name"] != really).sum()
    print(f"{seed:4}  {len(one):10}  {wrong:5}   {wrong / len(one):.0%}")
