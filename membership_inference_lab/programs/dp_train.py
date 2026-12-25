"""DP-SGD: the same training, with a limit on every person and noise on every step."""
import numpy as np
from model import gradients, new_model

RATE, SHARE, BATCH = 0.5, 0.05, 50
CLIP = 1.0


def train(x, y, rng, steps, noise):
    model = new_model(rng)
    for _ in range(steps):
        batch = rng.random(len(x)) < SHARE            # who is in this step, by chance
        pull = gradients(model, x[batch], y[batch])   # one row per person
        size = np.linalg.norm(pull, axis=1, keepdims=True)
        pull *= np.minimum(1, CLIP / np.maximum(size, 1e-12))  # 1. nobody pulls harder than CLIP
        total = pull.sum(axis=0)
        total += rng.normal(0, noise * CLIP, total.shape)      # 2. noise to hide one person
        model -= RATE * total / BATCH
    return model
