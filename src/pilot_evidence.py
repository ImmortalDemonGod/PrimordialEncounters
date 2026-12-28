"""Acquire the pinned local snapshot and verify independently produced receipts."""

import json
from math import isclose
from pathlib import Path
from tempfile import TemporaryDirectory

from .pilot_bundle import table, write
from .ranging import digest, load_inputs, parse_pass


def development(path, source):
    """Filter on the raw year before interpreting any observation."""
    count = 0
    rows = []
    for number, line in enumerate(path.read_text().splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        count += 1
        if 2002 <= int(line.split()[3]) <= 2010:
            rows.append(dict(parse_pass(line, number), source=source))
    return rows, count


def acquire(config, root):
    """Ingest already downloaded archives, retaining only the development split."""
    cfg = load_inputs(config, root)
    counts = {}
    rows = []
    for name, sha in sorted(cfg["files"].items()):
        if name.endswith(".txt") and "range" in name:
            batch, counts[name] = development(root / name, sha)
            rows.extend(batch)
    if len({(r["mission"], r["rx"], r["utc"]) for r in rows}) != len(rows):
        raise ValueError("duplicate pass")
    dest = root / "development"
    with TemporaryDirectory(dir=root) as tmp:
        folder = Path(tmp) / "development"
        folder.mkdir()
        table(folder / "passes.csv", rows)
        write(
            folder / "inventory.json",
            {"counts": counts, "inputs": cfg["files"], "config": digest(config)},
        )
        write(
            folder / "split.json",
            {
                "development": len(rows),
                "sealed": sum(counts.values()) - len(rows),
                "sealed_from": 2011,
                "passes_sha256": digest(folder / "passes.csv"),
            },
        )
        if dest.exists():
            if any(digest(dest / p.name) != digest(p) for p in folder.iterdir()):
                raise ValueError("inventory drift")
        else:
            folder.rename(dest)


def replay(private, independent, scorehash, amplitude):
    """Require a separate score, selected rows, light-time ledger and QR receipt."""
    receipt = json.loads((independent / "verifier.json").read_text())
    if (
        digest(independent / "blind_scores.json") != scorehash
        or receipt["score_sha256"] != scorehash
    ):
        raise ValueError("replay score mismatch")
    for name in ("pilot_ids.csv", "pilot_residuals.csv"):
        if digest(private / name) != digest(independent / name):
            raise ValueError("replay ledger mismatch")
    flags = (
        "passed",
        "independent_scores_match",
        "nuisance_control_absorbed",
        "uniform_three_decimal_us",
        "source_hashes_verified",
        "challenge_config_selection_verified",
        "witness_before_audit",
        "correct_rank",
    )
    if not all(receipt[k] is True for k in flags):
        raise ValueError("independent verification failed")
    if not isclose(receipt["amplitude_difference"], amplitude, rel_tol=1e-8):
        raise ValueError("independent amplitude mismatch")
    return digest(independent / "verifier.json")
