"""Baseline integration while the legacy combined-force route is suspended."""

import numpy as np

from . import n_body_simulation
from .constants import DAYS_PER_CODE_TIME, G_CODE


def run_single_simulation(args):
    """Integrate a baseline in years, AU and AU/day.

    Any supplied perturbation raises before the generic integration error handler.
    Keep the tuple interface for baseline users and existing sampler clients.
    """
    (
        initial_positions,
        initial_velocities_au_day,
        masses,
        t_start_years,
        t_end_years,
        dt_years,
        integrator,
        pbh_params,
    ) = args

    if pbh_params is not None:
        raise RuntimeError(n_body_simulation.LEGACY_ERROR)

    # Convert units for REBOUND
    # Time step: years -> years / (2*pi)
    dt_rebound = dt_years * 2 * np.pi if dt_years else None
    # Velocities: AU/day -> AU / (years / 2*pi)
    initial_velocities_rebound = (
        initial_velocities_au_day * n_body_simulation.VELOCITY_DAY_TO_REBOUND
    )

    try:
        sim_instance = n_body_simulation.NBodySimulation(
            integrator=integrator, time_step=dt_rebound
        )

        # Add particles (assuming first particle is central body, others are planets/objects)
        # REBOUND adds the Sun by default if using add_solar_system, but here we add manually
        # based on input arrays. We need labels.
        labels = [f"body_{i}" for i in range(len(masses))]
        if len(masses) > 0:
            labels[0] = "Sun"  # Assume first is Sun
        # TODO: Improve labeling mechanism if needed

        for i in range(len(masses)):
            sim_instance.add_pbh(  # Using add_pbh as a generic particle adder
                mass=masses[i],
                position=initial_positions[i],
                velocity=initial_velocities_rebound[i],
                label=labels[i],
            )

        # Set initial simulation time
        sim_instance.sim.t = t_start_years * 2 * np.pi

        return _baseline_series(
            sim_instance, len(masses), t_start_years, t_end_years, dt_years, dt_rebound
        )

    except (ValueError, RuntimeError, TypeError, IndexError, ArithmeticError) as exc:
        print(f"Error during simulation run: {exc}")
        return None, None, None


def _baseline_series(
    sim_instance, count, t_start_years, t_end_years, dt_years, dt_rebound
):
    """Store the same particle set at each output time in AU and AU/day."""
    # --- Data Storage Setup ---
    n_steps = (
        int(np.ceil((t_end_years - t_start_years) / dt_years)) if dt_years else 100
    )  # Estimate steps
    times_out = np.zeros(n_steps + 1)
    positions_out = np.zeros((n_steps + 1, count, 3))
    velocities_out = np.zeros((n_steps + 1, count, 3))  # Store in AU/day

    times_out[0] = sim_instance.get_simulation_time()
    initial_state = sim_instance.get_particle_data()
    for i, p_data in enumerate(initial_state):
        positions_out[0, i, :] = p_data["position"]
        # Convert velocity back to AU/day for output consistency
        velocities_out[0, i, :] = (
            p_data["velocity"] / n_body_simulation.VELOCITY_DAY_TO_REBOUND
        )
    # --- End Data Storage Setup ---

    # --- Main Integration Loop ---
    current_step = 0
    target_rebound_time = t_end_years * 2 * np.pi

    while sim_instance.sim.t < target_rebound_time and current_step < n_steps:
        next_time_rebound = min(sim_instance.sim.t + dt_rebound, target_rebound_time)
        sim_instance.integrate_to_time(
            next_time_rebound / (2 * np.pi)
        )  # Integrate using years
        current_step += 1

        times_out[current_step] = sim_instance.get_simulation_time()
        current_state = sim_instance.get_particle_data()
        if len(current_state) != count:
            raise RuntimeError("Baseline particle count changed")
        for i, p_data in enumerate(current_state):
            positions_out[current_step, i, :] = p_data["position"]
            velocities_out[current_step, i, :] = p_data["velocity"] / DAYS_PER_CODE_TIME

    # Trim arrays to actual steps taken
    times_out = times_out[: current_step + 1]
    positions_out = positions_out[: current_step + 1, :, :]
    velocities_out = velocities_out[: current_step + 1, :, :]

    print(
        f"Simulation loop finished at t = {sim_instance.get_simulation_time():.4f} years."
    )
    return times_out, positions_out, velocities_out


def run_parallel_simulations(
    initial_positions,
    initial_velocities_au_day,
    masses,
    t_start_years,
    t_end_years,
    dt_years,
    integrator="leapfrog",
    pbh_params=None,
):
    """Return a baseline and empty comparison, rejecting perturbations before dispatch."""
    if pbh_params is not None:
        raise RuntimeError(n_body_simulation.LEGACY_ERROR)
    args = (
        initial_positions,
        initial_velocities_au_day,
        masses,
        t_start_years,
        t_end_years,
        dt_years,
        integrator,
        None,
    )
    return run_single_simulation(args), (None, None, None)


def circular_example():
    """Return example positions, tangential velocities in AU/day and solar mass ratios."""
    masses = np.array([1.0, 1e-6, 1e-5])
    positions = np.array([[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [0.0, 5.0, 0.0]])
    v1, v2 = np.sqrt(G_CODE * masses[0] / np.array([1.0, 5.0])) / DAYS_PER_CODE_TIME
    velocities = np.array([[0.0, 0.0, 0.0], [0.0, v1, 0.0], [-v2, 0.0, 0.0]])
    return positions, velocities, masses


def baseline_example():
    """Exercise the baseline without starting an ensemble or requesting ephemerides."""
    (times, _, _), _ = run_parallel_simulations(
        *circular_example(), 0.0, 0.01, 0.001, integrator="ias15"
    )
    if times is None or not np.isclose(times[-1], 0.01):
        raise RuntimeError("Incomplete baseline")
    print(
        f"Baseline completed at {times[-1]:.3f} Julian years. PBH runs disabled pending #29."
    )


if __name__ == "__main__":
    baseline_example()
