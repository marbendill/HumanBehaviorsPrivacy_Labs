"""Randomized response for any epsilon: one biased coin."""
import math


def truth_chance(epsilon):
    """How often a rider tells the truth: the odds are e^epsilon to 1."""
    return math.exp(epsilon) / (math.exp(epsilon) + 1)


def answer(truth, epsilon, rng):
    """The truth with that chance, and the opposite otherwise."""
    return truth if rng.random() < truth_chance(epsilon) else not truth


def estimate(yes_rate, epsilon):
    """yes_rate = p x true_rate + (1 - p) x (1 - true_rate), turned around."""
    p = truth_chance(epsilon)
    return (yes_rate - (1 - p)) / (2 * p - 1)
