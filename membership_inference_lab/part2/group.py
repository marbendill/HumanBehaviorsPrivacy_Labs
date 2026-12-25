"""Part 2: the same attack, but measured on one group of people at a time.      python3 group.py"""
from multiprocessing import Pool
import numpy as np
from clinic import load
from compare import SEEDS, wrongness
from epsilon import noise_for
from model import ask
from private import MODELS, build, name
from roc import area

COLUMN = 1                            # which column says who is in the group, counted from 0. 1 is own_business


def measure(job):
    """For the group and for everybody else: right about the people left out, and the area under the curve."""
    model, inside = build(*job)
    x, y = load()
    group = x[:, COLUMN] > 0          # after load() every column goes from -1 to 1, so a yes is 1 and a no is -1
    right, losses = (ask(model, x) > 0) == y, wrongness(model, x, y)
    return [(right[who & ~inside].mean(), area(losses[who & inside], losses[who & ~inside])) for who in (group, ~group)]


if __name__ == "__main__":
    group = load()[0][:, COLUMN] > 0
    print(f"In the group: {group.sum()} people. The rest: {(~group).sum()}. Averages of {len(SEEDS)} repeats.")
    print(f"{'':20}{'right about people left out':>30}{'area under the attack curve':>32}")
    print(f"{'':20}{'the group':>18}{'the rest':>12}{'the group':>20}{'the rest':>12}")
    for steps, epsilon in MODELS:
        epsilon and noise_for(epsilon, steps)
        with Pool(4) as pool:
            done = np.mean(pool.map(measure, [(steps, epsilon, seed) for seed in SEEDS]), axis=0)
        (right, exposed), (right_rest, exposed_rest) = done
        print(f"{name(steps, epsilon):20}{right:18.0%}{right_rest:12.0%}{exposed:20.2f}{exposed_rest:12.2f}", flush=True)
