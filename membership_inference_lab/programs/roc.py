"""Measure the attack at every threshold, not just one.      python3 roc.py <seed>"""
import sys
import numpy as np


def caught(member_loss, outsider_loss, allowed):
    """The share of members caught when the attack may be wrong about this share of outsiders."""
    cut = np.sort(outsider_loss)[int(allowed * len(outsider_loss))]
    return np.mean(member_loss < cut)


def area(member_loss, outsider_loss):
    """Area under the ROC curve: how often a random member has a lower loss than an outsider."""
    outsiders = np.sort(outsider_loss)
    below = np.searchsorted(outsiders, member_loss, "left")
    not_above = np.searchsorted(outsiders, member_loss, "right")     # a tie counts as half
    return 1 - np.mean(below + not_above) / 2 / len(outsiders)


if __name__ == "__main__":
    from attack import loss
    from overfit import overfit
    from plots import draw_roc
    model, x, y, inside = overfit(int(sys.argv[1]))
    a, b = loss(model, x[inside], y[inside]), loss(model, x[~inside], y[~inside])
    print(f"Area under the curve: {area(a, b):.2f}   (guessing: 0.50)")
    for allowed in (0.60, 0.10, 0.01):
        found = caught(a, b, allowed)
        print(f"Wrong about {allowed:4.0%} of outsiders: catches {found:6.1%} of members")
    draw_roc(a, b)
