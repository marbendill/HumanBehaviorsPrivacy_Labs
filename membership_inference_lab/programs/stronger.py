"""A stronger attack on the same six models.      python3 stronger.py

Some people are easy for every model, so a low loss alone proves little. This attack asks: does the
model do better on a person than models that never saw that person? It trains 20 models to find out."""
from multiprocessing import Pool
import numpy as np
from clinic import load
from compare import SEEDS
from epsilon import noise_for
from model import ask
from private import MODELS, build, name
from roc import area, caught

OWN = range(1001, 1021)               # the attacker's own models: other coin flips, the same recipe


def score(job):
    """For all 2,000 people: how far the score points the wrong way. Same order as the loss."""
    model, inside = build(*job)
    x, y = load()
    return np.where(y == 1, -1, 1) * ask(model, x), inside


def usual_score(own):
    """What each person scores on the attacker's models that never saw them."""
    never_saw = np.array([~inside for _, inside in own])
    return (np.array([s for s, _ in own]) * never_saw).sum(axis=0) / never_saw.sum(axis=0)


if __name__ == "__main__":
    print(f"{'average of 20':18}{'area under the curve':>30}{'members caught at 1% wrong':>38}")
    columns = f"{'threshold':>12}{'stronger':>12}{'ahead in':>12}"
    print(f"{'':18}{columns}  {columns}")
    for steps, epsilon in MODELS:
        epsilon and noise_for(epsilon, steps)
        with Pool(4) as pool:
            usual = usual_score(pool.map(score, [(steps, epsilon, seed) for seed in OWN]))
            targets = pool.map(score, [(steps, epsilon, seed) for seed in SEEDS])
        areas = np.array([[area(v[i], v[~i]) for v in (s, s - usual)] for s, i in targets])
        low = np.array([[caught(v[i], v[~i], 0.01) for v in (s, s - usual)] for s, i in targets])
        line = f"{name(steps, epsilon):18}"
        for values, show in ((areas, ".2f"), (low, ".1%")):
            old, new = values.mean(axis=0)
            ahead = f"{np.sum(values[:, 1] > values[:, 0])} of 20"
            line += f"{old:12{show}}{new:12{show}}{ahead:>12}  "
        print(line.rstrip(), flush=True)
