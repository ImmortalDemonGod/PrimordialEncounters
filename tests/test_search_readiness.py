"""Artificial-only challenge checks. No access to original or custody files."""

import json
import sys

import numpy as np
import pytest
import rebound

from src.pilot_bundle import check_precision, encode, evaluate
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
    with pytest.raises(ValueError, match="precision"):
        evaluate(config, blind, tmp_path / "leaking")
    payload["durations_us"] = [
        [f"{v:.3f}" for v in arm] for arm in payload["durations_us"]
    ]
    p.write_text(json.dumps(payload))
    out = tmp_path / "scores"
    evaluate(config, blind, out)
    s = out / "blind_scores.json"
    assert json.loads(s.read_text())["scores"][0]["amplitude"] == pytest.approx(
        1.0, abs=0.01
    )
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


@pytest.mark.parametrize("index", [0, 1])
def test_no_precision_channel(index):
    """A lone high-precision value must poison the challenge regardless of order."""
    original = np.array([2593643056.162, 1288765555.500, 2999999999.000])
    injected = original + np.array([0.000012345, -0.000634, 0.0049123])
    arms = encode([original, injected])
    assert all(len(value.partition(".")[2]) == 3 for arm in arms for value in arm)
    assert np.array_equal(check_precision(arms)[0], original)
    assert np.max(np.abs(check_precision(arms)[1] - injected)) <= 0.000501
    arms[index][0] = "2593643056.1620001"
    with pytest.raises(ValueError, match="precision"):
        check_precision(arms)
