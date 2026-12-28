"""Synthetic regressions for the calibrated clock and legacy safety boundary."""

import math

import numpy as np
import pytest

from src import analytic_impulse, ensemble_runner, n_body_simulation, simulation_runner

AU_M = 149597870700.0
MU = 1.32712440041279419e20
G_REF = MU * (365.25 * 86400 / math.tau) ** 2 / AU_M**3


@pytest.mark.parametrize("side", [-1, 1])
def test_impulse_points_toward_flyby(side):
    """With closest approach at t=1, only the transverse component survives."""
    mass = 1e-9
    zero = np.zeros(3)
    dv, time = analytic_impulse.calculate_velocity_kick(
        mass, np.array([-1.0, side, 0.0]), np.array([1.0, 0.0, 0.0]), zero, zero
    )
    assert time == 1
    np.testing.assert_allclose(dv, [0, side * 2 * G_REF * mass, 0], rtol=1e-13, atol=0)
    assert n_body_simulation.NBodySimulation(integrator="ias15").sim.G == pytest.approx(
        G_REF, rel=1e-14, abs=0
    )


@pytest.mark.parametrize("speed", [0.0, 1.0])
def test_degenerate_kick(speed):
    """A stationary or directly intersecting perturber supplies no impulse."""
    zero = np.zeros(3)
    dv, time = analytic_impulse.calculate_velocity_kick(
        1e-9, np.array([-1.0, 0.0, 0.0]), np.array([speed, 0.0, 0.0]), zero, zero
    )
    np.testing.assert_array_equal(dv, zero)
    assert time == speed


def test_disabled_kick_cannot_mutate_integrator():
    """Refuse the operation even when both labels resolve."""
    sim = n_body_simulation.NBodySimulation(integrator="ias15")
    sim.add_pbh(1.0, [0.0, 0.0, 0.0], [0.0, 0.0, 0.0], label="Sun")
    sim.add_pbh(1e-9, [-1.0, 1.0, 0.0], [1.0, 0.0, 0.0], label="PBH")
    with pytest.raises(RuntimeError, match="#29"):
        sim.apply_analytic_kick("PBH", "Sun")
    assert sim.sim.t == 0
    np.testing.assert_array_equal(sim.get_particle_state("Sun")[1], np.zeros(3))


def test_block_before_workers_or_outputs(monkeypatch, tmp_path):
    """No parallel pool, file writes or false member success."""
    monkeypatch.setattr(
        ensemble_runner.multiprocessing,
        "Pool",
        lambda *a, **kw: pytest.fail("worker launch"),
    )
    with pytest.raises(RuntimeError, match="#29"):
        simulation_runner.run_parallel_simulations(
            np.zeros((1, 3)), np.zeros((1, 3)), np.ones(1), 0, 1, 0.1, pbh_params={}
        )
    with pytest.raises(RuntimeError, match="#29"):
        ensemble_runner.run_ensemble(1, {}, {}, output_dir=str(tmp_path))
    with pytest.raises(RuntimeError, match="#29"):
        ensemble_runner.run_ensemble_member((0, {}, {}, {}, {}, str(tmp_path)))
    assert not list(tmp_path.iterdir())


def test_example_circular_states():
    """Use SI velocities independently of the example conversion."""
    pos, vel, mass = simulation_runner.circular_example()
    np.testing.assert_array_equal(np.linalg.norm(pos[1:], axis=1), [1, 5])
    np.testing.assert_allclose(
        np.linalg.norm(vel[1:], axis=1),
        np.sqrt(MU * mass[0] / (AU_M * np.array([1, 5]))) * 86400 / AU_M,
        rtol=1e-13,
    )
    np.testing.assert_array_equal((pos * vel).sum(axis=1), np.zeros(3))
    (t, x, v), absent = simulation_runner.run_parallel_simulations(
        pos, vel, mass, 0.0, 0.01, 0.001, integrator="ias15"
    )
    assert t[-1] == pytest.approx(0.01)
    assert x.shape == v.shape == (len(t), 3, 3)
    assert absent == (None, None, None)
    np.testing.assert_allclose(v[0], vel, rtol=1e-13)
