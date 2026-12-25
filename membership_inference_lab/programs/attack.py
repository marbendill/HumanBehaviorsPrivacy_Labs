"""The loss threshold attack.      python3 attack.py <seed>"""
import sys
import numpy as np
from model import ask


def loss(model, x, y):
    """How badly the model does on a person. Near 0: sure and right. High: sure and wrong."""
    score = ask(model, x)
    against = np.where(y == 1, -score, score)    # how far the score points the wrong way
    return np.logaddexp(0, against)              # minus the log of the right answer's probability


def says_member(model, x, y, threshold):
    return loss(model, x, y) < threshold


if __name__ == "__main__":
    from overfit import overfit
    from plots import draw_losses
    model, x, y, inside = overfit(int(sys.argv[1]))
    threshold = loss(model, x[inside], y[inside]).mean()   # the model's own average training loss
    said = says_member(model, x, y, threshold)
    print(f'Threshold: a loss of {threshold:.4f}. Below it, the attack says "member".')
    for name, who in (("In the training set", inside), ("Left out", ~inside)):
        share = said[who].mean()
        print(f"{name:20}{said[who].sum():4} of {who.sum():4} called members   {share:4.0%}")
    draw_losses(loss(model, x, y), inside, threshold)
