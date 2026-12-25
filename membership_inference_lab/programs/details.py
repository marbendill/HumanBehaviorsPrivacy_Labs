"""Extra: the numbers behind the three pictures, and what privacy costs run by run.      python3 details.py"""
from multiprocessing import Pool
import numpy as np
from attack import loss
from compare import SEEDS, measure
from epsilon import noise_for
from overfit import overfit
from plots import curve
from private import MODELS, name

GRID = np.linspace(0, 1, 201)         # shares of outsiders wrongly called members


def height(a, b):
    """How far the attack's curve is above the guessing line, at every point of the grid."""
    return np.interp(GRID, *curve(a, b)) - GRID


if __name__ == "__main__":
    model, x, y, inside = overfit(1)
    a, b = loss(model, x[inside], y[inside]), loss(model, x[~inside], y[~inside])
    print(f"losses.png   a loss of 0.000001 or less: {np.sum(a <= 1e-6)} members, {np.sum(b <= 1e-6)} outsiders")
    print(f"losses.png   the highest loss of a member is {a.max():.2f}, and {np.sum(b > a.max())} outsiders are above it")
    print(f"losses.png   the model was over 90% sure of the wrong answer for {np.sum(b > np.log(10))} outsiders, {np.sum(a > np.log(10))} members")
    away = height(a, b)
    first = GRID <= 1 / 3
    print(f"roc.png      in the first third, the curve is {abs(away[first]).max():.1%} from guessing at most; later, {away.max():.0%}")

    print("\ncompare.png  the average curve above guessing, at most    right less often than with no privacy")
    for steps, epsilon in MODELS:
        epsilon and noise_for(epsilon, steps)
        with Pool(4) as pool:
            done = pool.map(measure, [(steps, epsilon, seed) for seed in SEEDS])
        most = np.mean([height(*losses) for losses, _ in done], axis=0).max()
        right = np.array([numbers[0] for _, numbers in done])     # about the people left out, one number per run
        if epsilon is None:
            plain, note = right, ""
        else:                                                     # same coin flips in both, so compare run by run
            note = f"in {np.sum(right < plain)} of 20 runs, {np.mean(right - plain) * 100:+.1f} points on average"
        print(f"{name(steps, epsilon):18}{most:20.0%}{'':20}{note}".rstrip(), flush=True)
