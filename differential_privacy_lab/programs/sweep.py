"""The experiment: 1,000 releases at each epsilon, average miss in percent."""
import random
from statistics import mean

from laplace import noisy_count, noisy_sum
from riders import minutes

rng = random.Random(1)           # seeded once, before the loops
count = sum(60 <= m <= 89 for m in minutes)
total = sum(minutes)

print("epsilon,count_miss,sum_miss")
for epsilon in (0.01, 0.03, 0.1, 0.3, 1, 3, 10):
    counts, sums = [], []
    for _ in range(1000):
        counts.append(abs(noisy_count(minutes, 60, 89, epsilon, rng) - count))
        sums.append(abs(noisy_sum(minutes, 600, epsilon, rng) - total))
    print(f"{epsilon},{100 * mean(counts) / count:.3f},"
          f"{100 * mean(sums) / total:.3f}")
