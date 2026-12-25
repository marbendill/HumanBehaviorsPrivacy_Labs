"""Ask every rider once: did you ever ride without paying?"""
import random
import sys

from coins import answer, estimate
from riders import skipped

rng = random.Random(int(sys.argv[1]))    # a seed: same coins again
said = [answer(truth, rng) for truth in skipped]
yes_rate = sum(said) / len(said)

print("first answers:", " ".join("yes" if a else "no" for a in said[:16]))
print(f"said yes       {yes_rate:6.2%}")
print(f"our estimate   {estimate(yes_rate):6.2%}")
true_rate = sum(skipped) / len(skipped)
print(f"true rate      {true_rate:6.2%}   (only a lab knows this)")
