"""Production clock regression independent of simulation constants."""

import numpy as np

from src.simulation_runner import run_single_simulation


def test_circular_orbit():
    """One Solar orbit must have the physical period, not a rescaled clock."""
    au, mu = 149597870700.0, 1.32712440041279419e20
    period = 2 * np.pi * np.sqrt(au**3 / mu) / (86400 * 365.25)
    speed = np.sqrt(mu / au) * 86400 / au
    args = (
        np.array([[0.0, 0.0, 0.0], [1.0, 0.0, 0.0]]),
        np.array([[0.0, 0.0, 0.0], [0.0, speed, 0.0]]),
        np.array([1.0, 0.0]),
        0.0,
        period,
        period / 4,
        "ias15",
        None,
    )
    t, pos, vel = run_single_simulation(args)
    print("orbit", t, pos[:, 1], vel[:, 1])
    np.testing.assert_allclose(t, np.arange(5) * period / 4, atol=1e-12, rtol=0)
    np.testing.assert_allclose(
        pos[[1, 4], 1], [[0, 1, 0], [1, 0, 0]], atol=1e-8, rtol=0
    )
    np.testing.assert_allclose(np.linalg.norm(vel[:, 1], axis=1), speed, rtol=1e-8)
    np.testing.assert_allclose(vel[0], args[1], rtol=1e-12)
