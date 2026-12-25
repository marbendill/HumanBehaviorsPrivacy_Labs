"""2,000 made-up riders of a made-up bike share. Nobody here is real."""
import math
import random

rng = random.Random(4)
skipped = ["yes"] * 240 + ["no"] * 1760     # 240 once rode without paying
rng.shuffle(skipped)

print("rider,minutes,skipped_fare")
for n in range(2000):
    # An ordinary rider: half of them ride under 90 minutes a month.
    minutes = round(90 * math.exp(rng.gauss(0, 0.7)))
    if n == 1233:
        minutes = 9400                          # this one delivers food all day
    print(f"R{n + 1:04},{minutes},{skipped[n]}")
