"""The Laplace mechanism. To learn from: not safe for a real release."""
import math


def laplace(scale, rng):
    """One draw of noise: a random size, then a coin for plus or minus."""
    size = -scale * math.log(1 - rng.random())   # the average size is scale
    return size if rng.random() < 0.5 else -size


def noisy_count(values, low, high, epsilon, rng):
    """One rider more or less changes a count by 1 at most."""
    count = sum(low <= v <= high for v in values)
    return count + laplace(1 / epsilon, rng)


def noisy_sum(values, bound, epsilon, rng):
    """Clip first. Then one rider changes the sum by the bound at most."""
    total = sum(min(max(v, 0), bound) for v in values)
    return total + laplace(bound / epsilon, rng)
