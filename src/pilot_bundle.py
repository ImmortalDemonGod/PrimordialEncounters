"""Build immutable public geometry and verifier-controlled blinded copies."""

import csv
import json
import re
import secrets
import time

import numpy as np

from .light_time import equivalent, prediction
from .pilot_signal import template
from .ranging import digest, inventory, load_inputs, select
from .recovery import design, residual, score


def write(path, data):
    """Never replace a previous receipt."""
    with path.open("x") as f:
        json.dump(data, f, indent=2, sort_keys=True, allow_nan=False)


def table(path, rows):
    """Export a labelled ledger without rounding."""
    with path.open("x", newline="") as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]))
        out.writeheader()
        out.writerows(rows)


def geometry(config, root, out):
    """Generate only the prespecified training sample and its physical response."""
    cfg = load_inputs(config, root)
    rows, counts = inventory(root, cfg)
    selected = select(rows, cfg)
    table(out / "pilot_ids.csv", selected)
    write(
        out / "inventory.json",
        {
            "counts": counts,
            "training_year": 2007,
            "eligible_year_count": len(rows),
            "selected": len(selected),
            "selection_hash": digest(out / "pilot_ids.csv"),
            "holdout": "2011 onward sealed",
            "config": digest(config),
        },
    )
    data = [prediction(row) for row in selected]
    h, report = template(root, cfg, data)
    report.update(
        {"production_eligible": False, "mode": "conditional", "epoch": cfg["epoch_utc"]}
    )
    write(out / "geometry.json", report)
    x = design(data)
    post, _coeff = residual(np.array([r["prefit_m"] for r in data]), x)
    for row, err, value in zip(data, post, h, strict=True):
        row.update(postfit_m=err, physical_m=value)
    table(out / "pilot_residuals.csv", data)
    sigma = equivalent(np.linalg.norm(cfg["weight_ns"]) * 1e-9)
    return data, h, x, sigma, cfg


def timings(data, h, x, sigma, out):
    """Development-only timings. No trial labels or science statistics."""
    y = np.array([r["prefit_m"] for r in data])
    values = []
    for _ in range(10):
        start = time.perf_counter()
        score(y, h, x, sigma)
        middle = time.perf_counter()
        score(y + h, h, x, sigma)
        values.append([middle - start, time.perf_counter() - middle])
    worst = max(map(sum, values))
    write(
        out / "budget.json",
        {
            "seconds_null_and_injected": values,
            "pilot_pairs": 10,
            "pilot_nulls": 10,
            "slowest_pair_s": worst,
            "expansion_authorized": False,
            "background": "fixed DE440s",
            "full_bank_cost": None,
            "reason": "Original fit response and scientific clearance unavailable",
        },
    )


def check_precision(arms):
    """Reject either copy if even one duration leaves the DSN nanosecond grid."""
    for arm in arms:
        for value in arm:
            if (
                not isinstance(value, str)
                or re.fullmatch(r"[0-9]+[.][0-9]{3}", value) is None
            ):
                raise ValueError("unexpected DSN precision")
    return np.asarray(arms, dtype=float)


def encode(arms):
    """Apply exactly the same rounding and fixed-width fractional digits to both arms."""
    formatted = [[format(v, ".3f") for v in arm] for arm in arms]
    rounded = check_precision(formatted)
    if np.max(np.abs(rounded - np.asarray(arms))) > 0.000501:
        raise ValueError("excess quantization error")
    return formatted


def prepare(config, root, private, blind):
    """Custodian only. Freeze provenance and write a separate unlabeled challenge."""
    private.mkdir(mode=0o700)
    blind.mkdir(mode=0o700)
    data, h, x, sigma, cfg = geometry(config, root, private)
    timings(data, h, x, sigma, private)
    projected, _ = residual(h, x)
    norm = np.linalg.norm(projected)
    if norm < 1e-10:
        raise ValueError("signal lost to nuisance fit")
    scale = max(1.0, cfg["blind_target_snr"] * sigma / norm)
    hidden = secrets.randbelow(2)
    measured = np.array([r["us"] for r in data])
    copies = [measured.copy(), measured.copy()]
    copies[hidden] += scale * h / equivalent(1e-6)
    public = {
        "design": x.tolist(),
        "sigma": sigma,
        "template": h.tolist(),
        "computed_s": [r["computed_s"] for r in data],
        "durations_us": encode(copies),
    }
    write(blind / "challenge.json", public)
    write(
        private / "truth.json",
        {
            "index": hidden,
            "scale": scale,
            "configuration": digest(config),
            "challenge": digest(blind / "challenge.json"),
            "postfit_snr": norm / sigma,
            "grid_ns": 1,
        },
    )


def evaluate(config, blind, out):
    """Score anonymous copies. The scorer never accepts truth or a source path."""
    out.mkdir(mode=0o700)
    p = blind / "challenge.json"
    obj = json.loads(p.read_text())
    if set(obj) != {"design", "sigma", "template", "computed_s", "durations_us"}:
        raise ValueError("unexpected challenge metadata")
    x = np.array(obj["design"])
    h = np.array(obj["template"])
    values = check_precision(obj["durations_us"])
    if values.shape != (2, len(h)) or not 24 <= len(h) <= 48:
        raise ValueError("invalid coverage")
    fits = [
        score(equivalent(v * 1e-6 - np.array(obj["computed_s"])), h, x, obj["sigma"])
        for v in values
    ]
    answer = out / "blind_scores.json"
    write(
        answer,
        {
            "grid_ns": 1,
            "scores": fits,
            "challenge": digest(p),
            "configuration": digest(config),
        },
    )
    write(out / "commitment.json", {"score_sha256": digest(answer)})
