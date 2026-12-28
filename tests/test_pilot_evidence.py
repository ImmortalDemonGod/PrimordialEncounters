"""Exercise the receipt boundary without accessing custody or reserved data."""

import json
import pytest
from src.pilot_evidence import acquire, replay
from src.ranging import digest


def test_acquire(tmp_path):
    """Keep development rows only and refuse to replace modified evidence."""
    archive = tmp_path / "odyrange.txt"
    archive.write_text(
        "5 55 55 2007 JUN 01 12:02:01 1617775767.180 0\n5 55 55 2011 JUN 01 12:02:01 1617775767.180 0\n"
    )
    config = tmp_path / "config.json"
    config.write_text(
        json.dumps(dict(files={archive.name: digest(archive)}, training_year=2007))
    )
    acquire(config, tmp_path)
    passes = tmp_path / "development" / "passes.csv"
    assert "2011" not in passes.read_text()
    stamp = passes.stat().st_mtime_ns
    acquire(config, tmp_path)
    assert passes.stat().st_mtime_ns == stamp
    passes.write_text("changed")
    with pytest.raises(ValueError, match="drift"):
        acquire(config, tmp_path)


def test_require_replay(tmp_path):
    """A score witness alone cannot stand in for independent replay."""
    with pytest.raises(FileNotFoundError):
        replay(tmp_path, tmp_path / "missing", "x", 1.0)
