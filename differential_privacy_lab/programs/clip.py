"""Total minutes ridden, at epsilon 1. Where should we clip?"""
import random
from statistics import mean

from laplace import noisy_sum
from riders import minutes

rng = random.Random(1)
true = sum(minutes)
print(f"true total {true:,} minutes, longest rider {max(minutes):,}")
print("clip at   lost to clipping   noise scale   average miss")
for bound in (60, 200, 600, 2000, 10000):
    lost = true - sum(min(m, bound) for m in minutes)
    trials = [noisy_sum(minutes, bound, 1, rng) for _ in range(1000)]
    miss = mean(abs(t - true) for t in trials)
    print(f"{bound:7,}   {lost:16,}   {bound:11,}   {miss:12,.0f}")
