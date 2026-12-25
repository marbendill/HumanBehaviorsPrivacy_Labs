"""The survey at several settings of epsilon, 5,000 surveys each."""
import math
import random
from statistics import mean

from bias import answer, estimate, truth_chance
from riders import skipped

rng = random.Random(1)
true = sum(skipped)              # how many riders really skipped a fare
print("epsilon   tells the truth   average miss, in riders")
for epsilon in (0.1, 0.5, 1, math.log(3), 2, 4):
    misses = []
    for _ in range(5000):
        said = [answer(truth, epsilon, rng) for truth in skipped]
        found = estimate(sum(said) / len(said), epsilon) * len(said)
        misses.append(abs(found - true))
    told = truth_chance(epsilon)
    print(f"{epsilon:7.2f}   {told:15.1%}   {mean(misses):23.1f}")
