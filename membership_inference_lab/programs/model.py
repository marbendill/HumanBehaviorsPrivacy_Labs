"""A small neural network: 12 numbers in, 64 hidden units, one score out. Plain numpy."""
import numpy as np

IN, HIDDEN = 12, 64


def new_model(rng):
    """All the weights in one long list, random at the start."""
    w1, w2 = rng.normal(0, IN ** -0.5, IN * HIDDEN), rng.normal(0, HIDDEN ** -0.5, HIDDEN)
    return np.concatenate([w1, np.zeros(HIDDEN), w2, [0]])


def layers(model, x):
    w1, b1, w2, b2 = np.split(model, [IN * HIDDEN, IN * HIDDEN + HIDDEN, IN * HIDDEN + 2 * HIDDEN])
    hidden = np.tanh(x @ w1.reshape(IN, HIDDEN) + b1)
    return w2, hidden, hidden @ w2 + b2


def ask(model, x):
    """What anyone may do with the finished model: send a person's numbers in, read the answer.
    It is a score (log odds): above 0 means "comes back", and the further from 0, the surer."""
    return layers(model, x)[2]


def gradients(model, x, y):
    """One row per person: the change to every weight that this person asks for."""
    w2, hidden, score = layers(model, x)
    p = np.exp(-np.logaddexp(0, -score))                    # the score as a probability
    error = (p - y)[:, None]
    back = error * w2 * (1 - hidden ** 2)
    first = (x[:, :, None] * back[:, None, :]).reshape(len(x), -1)
    return np.concatenate([first, back, error * hidden, error], axis=1)
