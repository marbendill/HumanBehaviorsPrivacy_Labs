"""The same attack on all six models, 20 times each.      python3 compare.py"""
from multiprocessing import Pool
import numpy as np
from clinic import load
from epsilon import ceiling, noise_for
from model import ask
from private import MODELS, build, name
from roc import area, caught

SEEDS = range(1, 21)                  # 20 repeats: new coin flips, new starting weights, new noise


def wrongness(model, x, y):
    """How far the score points the wrong way. It puts people in the same order as the loss does. But a very sure model
    has a loss of exactly 0 for many people, and then you can't tell them apart anymore. Here you still can."""
    return np.where(y == 1, -1, 1) * ask(model, x)


def measure(job):
    model, inside = build(*job)
    x, y = load()
    right, losses = (ask(model, x) > 0) == y, wrongness(model, x, y)
    a, b = losses[inside], losses[~inside]
    return (a, b), (right[~inside].mean(), area(a, b), caught(a, b, 0.01))


def spread(values, show):
    return f"{np.mean(values):{show}} ({min(values):{show}} to {max(values):{show}})"


if __name__ == "__main__":
    from plots import draw_compare
    print(f"{len(SEEDS)} repeats: average (lowest to highest)")
    print(f"{'':18}{'right about':>19}{'area under':>22}{'members caught':>22}{'ceiling for':>18}")
    print(f"{'':18}{'people left out':>19}{'the attack curve':>22}{'at 1% wrong':>22}{'any attack (avg)':>18}")
    curves = {}
    for steps, epsilon in MODELS:
        epsilon and noise_for(epsilon, steps)           # worked out once, before the work is shared out
        with Pool(4) as pool:
            done = pool.map(measure, [(steps, epsilon, seed) for seed in SEEDS])
        curves[name(steps, epsilon)] = [d[0] for d in done]
        right, areas, low = zip(*(d[1] for d in done))
        limit = f"{ceiling(epsilon, 0.01):.2%}" if epsilon else "none"
        print(f"{name(steps, epsilon):18}{spread(right, '.0%'):>19}{spread(areas, '.2f'):>22}"
              f"{spread(low, '.1%'):>22}{limit:>18}", flush=True)
    draw_compare(curves)
