"""Randomized response with two fair coins."""


def answer(truth, rng):
    """What one rider tells us. We never see the coins."""
    if rng.random() < 0.5:           # first coin heads: tell the truth
        return truth
    return rng.random() < 0.5        # first coin tails: a second coin answers


def estimate(yes_rate):
    """Half the true rate, plus a quarter from the coins. Turn that around."""
    return 2 * yes_rate - 0.5        # yes_rate = true_rate / 2 + 1 / 4
