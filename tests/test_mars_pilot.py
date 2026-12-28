"""Blind and physical controls using artificial values only."""

import numpy as np
import pytest

from src.light_time import equivalent
from src.ranging import parse_pass
from src.recovery import score


def test_timestamp():
    row = parse_pass("6 26 26 2006 SEP 11 22:11:48 2593643056.162 77", 60)
    assert row["utc"] == "2006-09-11T22:11:47.999923"
    assert row["us"] == 2593643056.162
    with pytest.raises(ValueError):
        parse_pass("6 26 26 2006 SEP 11 22:11:48 2593643056.162 0", 60)


def test_time_units():
    assert equivalent(1e-6) == pytest.approx(149.896229)


def test_refit():
    X = np.ones((8, 1))
    t = np.arange(8.0)
    assert score(2 * t + 30, t, X, 1)["amplitude"] == pytest.approx(2)
    assert score(30 * X[:, 0], t, X, 1)["delta_chi2"] < 1e-16
    with pytest.raises(ValueError):
        score(t, X[:, 0], X, 1)
