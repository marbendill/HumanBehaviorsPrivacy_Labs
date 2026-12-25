"""Mistake 1: ask again and again, and never add up what you spent."""
import random
from statistics import mean

from laplace import laplace

rng = random.Random(1)
print("answers averaged   average miss   epsilon spent")
for asked in (1, 10, 100, 1000):
    misses = []
    for _ in range(500):         # 500 curious people, each asks `asked` times
        noise = [laplace(1 / 0.1, rng) for _ in range(asked)]    # epsilon 0.1
        misses.append(abs(mean(noise)))
    print(f"{asked:16,}   {mean(misses):12.2f}   {0.1 * asked:13g}")
