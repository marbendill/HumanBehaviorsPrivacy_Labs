"""Mistake 2: forget to clip. Is the delivery rider in the data?"""
import random

from laplace import laplace
from riders import minutes

rng = random.Random(1)
others = [m for m in minutes if m != max(minutes)]


def guessed_right(clip):
    """Noise for epsilon 1 and a bound of 600. Guess from one release."""
    with_rider = sum(min(m, clip) for m in minutes)
    without = sum(min(m, clip) for m in others)
    right = 0
    for _ in range(10000):
        inside = rng.random() < 0.5              # in or out, a fair coin
        release = (with_rider if inside else without) + laplace(600, rng)
        right += (release > (with_rider + without) / 2) == inside
    return right / 10000


print(f"clipped at 600:  {guessed_right(600):.2%} of the guesses are right")
print(f"never clipped:   {guessed_right(10**9):.2%} of the guesses are right")
