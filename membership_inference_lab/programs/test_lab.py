"""Checks what the lab claims about itself. One line per check; exit 1 if one is off.      python3 test_lab.py"""
import inspect
import math
import sys
import numpy as np
import dp_accounting as dp
import attack, clinic, dp_train, epsilon, make_data, model, roc, stronger, train

failed = 0


def check(what, ok):
    global failed
    failed += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {what}")


x, y = clinic.load()
rng = np.random.default_rng(9)
check("clinic.csv is what make_data.py makes", "\n".join(make_data.lines()) + "\n" == open("/lab/clinic.csv").read())
check("2,000 people, 12 columns each, no two alike, every value from -1 to 1",
      x.shape == (2000, 12) and len(np.unique(x, axis=0)) == 2000 and abs(x).max() <= 1)
best = np.maximum(make_data.chance, 1 - make_data.chance).mean()
check(f"even a perfect model is right about 75 in 100 only ({best:.3f})", 0.745 < best < 0.755)

# The model: every person's gradient against a plain finite difference.
m = model.new_model(rng)
few, answers, tiny = x[:3], y[:3], 1e-6
slow = np.array([(attack.loss(m + tiny * e, few, answers) - attack.loss(m - tiny * e, few, answers)) / 2 / tiny for e in np.eye(len(m))]).T
check("each person's gradient is right (finite differences)", np.allclose(model.gradients(m, few, answers), slow, atol=1e-7))
p = 1 / (1 + math.exp(-model.ask(m, few)[0]))
check("the loss is minus the log of the right answer's probability",
      math.isclose(attack.loss(m, few, answers)[0], -math.log(p if answers[0] == 1 else 1 - p)))

# DP-SGD: the same training plus two changes, and each change does what it says.
class QuietNoise:
    """Random numbers as usual, except that noise of size 0 uses none up."""
    def __init__(self, seed):
        self.rng = np.random.default_rng(seed)
        self.random = self.rng.random

    def normal(self, middle, size, shape):
        return self.rng.normal(middle, size, shape) if size else np.zeros(shape)


def one_step(people, noise, seed=5):
    return dp_train.train(big[:people], y[:people], np.random.default_rng(seed), 1, noise)


plain = train.train(x, y, np.random.default_rng(5), 50)
limit, dp_train.CLIP = dp_train.CLIP, 1e9
check("without noise and without a limit, dp_train is train", np.allclose(plain, dp_train.train(x, y, QuietNoise(5), 50, 0.0)))
share, dp_train.SHARE, big = dp_train.SHARE, 1.0, 30 * x      # everybody in the step, and everybody pulls hard
free = np.linalg.norm(one_step(100, 0.0) - one_step(99, 0.0))
dp_train.CLIP = limit
held = np.linalg.norm(one_step(100, 0.0) - one_step(99, 0.0))
most = dp_train.RATE * dp_train.CLIP / dp_train.BATCH
check(f"one person more moves the model by {most} at most (without the limit: {free:.3f})", held <= most + 1e-12 < free)
spread = np.std([one_step(100, 3.0, s) - one_step(100, 0.0, s) for s in range(20)]) / most
check(f"noise 3 is 3 times what one person can move ({spread:.2f})", 2.95 < spread < 3.05)
dp_train.SHARE = share

# Epsilon: the accountant against the published formula (Mironov, Talwar and Zhang 2019, whole orders), and a tighter one.
def own_epsilon(q, noise, steps, delta):
    best = math.inf
    for a in range(2, 257):
        terms = [math.lgamma(a + 1) - math.lgamma(k + 1) - math.lgamma(a - k + 1) + k * math.log(q) + (a - k) * math.log1p(-q)
                 + k * (k - 1) / 2 / noise ** 2 for k in range(a + 1)]
        rdp = steps * np.logaddexp.reduce(terms) / (a - 1)
        best = min(best, rdp + math.log1p(-1 / a) - math.log(delta * a) / (a - 1))
    return best


for steps in (20_000, 300):
    for e in (8, 1):
        noise = epsilon.noise_for(e, steps)
        own = own_epsilon(train.SHARE, noise, steps, epsilon.DELTA)
        pld = dp.pld.PLDAccountant().compose(dp.SelfComposedDpEvent(dp.PoissonSampledDpEvent(train.SHARE, dp.GaussianDpEvent(noise)), steps))
        tight = pld.get_epsilon(epsilon.DELTA)
        check(f"epsilon {e}, {steps} steps: noise {noise:.2f}; own sum {own:.3f}; a tighter accountant says {tight:.2f}",
              abs(own - e) < 0.02 * e and tight <= e)
check("both training files draw the same share and batch", (train.SHARE, train.BATCH, train.RATE) == (dp_train.SHARE, dp_train.BATCH, dp_train.RATE))

# The attack and how it is measured.
check("the attack is given the model, the person and a threshold, never the list of members",
      list(inspect.signature(attack.says_member).parameters) == ["model", "x", "y", "threshold"])
a, b = np.round(rng.exponential(1, 300), 1), np.round(rng.exponential(1.5, 400), 1)
check("the area under the curve counts pairs", math.isclose(roc.area(a, b), np.mean((a[:, None] < b) + (a[:, None] == b) / 2)))
cuts = [c for c in np.append(b, 99) if np.mean(b < c) <= 0.05]
check("members caught at 5% wrong is the best cut that stays within 5%", math.isclose(roc.caught(a, b, 0.05), max(np.mean(a < c) for c in cuts)))
inside = np.array([[True, False], [False, False]])
check("the stronger attack uses only its models that never saw the person",
      np.allclose(stronger.usual_score([(np.array([9.0, 2.0]), inside[0]), (np.array([1.0, 4.0]), inside[1])]), [1, 3]))

print("all checks passed" if not failed else f"{failed} checks FAILED")
sys.exit(1 if failed else 0)
