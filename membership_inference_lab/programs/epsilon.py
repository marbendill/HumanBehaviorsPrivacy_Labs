"""How much noise does a promise cost? Google's accountant does the sum.

    python3 epsilon.py"""
from functools import cache
import numpy as np
import dp_accounting as dp
from train import SHARE

DELTA = 1e-5                          # far below 1 in 1,000, the share of one person


@cache
def noise_for(epsilon, steps):
    """The smallest noise that keeps this many steps within epsilon, for one person more or less."""
    def accountant():
        return dp.rdp.RdpAccountant(orders=range(2, 257))

    def training(noise):
        one_step = dp.PoissonSampledDpEvent(SHARE, dp.GaussianDpEvent(noise))
        return dp.SelfComposedDpEvent(one_step, steps)

    return dp.calibrate_dp_mechanism(accountant, training, epsilon, DELTA)


def ceiling(epsilon, wrong):
    """The most members ANY attack can catch, on average, while wrong about this share of outsiders."""
    return min(np.exp(epsilon) * wrong + DELTA, 1 - np.exp(-epsilon) * (1 - DELTA - wrong))


if __name__ == "__main__":
    print(f"{'':12}{'noise for':>14}{'noise for':>14}{'any attack, wrong about 1% of':>34}")
    print(f"{'':12}{'20,000 steps':>14}{'300 steps':>14}{'outsiders, catches at most':>34}")
    for epsilon in (8, 1):
        long, short, most = noise_for(epsilon, 20_000), noise_for(epsilon, 300), ceiling(epsilon, 0.01)
        print(f"epsilon {epsilon:<4}{long:14.2f}{short:14.2f}{most:34.2%}")
