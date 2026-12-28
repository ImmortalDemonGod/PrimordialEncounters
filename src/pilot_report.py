"""Rebuild the selected-pass ledger and plots without receiving any blind keys."""

import argparse
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import dates

from .pilot_bundle import geometry, timings, write
from .recovery import residual


def render(rows, h, x, out):
    """Show DSN residuals, injected response and the numerical cross-check."""
    t = [datetime.fromisoformat(row["utc"]) for row in rows]
    post, _ = residual(h, x)
    panels = [
        (
            "Real pass residuals",
            [("Before local fit", "prefit_m", 1), ("After local fit", "postfit_m", 1)],
            "Metres",
        ),
        (
            "Unscaled simulated signal",
            [
                ("Before local fit", "physical_m", 1),
                ("After local fit", "projected", 1),
            ],
            "Metres",
        ),
        (
            "Solver disagreement",
            [("Fixed point minus bracketed", "check_m", 1000)],
            "Millimetres",
        ),
    ]
    fig, axes = plt.subplots(3, 1, figsize=(11, 8.5), sharex=True, layout="constrained")
    fig.suptitle(
        "Mars ranging  /  2007 conditional pilot",
        ha="left",
        x=0.065,
        weight="bold",
        fontsize=18,
    )
    for axis, (title, series, unit) in zip(axes, panels, strict=True):
        axis.set_title(title, loc="left", weight="bold")
        axis.axhline(0, color="#98a6b3", lw=0.7)
        for color, (name, k, scale) in zip(("#254a76", "#ca532c"), series):
            values = post if k == "projected" else np.array([r[k] for r in rows])
            axis.scatter(t, values * scale, s=25, label=name, c=color, alpha=0.85)
        axis.spines[["top", "right"]].set_visible(False)
        axis.set_ylabel(unit)
        axis.legend(frameon=False, ncol=2, loc="upper right", fontsize=8)
    axes[-1].xaxis.set_major_formatter(dates.DateFormatter("%b"))
    axes[-1].set_xlabel(
        "Corrected UTC receipt   •   Fixed DE440s   •   No discovery or sensitivity inference"
    )
    fig.savefig(out / "pilot.png", dpi=160)
    plt.close(fig)


def report(config, inputs, out):
    """Recompute physical inputs and summarize the two equal-weight RMS values."""
    out.mkdir(mode=0o700)
    rows, h, x, sigma, _ = geometry(config, inputs, out)
    timings(rows, h, x, sigma, out)
    summary = {
        k: float(np.sqrt(np.mean([row[k] ** 2 for row in rows])))
        for k in ("prefit_m", "postfit_m")
    }
    write(out / "rms.json", summary)
    render(rows, h, x, out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("config", "inputs", "out"):
        parser.add_argument("--" + arg, type=Path, required=True)
    args = parser.parse_args()
    report(args.config, args.inputs, args.out)
