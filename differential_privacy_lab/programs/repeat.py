"""The same survey 1,000 times, with new coins each time."""
import random
from collections import Counter
from statistics import mean, stdev

from coins import answer, estimate
from riders import skipped

rng = random.Random(1)           # one seed for all of it, outside the loop
found = []
for _ in range(1000):
    said = [answer(truth, rng) for truth in skipped]
    found.append(100 * estimate(sum(said) / len(said)))

bars = Counter(round(f) for f in found)
for percent in range(min(bars), max(bars) + 1):
    print(f"{percent:3}% {bars[percent]:5} {'#' * (bars[percent] // 5)}")
print(f"average {mean(found):.2f}%, spread (SD) {stdev(found):.2f} points")
