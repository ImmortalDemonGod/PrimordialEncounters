"""Artificial-only challenge checks. No access to original or custody files."""

import json
import sys

import numpy as np
import pytest
import rebound

from src.pilot_bundle import evaluate
from src.pilot_signal import launch, particle
from src.search_readiness import audit, main


def test_anonymous_pair(tmp_path, monkeypatch):
    """A synthetic ranking and tampered score must be distinguishable."""
    blind = tmp_path / "blind"
    blind.mkdir()
    config = tmp_path / "sample.json"
    config.write_text("{}")
    signal = np.arange(24.0)
    payload = {
        "design": np.ones((24, 1)).tolist(),
        "sigma": 1,
        "template": signal.tolist(),
        "computed_s": np.ones(24).tolist(),
        "durations_us": [(1e6 + signal / 149.896229).tolist(), [1e6] * 24],
    }
    p = blind / "challenge.json"
    p.write_text(json.dumps(payload))
    out = tmp_path / "scores"
    evaluate(config, blind, out)
    s = out / "blind_scores.json"
    assert json.loads(s.read_text())["scores"][0]["amplitude"] == pytest.approx(1.0)
    s.write_text("{}")
    with pytest.raises(ValueError, match="digest"):
        audit(out, tmp_path)
    p.write_text(json.dumps(dict(payload, truth=True)))
    with pytest.raises(ValueError, match="metadata"):
        evaluate(config, blind, tmp_path / "bad")
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "entry",
            "audit",
            "--scope",
            "full",
            "--run",
            str(out),
            "--private",
            str(tmp_path),
            "--offline",
        ],
    )
    with pytest.raises(SystemExit) as err:
        main()
    assert err.value.code != 0


def test_one_mass():
    """Independent control adds one mass and leaves the control alone."""
    sim = rebound.Simulation()
    particle(sim, 1.0, [0.0] * 6)
    pert = launch(sim, 0.0, {"mass_g": 1e23, "speed_kms": 200, "impact_au": 2})
    assert sim.N == 1 and pert.N == 2
    assert pert.particles[1].vx < 0 and pert.particles[1].vz < 0
    assert pert.particles[1].m > 0
