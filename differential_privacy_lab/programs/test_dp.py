"""Is the code right? The measured numbers against the theory. Exits 1 if one is off.

    python3 test_dp.py
"""
import math
import random
import sys
from statistics import fmean, stdev

import bias
import coins
from laplace import laplace, noisy_count, noisy_sum
from riders import minutes, skipped

N = 200_000
failed = 0


def check(what, got, want, within):
    global failed
    ok = abs(got - want) <= within
    failed += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {what}: {got:.4f}, theory {want:.4f} (allowed +/- {within:.4f})")


def share(hits, p):
    """A measured share may be 5 standard errors from p."""
    return hits / N, p, 5 * math.sqrt(p * (1 - p) / N)


# The data: what the guide says about it.
check("riders", len(minutes), 2000, 0)
check("riders who skipped a fare", sum(skipped), 240, 0)
check("riders above 600 minutes", sum(m > 600 for m in minutes), 10, 0)
check("clipped away at 600", sum(m - 600 for m in minutes if m > 600), 9933, 0)
check("of that, from the delivery rider", max(minutes) - 600, 8800, 0)
check("riders at the top value", minutes.count(max(minutes)), 1, 0)

# Two coins, then one biased coin. Two fair coins are the biased coin at epsilon = ln 3.
rng = random.Random("coins")
for truth, p in ((True, 0.75), (False, 0.25)):
    check(f"two coins, truth {truth}: says yes", *share(sum(coins.answer(truth, rng) for _ in range(N)), p))
check("truth chance at ln 3", bias.truth_chance(math.log(3)), 0.75, 1e-12)
for epsilon in (0.1, 1, 4):
    p = bias.truth_chance(epsilon)
    check(f"epsilon {epsilon}: odds of the truth", p / (1 - p), math.exp(epsilon), 1e-9)
    check(f"epsilon {epsilon}: truth told", *share(sum(bias.answer(True, epsilon, rng) for _ in range(N)), p))
    check(f"epsilon {epsilon}: estimate turns the rate around", bias.estimate(p * 0.12 + (1 - p) * 0.88, epsilon), 0.12, 1e-12)

# Laplace noise: average 0, average size = scale, SD = scale x sqrt 2.
for scale in (1, 600):
    rng = random.Random(f"noise {scale}")
    noise = [laplace(scale, rng) for _ in range(N)]
    root = math.sqrt(N)
    check(f"scale {scale}: average noise", fmean(noise), 0, 5 * scale * math.sqrt(2) / root)
    check(f"scale {scale}: average size", fmean(map(abs, noise)), scale, 5 * scale / root)
    check(f"scale {scale}: SD", stdev(noise), scale * math.sqrt(2), 5 * scale * math.sqrt(2.5) / root)

# The promise itself, at epsilon 1: with or without one rider, no result gets more than e times as likely.
rng = random.Random("promise")
fewer = minutes.copy()
fewer.remove(next(m for m in minutes if 60 <= m <= 89))
high = sum(60 <= m <= 89 for m in minutes)
a = sum(high + laplace(1, rng) >= high for _ in range(N)) / N
b = sum(high - 1 + laplace(1, rng) >= high for _ in range(N)) / N
check("count: likelihood ratio with and without a rider", a / b, math.e, 0.08)
check("count without that rider", sum(60 <= m <= 89 for m in fewer), high - 1, 0)
check("guess at epsilon 1, best case", 1 - math.exp(-0.5) / 2, 0.6967, 0.0001)

# The two mechanisms center on the right number.
center = [noisy_count(minutes, 60, 89, 1, rng) for _ in range(4000)]
check("noisy count centers on the count", fmean(center), high, 5 * math.sqrt(2 / 4000))
center = [noisy_sum(minutes, 600, 1, rng) for _ in range(4000)]
check("noisy sum centers on the clipped sum", fmean(center), sum(minutes) - 9933, 5 * 600 * math.sqrt(2 / 4000))

print("all checks passed" if not failed else f"{failed} checks FAILED")
sys.exit(1 if failed else 0)
