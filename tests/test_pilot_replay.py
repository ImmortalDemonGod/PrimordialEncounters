"""Frozen real-data regression. Never open or regenerate the blind key."""

import csv
import json
import os
from pathlib import Path

import numpy as np
import pytest

from src.pilot_report import report
from src.ranging import load_inputs, select


def test_real_report(tmp_path):
    """Exercise the offline production entry with saved real observations."""
    if "PE" not in os.environ:
        pytest.skip("requires frozen external PE inputs")
    root = Path(os.environ["PE"]) / "inputs"
    out = tmp_path / "pilot"
    report(Path("config/mars-pilot.json"), root, out)
    manifest = json.loads((out / "inventory.json").read_text())
    assert manifest["selected"] == 46
    assert sum(manifest["counts"].values()) == 9321
    assert (out / "pilot.png").read_bytes().startswith(b"\x89PNG")
    with (out / "pilot_residuals.csv").open() as f:
        rows = list(csv.DictReader(f))
    check_rows(rows, out)


def check_rows(rows, out):
    """Check the station, date and independent timing requirements."""
    assert len({r["rx"] for r in rows}) == 10
    assert all(r["utc"].startswith("2007-") for r in rows)
    assert max(abs(float(r["check_m"])) for r in rows) < 0.01
    rms = json.loads((out / "rms.json").read_text())
    for field in ("prefit_m", "postfit_m"):
        values = np.array([float(r[field]) for r in rows])
        assert rms[field] == pytest.approx(np.linalg.norm(values) / np.sqrt(len(rows)))


def test_reject_drift(tmp_path):
    """Wrong file hash and reserved-interval input both fail closed."""
    config = tmp_path / "config.json"
    (tmp_path / "example").write_text("bad")
    config.write_text(json.dumps({"files": {"example": "wrong"}}))
    with pytest.raises(ValueError, match="source drift"):
        load_inputs(config, tmp_path)
    with pytest.raises(ValueError, match="outside training"):
        select([{"utc": "2011-01-01"}], {})
