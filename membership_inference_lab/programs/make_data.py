"""Makes clinic.csv: 2,000 made-up patients of a made-up sleep clinic. Nobody in it is real; every value is drawn here."""
import numpy as np

PEOPLE = 2000
rng = np.random.default_rng(2026)
n = lambda middle, spread: rng.normal(middle, spread, PEOPLE)

# name: (made-up values, lowest, highest, decimals)
COLUMNS = {
    "age":        (rng.integers(18, 81, PEOPLE), 18, 80, 0),
    "bmi":        (n(27, 5), 16, 50, 1),
    "sleep_h":    (n(6.6, 1.2), 3, 11, 1),             # hours of sleep a night
    "awake_min":  (rng.gamma(2, 12, PEOPLE), 0, 120, 0),  # minutes until asleep
    "wakeups":    (rng.poisson(2, PEOPLE), 0, 10, 0),
    "snore":      (rng.integers(0, 8, PEOPLE), 0, 7, 0),        # nights a week
    "coffees":    (rng.poisson(2.2, PEOPLE), 0, 10, 0),
    "drinks":     (rng.poisson(1.2, PEOPLE), 0, 7, 0),
    "sport":      (rng.integers(0, 8, PEOPLE), 0, 7, 0),
    "screen_h":   (n(3, 1.5), 0, 10, 1),
    "pulse":      (n(68, 10), 40, 110, 0),
    "stress":     (rng.integers(1, 11, PEOPLE), 1, 10, 0),
}
table = np.stack([np.round(np.clip(v, low, high), d) for v, low, high, d in COLUMNS.values()], axis=1)

# Who comes back within a year: some columns push it up or down, and the rest is luck. The luck matters: with it, even a
# perfect model is wrong about one person in four, and those are the answers a model can only get right by memorizing.
low = np.array([c[1] for c in COLUMNS.values()])
high = np.array([c[2] for c in COLUMNS.values()])
z = dict(zip(COLUMNS, ((table - low) / (high - low) * 2 - 1).T))
push = (1.2 * z["age"] + 2.5 * (z["bmi"] + 0.35) + 2.2 * z["snore"] + 1.5 * (z["wakeups"] + 0.6) + (z["awake_min"] + 0.65)
        - 0.8 * z["sport"] - (z["sleep_h"] + 0.1) + 1.5 * z["snore"] * (z["bmi"] + 0.35) + 0.4 * z["stress"])
chance = 1 / (1 + np.exp(-0.8 * (push - 0.2)))
came_back = rng.random(PEOPLE) < chance


def lines():
    yield ",".join([*COLUMNS, "came_back"])
    for row, back in zip(table, came_back):
        yield ",".join([*(f"{v:.{c[3]}f}" for v, c in zip(row, COLUMNS.values())), str(int(back))])


if __name__ == "__main__":
    print("\n".join(lines()))
