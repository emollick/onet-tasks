"""Charts for the model note."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .simulate import interval

INK, RUST, GREY = "#1F3A4D", "#B5482F", "#8FA9B8"


def _style(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=8)


def figures(r, folder):
    """Write triggers.png (base case against triggers) and lantern.png (missed payments and letters)."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    cfg, bal = r["cfg"], r["balance"]
    T = r["base"].total
    lo, hi = interval(r["sim"]["dollars"] / bal * 100, cfg["interval"])
    x, n = T["month"], 84
    fig, ax = plt.subplots(figsize=(6.6, 2.75), dpi=200)
    ax.fill_between(x[:n], lo[:n], hi[:n], color=GREY, alpha=.35, lw=0)
    ax.plot(x[:n], (T["gross_default"].cumsum() / bal * 100)[:n], color=INK, lw=2)
    tool = r["bridge"].iloc[0]
    k = cfg["pool_months"]
    ax.plot(k, [tool[f"Month {i}"] * 100 for i in k], color=GREY, marker="o", ms=4, lw=1, ls="--")
    for m, v in cfg["triggers"].items():
        ax.plot(int(m), v * 100, marker="D", color=RUST, ms=6)
        ax.annotate(f"{v:.2%}", (int(m), v * 100), textcoords="offset points", xytext=(-6, 6), fontsize=8, color=RUST, ha="right")
    ax.text(73, 12.4, "New base case,\n90% interval", color=INK, fontsize=8, va="bottom", ha="center")
    ax.text(45, 8.0, "Current tool", color="#5F7886", fontsize=8)
    ax.text(61.2, 19.2, "Trigger level", color=RUST, fontsize=8)
    ax.set_xlim(0, n)
    ax.set_ylim(0, 23)
    ax.set_xticks(range(0, n + 1, 12))
    ax.set_xlabel("Months after cut-off", fontsize=8)
    ax.set_ylabel("% of cut-off balance", fontsize=8)
    _style(ax)
    fig.tight_layout()
    fig.savefig(folder / "triggers.png")
    plt.close(fig)

    q = r["quarterly"]
    q = q[q.index >= "2021Q1"]
    i = np.arange(len(q))
    fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 3.0), dpi=200, sharex=True, gridspec_kw={"height_ratios": [2.2, 1]})
    a.plot(i, q["rate"] * 100, color=INK, marker="o", ms=3.5, lw=1.2)
    a.plot(i, q["fitted"] * 100, color=RUST, lw=1.4)
    a.plot(i, q["without step"] * 100, color=RUST, lw=1.2, ls=":")
    a.set_ylim(0, 3.4)
    a.set_ylabel("% missing a\npayment, monthly", fontsize=8)
    a.text(5.3, 2.1, "Actual", color=INK, fontsize=8)
    a.text(12.1, 2.72, "Model", color=RUST, fontsize=8)
    a.text(13.2, 0.85, "Model without the step", color=RUST, fontsize=8)
    b.bar(i, q["letters"], color=GREY, width=.7)
    b.set_ylabel("Red Butte\nletters", fontsize=8)
    b.set_xticks(i[::2])
    b.set_xticklabels([str(p) for p in q.index[::2]], fontsize=8)
    _style(a)
    _style(b)
    fig.tight_layout()
    fig.savefig(folder / "lantern.png")
    plt.close(fig)
