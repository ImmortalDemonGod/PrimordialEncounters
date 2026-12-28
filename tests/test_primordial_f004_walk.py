"""Retain F004 sampler and particle-label contracts under the combined-force guard."""

import numpy as np
import pytest

from src.parameter_sampler import generate_pbh_sample
from src.simulation_runner import run_single_simulation


@pytest.mark.parametrize("count", [3, 4])
def test_run_single_simulation_pbh_key_aliasing(count, monkeypatch):
    """The actual sampler keys reach the explicit refusal before particle insertion."""
    from src.n_body_simulation import NBodySimulation

    params = generate_pbh_sample(1)[0]
    assert {
        "mass_msun",
        "impact_param_au",
        "velocity_au_day",
        "t_encounter_years",
    } <= params.keys()
    monkeypatch.setattr(
        NBodySimulation, "add_pbh", lambda *a, **kw: pytest.fail("particle insertion")
    )
    monkeypatch.setattr(
        NBodySimulation,
        "apply_analytic_kick",
        lambda *a, **kw: pytest.fail("extra kick"),
    )
    args = (
        np.zeros((count, 3)),
        np.zeros((count, 3)),
        np.ones(count),
        0.0,
        0.1,
        0.001,
        "leapfrog",
        params,
    )
    with pytest.raises(RuntimeError, match="#29"):
        run_single_simulation(args)


def test_particle_labels_resolve_in_particle_data():
    """
    Labels are tracked in NBodySimulation._particle_labels (REBOUND particles carry
    no label attribute), and get_particle_data must resolve from that list — not the
    old dead getattr(p, 'label') pattern that always fell back to 'particle_i'
    (PR #21 review: CodeRabbit + issues #52/#54).
    """
    from src.n_body_simulation import NBodySimulation

    sim = NBodySimulation(integrator="ias15")
    sim.add_pbh(
        mass=1e-12,
        position=[10.0, 0.0, 0.0],
        velocity=[0.0, 1.0, 0.0],
        label="PBH_test",
    )
    data = sim.get_particle_data()
    assert len(data) == 1
    assert data[0]["label"] == "PBH_test", (
        f"get_particle_data returned label {data[0]['label']!r} — labels must resolve "
        f"from _particle_labels, not a getattr fallback"
    )
    # And the state lookup path agrees
    pos, vel = sim.get_particle_state("PBH_test")
    assert pos is not None and vel is not None
