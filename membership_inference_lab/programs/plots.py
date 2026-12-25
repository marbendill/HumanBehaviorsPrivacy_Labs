"""The pictures. Nothing is computed here that the other files do not show. They land in your work folder."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter

INK, MUTED, GRID, MEMBER, OUTSIDER = "#0B2C3B", "#5F6B70", "#DCE6E8", "#2E7576", "#E8412C"
plt.rcParams.update({"figure.figsize": (19.2, 10.8), "figure.dpi": 100, "figure.labelsize": 26, "font.size": 26, "axes.titlesize": 30, "axes.labelsize": 28,
                     "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": MUTED,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "axes.titlepad": 18, "figure.constrained_layout.h_pad": 0.3, "figure.constrained_layout.w_pad": 0.3, "xtick.major.pad": 12, "ytick.major.pad": 12})


# The programs in /lab are Part 1. The copies you make in /lab/work are Part 2.
WORK = Path("/lab/work")
FOLDER = WORK / ("plots_part2" if Path(__file__).resolve().parent == WORK else "plots_part1")


def save(figure, name):
    FOLDER.mkdir(exist_ok=True)
    figure.savefig(FOLDER / f"{name}.png")
    print(f"Picture: work/{FOLDER.name}/{name}.png")


def draw_losses(losses, inside, threshold):
    figure, rows = plt.subplots(2, 1, sharex=True, sharey=True, layout="constrained")
    bins = np.logspace(-6, 1.5, 61)
    for row, who, name, color in ((rows[0], inside, "In the training set", MEMBER), (rows[1], ~inside, "Left out", OUTSIDER)):
        row.hist(np.clip(losses[who], 1.01e-6, 30), bins=bins, color=color, rwidth=0.9)
        row.axvline(threshold, color=INK, linewidth=3, linestyle="--")
        row.set(xscale="log", title=name, ylabel="People")
        row.grid(axis="y", color=GRID)
        row.set_axisbelow(True)
    rows[0].annotate(f"threshold {threshold:.4f}", (threshold, 0.92), (12, 0), xycoords=("data", "axes fraction"), textcoords="offset points")
    rows[1].set_xticks([1e-6, 1e-4, 1e-2, 1], ["0.000001 or less", "0.0001", "0.01", "1"])
    rows[1].minorticks_off()
    rows[1].set_xlabel("Loss: low means sure and right, high means sure and wrong")
    save(figure, "losses")


def percent(plot):
    plot.xaxis.set_major_formatter(PercentFormatter(1, 0))
    plot.yaxis.set_major_formatter(PercentFormatter(1, 0))


def curve(a, b):
    """Every threshold once: the share of outsiders wrongly called members, and the share of members caught."""
    cuts = np.sort(np.concatenate([a, b]))
    return [np.concatenate([[0], np.searchsorted(np.sort(v), cuts, "right") / len(v)]) for v in (b, a)]


def draw_roc(a, b):
    figure, (whole, corner) = plt.subplots(1, 2, layout="constrained")
    false, true = curve(a, b)
    for plot, end, name in ((whole, 1, "The whole curve"), (corner, 0.05, "The corner: few false alarms")):
        plot.plot([0, end], [0, end], color=MUTED, linewidth=3, linestyle="--", label="guessing")
        plot.plot(false, true, color=OUTSIDER, linewidth=5, label="the attack", drawstyle="steps-post")
        plot.set(xlim=(0, end), ylim=(0, end), title=name, xlabel="Outsiders wrongly called members", aspect="equal")
        percent(plot)
        plot.grid(color=GRID)
    whole.set_ylabel("Members caught")
    whole.legend(loc="lower right", frameon=False)
    save(figure, "roc")


def draw_compare(results):
    """results: name -> a list of (member losses, outsider losses), one per repeat."""
    figure, plots = plt.subplots(2, 3, sharex=True, sharey=True, layout="constrained")
    grid = np.linspace(0, 1, 201)
    for plot, (name, runs) in zip(plots.flat, results.items()):
        lines = np.array([np.interp(grid, *curve(a, b)) for a, b in runs])
        plot.plot([0, 1], [0, 1], color=MUTED, linewidth=3, linestyle="--")
        plot.fill_between(grid, lines.min(0), lines.max(0), color=OUTSIDER, alpha=0.25, linewidth=0)
        plot.plot(grid, lines.mean(0), color=OUTSIDER, linewidth=4)
        plot.set(xlim=(0, 1), ylim=(0, 1), title=name, aspect="equal", xticks=(0, 0.5, 1), yticks=(0, 0.5, 1))
        percent(plot)
        plot.grid(color=GRID)
    figure.supylabel("Members caught")
    figure.supxlabel(f"Outsiders wrongly called members\nLine: average of {len(runs)} repeats.  Band: lowest to highest.  Dashes: guessing.")
    save(figure, "compare")
