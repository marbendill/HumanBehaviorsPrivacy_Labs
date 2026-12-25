"""The same model, trained with DP-SGD. What does it cost?      python3 private.py <seed>"""
import sys
import numpy as np
import dp_train
import train
from clinic import flip_coins, load
from epsilon import noise_for
from model import ask

LONG, SHORT = 20_000, 300             # each person is seen about 1,000 times, or about 15 times
MODELS = [(steps, epsilon) for steps in (LONG, SHORT) for epsilon in (None, 8, 1)]


def name(steps, epsilon):
    promise = f"epsilon {epsilon}" if epsilon else "no privacy"
    return f"{'long' if steps == LONG else 'short'}, {promise}"


def build(steps, epsilon, seed):
    """Flip the coins, train one model. Returns the model and who was in its training set."""
    x, y = load()
    rng = np.random.default_rng(seed)
    inside = flip_coins(rng, len(x))
    if epsilon is None:
        return train.train(x[inside], y[inside], rng, steps), inside
    return dp_train.train(x[inside], y[inside], rng, steps, noise_for(epsilon, steps)), inside


if __name__ == "__main__":
    x, y = load()
    print(f"{'right about people':20}{'in the training set':>22}{'left out':>12}")
    for steps, epsilon in MODELS:
        model, inside = build(steps, epsilon, int(sys.argv[1]))
        right = (ask(model, x) > 0) == y
        seen, left_out = right[inside].mean(), right[~inside].mean()
        print(f"{name(steps, epsilon):20}{seen:22.0%}{left_out:12.0%}", flush=True)
