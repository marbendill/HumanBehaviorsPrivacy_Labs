"""One bar of a histogram: who rode 60 to 89 minutes last month?"""
import random
import sys

from laplace import noisy_count
from riders import minutes

rng = random.Random(int(sys.argv[1]))
true = sum(60 <= m <= 89 for m in minutes)
print(f"true count {true}   (only a lab knows this)")
for epsilon in (0.1, 1, 10):
    five = [noisy_count(minutes, 60, 89, epsilon, rng) for _ in range(5)]
    print(f"epsilon {epsilon:<4}", " ".join(f"{r:8.2f}" for r in five))
