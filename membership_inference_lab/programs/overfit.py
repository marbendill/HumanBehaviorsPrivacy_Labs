"""Train far too long on purpose, and look at the gap.      python3 overfit.py <seed>"""
import sys
import numpy as np
from clinic import flip_coins, load
from model import ask
from train import train

STEPS = 20_000                        # each person is seen about 1,000 times


def overfit(seed):
    x, y = load()
    rng = np.random.default_rng(seed)
    inside = flip_coins(rng, len(x))
    return train(x[inside], y[inside], rng, STEPS), x, y, inside


if __name__ == "__main__":
    model, x, y, inside = overfit(int(sys.argv[1]))
    right = (ask(model, x) > 0) == y
    for name, who in (("In the training set", inside), ("Left out", ~inside)):
        print(f"{name:20}{who.sum():5} people   the model is right about {right[who].mean():4.0%}")
