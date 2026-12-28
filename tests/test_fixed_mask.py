"""Check both injection orders on artificial timing data without any kernels."""

import math

import numpy as np

from src import ranging
from src.pilot_bundle import check_precision, encode
from src.recovery import design, score


def artificial_rows():
    """Repeat the 24-value synthetic pilot pattern across six months."""
    rows = []
    for month in (1, 2, 3, 7, 8, 9):
        for day in range(1, 5):
            for mission in ("5", "6"):
                rows.append(
                    {
                        "utc": f"2007-{month:02}-{day:02}",
                        "mission": mission,
                        "rx": str(14 + (month + day) % 3),
                        "line": len(rows),
                        "us": 1e6,
                    }
                )
    return rows


def inject(rows):
    """Associate the perturbation with the original row, never its filtered position."""
    return [dict(r, us=r["us"] + (r["line"] % 24) / 149.896229) for r in rows]


def outcome(rows, base):
    """Compare precision and all scored fields after the normal nuisance fit."""
    arms = encode([[r["us"] for r in arm] for arm in (rows, base)])
    y = (check_precision(arms)[0] - 1e6) * 149.896229
    template = np.array([r["line"] % 24 for r in rows], float)
    return arms, score(y, template, design(rows), 1)


def test_fixed_mask_equivalence(monkeypatch):
    """Elongation rejects day one and the monthly quota rejects day four."""
    monkeypatch.setattr(ranging.sp, "str2et", lambda t: int(t[8:10]))
    monkeypatch.setattr(ranging.sp, "spkpos", lambda body, t, *args: (t,))
    monkeypatch.setattr(
        ranging.sp, "vsep", lambda a, b: math.radians(14 if a == 1 else 16)
    )
    cfg = {"min_elongation": 15, "max_per_month": 2}
    rows = artificial_rows()
    base = ranging.select(rows, cfg)
    assert len(base) == 24
    assert all(int(r["utc"][-2:]) in (2, 3) for r in base)
    early = ranging.select(inject(rows), cfg)
    late = inject(base)
    assert early == late
    result = outcome(early, base)
    assert result == outcome(late, base)
    assert abs(result[1]["amplitude"] - 1) < 0.01

    # Negative control. A duration-dependent cut breaks the equivalence.
    def cut(sample):
        return [r for r in sample if r["us"] <= 1e6]

    assert cut(early) == []
    assert len(inject(cut(base))) == 24
