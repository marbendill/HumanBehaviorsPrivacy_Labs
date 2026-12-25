"""Draw the sweep: average miss against epsilon, both on a log axis."""
import csv
import sys
import matplotlib.pyplot as plt

rows = list(csv.DictReader(sys.stdin))
epsilon = [float(r["epsilon"]) for r in rows]
count = [float(r["count_miss"]) for r in rows]
total = [float(r["sum_miss"]) for r in rows]
plt.rcParams.update({"font.size": 28, "lines.linewidth": 5})
plt.figure(figsize=(19.2, 10.8), dpi=100, layout="constrained")
plt.loglog(epsilon, count, "o-", ms=16, label="Count: rode 60 to 89 minutes")
plt.loglog(epsilon, total, "s-", ms=16, label="Sum: minutes, clipped at 600")
plt.xlabel("epsilon")
plt.ylabel("average miss, % of the true value")
plt.legend()
plt.grid(alpha=0.4)
for axis in (plt.gca().xaxis, plt.gca().yaxis):
    axis.set_major_formatter("{x:g}")        # 0.01, not a power of ten
plt.savefig("work/sweep.png")
