"""Plain training: many small steps, each one learned from about 50 people."""
import numpy as np
from model import gradients, new_model

RATE, SHARE, BATCH = 0.5, 0.05, 50


def train(x, y, rng, steps):
    model = new_model(rng)
    for _ in range(steps):
        batch = rng.random(len(x)) < SHARE            # who is in this step, by chance
        pull = gradients(model, x[batch], y[batch])   # one row per person
        total = pull.sum(axis=0)
        model -= RATE * total / BATCH
    return model
