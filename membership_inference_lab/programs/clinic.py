"""Reads the made-up clinic's table, and flips the coins that decide who is in the training set."""
import numpy as np

# The lowest and highest value each column can have. Known in advance, not measured on the patients.
LOW = np.array([18, 16, 3, 0, 0, 0, 0, 0, 0, 0, 40, 1])
HIGH = np.array([80, 50, 11, 120, 10, 7, 10, 7, 7, 10, 110, 10])


def load():
    table = np.loadtxt("/lab/clinic.csv", delimiter=",", skiprows=1)
    x = (table[:, :-1] - LOW) / (HIGH - LOW) * 2 - 1    # every column from -1 to 1
    return x, table[:, -1]                              # last column: came back within a year, 1 or 0


def flip_coins(rng, people):
    return rng.random(people) < 0.5                     # True: in the training set. False: left out
