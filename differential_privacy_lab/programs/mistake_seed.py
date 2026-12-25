"""Mistake 3: put the seed inside the loop."""
import random

from laplace import laplace, noisy_count
from riders import minutes

for trial in range(5):
    rng = random.Random(1)                       # the same noise every time
    released = noisy_count(minutes, 60, 89, 0.1, rng)
    print(f"trial {trial + 1}: {released:.2f}")

noise = laplace(1 / 0.1, random.Random(1))       # anyone who knows the seed
print(f"the noise was {noise:.2f}, so take it away: {released - noise:.0f}")
print("true count:", sum(60 <= m <= 89 for m in minutes))
