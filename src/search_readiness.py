"""Offline conditional pilot. No command can open the production sample."""

import argparse
import csv
import json
from pathlib import Path

from .pilot_bundle import evaluate, prepare, write
from .pilot_evidence import acquire, replay
from .ranging import digest


def verify_receipts(run, private):
    """Bind the committed scores to the custodian and verify the pre-unblinding receipt."""
    path = run / "blind_scores.json"
    scorehash = digest(path)
    commit = json.loads((run / "commitment.json").read_text())
    if commit["score_sha256"] != scorehash:
        raise ValueError("score digest mismatch")
    if (private / "witness.sha256").read_text().split()[0] != scorehash:
        raise ValueError("unwitnessed score")
    scores = json.loads(path.read_text())
    key = json.loads((private / "truth.json").read_text())
    if key.get("grid_ns") != 1 or scores.get("grid_ns") != 1:
        raise ValueError("missing DSN precision attestation")
    for field in ("configuration", "challenge"):
        if key[field] != scores[field]:
            raise ValueError("inconsistent inputs")
    return scores["scores"], key, scorehash


def audit(run, private):
    """Verifier only. Report a conditional recovery without printing the key."""
    scores, key, receipt = verify_receipts(run, private)
    positive = scores[key["index"]]
    negative = scores[1 - key["index"]]
    delta = positive["amplitude"] - negative["amplitude"]
    error = abs(delta / key["scale"] - 1)
    ranked = positive["delta_chi2"] > negative["delta_chi2"]
    with (private / "pilot_residuals.csv").open() as f:
        rows = list(csv.DictReader(f))
    maximum = max(abs(float(r["check_m"])) for r in rows)
    ok = ranked and error <= 0.20 and maximum <= 0.01 and 24 <= len(rows) <= 48
    verification = replay(private, run.parent / "replay", receipt, delta)
    result = {
        "engineering_complete": ok,
        "independent_verification_sha256": verification,
        "mode": "conditional",
        "engineering_checks": ok,
        "production_eligible": False,
        "measured_passes": len(rows),
        "grid_ns": 1,
        "independent_solver_max_m": maximum,
        "correct_rank": ranked,
        "relative_error": error,
        "amplitude_difference": delta,
        "injection_scale": key["scale"],
        "unscaled_postfit_snr": key["postfit_snr"],
        "score_sha256": receipt,
        "absorbed_fraction": 1 - positive["post_norm"] / positive["pre_norm"],
        "full_gates": {
            "original_fit": "not_run",
            "bank_calibration": "not_run",
            "sensitivity": "not_run",
            "independent_science": "not_run",
        },
        "blocker": "No qualified independent background or original fit response",
    }
    write(run / "readiness.json", result)
    if not ok:
        raise ValueError("pilot acceptance failure")


def main():
    """Dispatch offline commands with role-specific input contracts."""
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    local = subs.add_parser("acquire", help="Inventory a frozen local snapshot")
    local.add_argument("--inputs", type=Path, required=True)
    local.add_argument("--config", type=Path, required=True)
    for cmd, names in {
        "prepare-pilot": "config inputs blind private",
        "pilot": "config blind out",
        "audit": "run private scope",
    }.items():
        p = subs.add_parser(cmd)
        p.add_argument("--offline", required=True, action="store_true")
        for name in names.split():
            p.add_argument(
                "--" + name, required=True, type=Path if name != "scope" else str
            )
    args = parser.parse_args()
    if args.command == "acquire":
        acquire(args.config, args.inputs)
    elif args.command == "prepare-pilot":
        prepare(args.config, args.inputs, args.private, args.blind)
    elif args.command == "pilot":
        evaluate(args.config, args.blind, args.out)
    elif args.scope == "conditional":
        audit(args.run, args.private)
    else:
        parser.error("full scope blocked: unavailable original fit response")


if __name__ == "__main__":
    main()
