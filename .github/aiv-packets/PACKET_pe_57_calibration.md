# AIV Verification Packet (v2.2)

## Identification

| Field | Value |
|-------|-------|
| **Repository** | github.com/ImmortalDemonGod/PrimordialEncounters |
| **Change ID** | pe-57-calibration |
| **Commits** | `db5ae31cab`, `c8ca3e68a8`, `2d812a2237`, `af59304fd3`, `a7892a3817`, `dda1850172`, `71fb918858`, `e373e017de`, `b370ddfadd`, `a51932cedd` |
| **Head SHA** | `a51932c` |
| **Base SHA** | `478e921` |
| **Created** | 2026-12-28T23:29:37Z |

## Classification

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: component
  classification_rationale: "Calibrated impulse and explicit refusal affect runner behavior."
  classified_by: "Primordial Encounters engineering owner"
  classified_at: "2026-12-28T23:29:37Z"
```

## Claims

1. Synthetic tests require attractive signed impulses and prohibit worker launch before legacy refusal
2. G_CODE converts DE440 solar GM using the IAU astronomical unit and Julian year divided by tau
3. No repulsive sign remains. Both impacts give attraction of magnitude 2 G_CODE M over b v
4. The integrator uses G_CODE and refuses a superposed impulse before time or velocity changes
5. Three and four body requests with actual sampler keys must raise before insertion or impulse
6. Any non-null PBH request raises before workers or the catch block while baseline output uses AU per day
7. Both ensemble entry points refuse before sampling or writing and the example runs only a baseline
8. The documented shell passes PE to child processes and explicitly separates the verifier and scorer
9. Only full instructions invoke flyby_benchmark and audit follows witness and replay preparation
10. README names both baseline examples and the combined-force refusal

## Evidence References

| # | Evidence File | Commit SHA | Project file |
|---|---------------|------------|---------|
| 1 | .github/aiv-evidence/EVIDENCE_TESTS_TEST_FORCE_SAFETY.md | `db5ae31cab576c9c4752bd9852ccf1a557b8c786` | tests/test_force_safety.py |
| 2 | .github/aiv-evidence/EVIDENCE_CONSTANTS.md | `c8ca3e68a87cf49797ab3ee06babc46ca0f92aa6` | src/constants.py |
| 3 | .github/aiv-evidence/EVIDENCE_ANALYTIC_IMPULSE.md | `2d812a2237b1bf6dc889873404d92c9d44fe536d` | src/analytic_impulse.py |
| 4 | .github/aiv-evidence/EVIDENCE_N_BODY_SIMULATION.md | `af59304fd33ea679768a18c5c8cc4dcae1bf00af` | src/n_body_simulation.py |
| 5 | .github/aiv-evidence/EVIDENCE_TESTS_TEST_PRIMORDIAL_F004_WALK.md | `a7892a38170866f3708bde106c8e279a606495cd` | tests/test_primordial_f004_walk.py |
| 6 | .github/aiv-evidence/EVIDENCE_SIMULATION_RUNNER.md | `dda18501720e82907239f0c3878e3e9a9afe72bf` | src/simulation_runner.py |
| 7 | .github/aiv-evidence/EVIDENCE_ENSEMBLE_RUNNER.md | `71fb918858de1d6e4f9b5f5220441717fea535e5` | src/ensemble_runner.py |
| 8 | .github/aiv-evidence/EVIDENCE_DOCS_REPLICATION.MD.md | `e373e017de2484a5c680b8dc53c255d9bdf7a762` | docs/REPLICATION.md |
| 9 | .github/aiv-evidence/EVIDENCE_BUILD_GUIDE.MD.md | `b370ddfadd80d3cf04d82faecb1e2a74d3828736` | BUILD_GUIDE.md |
| 10 | .github/aiv-evidence/EVIDENCE_README.MD.md | `a51932cedd59018c27b8aa0a1d88f3879459b4ea` | README.md |

### Class E (Intent Alignment)

[Build Guide v3.1](../../BUILD_GUIDE.md) Tasks 2 and 8, conditional branch. [Review](https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900). Preserve the pilot and prevent a second force. No Task 4 integration.

### Class B (Referential Evidence)

**Claim 1-10:** Project files at a51932c in table order.

- tests/test_force_safety.py#L1-L86
- src/constants.py#L1-L29
- src/analytic_impulse.py#L1-L161
- src/n_body_simulation.py#L1-L234
- tests/test_primordial_f004_walk.py#L1-L68
- src/simulation_runner.py#L1-L170
- src/ensemble_runner.py#L1-L431
- docs/REPLICATION.md#L1-L65
- BUILD_GUIDE.md#L1-L317
- README.md#L1-L150

### Class A (Execution Evidence)

Locked Python 3.11 test output follows. The new force specification initially produced five failures and two passes against the base. Both baseline module examples then completed at 0.010 Julian years. Locked Python 3.11 project snapshot at a51932c, PE unset, supersedes automatic partial test collection for these ten commits.

```text
$ python -m pytest -p no:cacheprovider -vv -ra tests
tests/test_constants.py::test_astronomical_unit_is_iau_2012_exact PASSED [  2%]
tests/test_constants.py::test_seconds_per_day_is_si_exact PASSED         [  4%]
tests/test_constants.py::test_days_per_julian_year_is_iau_exact PASSED   [  6%]
tests/test_constants.py::test_derived_km_s_to_au_day_conversion_is_consistent PASSED [  8%]
tests/test_fixed_mask.py::test_fixed_mask_equivalence PASSED             [ 10%]
tests/test_force_safety.py::test_impulse_points_toward_flyby[-1] PASSED  [ 12%]
tests/test_force_safety.py::test_impulse_points_toward_flyby[1] PASSED   [ 14%]
tests/test_force_safety.py::test_degenerate_kick[0.0] PASSED             [ 17%]
tests/test_force_safety.py::test_degenerate_kick[1.0] PASSED             [ 19%]
tests/test_force_safety.py::test_disabled_kick_cannot_mutate_integrator PASSED [ 21%]
tests/test_force_safety.py::test_block_before_workers_or_outputs PASSED  [ 23%]
tests/test_force_safety.py::test_example_circular_states PASSED          [ 25%]
tests/test_mars_pilot.py::test_timestamp PASSED                          [ 27%]
tests/test_mars_pilot.py::test_time_units PASSED                         [ 29%]
tests/test_mars_pilot.py::test_refit PASSED                              [ 31%]
tests/test_n_body_simulation.py::TestNBodySimulation::test_initialization PASSED [ 34%]
tests/test_n_body_simulation.py::TestNBodySimulation::test_project_structure PASSED [ 36%]
tests/test_parameter_sampler.py::test_conversion_constant_derives_from_official_sources PASSED [ 38%]
tests/test_parameter_sampler.py::test_sample_velocity_magnitude_matches_physical_expectation PASSED [ 40%]
tests/test_parameter_sampler.py::test_conversion_round_trip PASSED       [ 42%]
tests/test_parameter_sampler.py::test_sample_velocity_rejects_negative_sigma PASSED [ 44%]
tests/test_parameter_sampler.py::test_sample_velocity_zero_sigma_yields_zero_velocities PASSED [ 46%]
tests/test_parameter_sampler.py::test_sample_velocity_output_finite_and_shaped PASSED [ 48%]
tests/test_physical_clock.py::test_circular_orbit PASSED                 [ 51%]
tests/test_pilot_evidence.py::test_acquire PASSED                        [ 53%]
tests/test_pilot_evidence.py::test_require_replay PASSED                 [ 55%]
tests/test_pilot_evidence.py::test_replay_drift PASSED                   [ 57%]
tests/test_pilot_replay.py::test_real_report SKIPPED (requires frozen
tests/test_pilot_replay.py::test_reject_drift PASSED                     [ 61%]
tests/test_primordial_f004_walk.py::test_run_single_simulation_pbh_key_aliasing[3] PASSED [ 63%]
tests/test_primordial_f004_walk.py::test_run_single_simulation_pbh_key_aliasing[4] PASSED [ 65%]
tests/test_primordial_f004_walk.py::test_particle_labels_resolve_in_particle_data PASSED [ 68%]
tests/test_residual_analysis.py::test_q_fom_function_exists PASSED       [ 70%]
tests/test_residual_analysis.py::test_q_fom_zero_residuals_returns_zero PASSED [ 72%]
tests/test_residual_analysis.py::test_q_fom_uniform_residuals_equals_k_sqrt_N PASSED [ 74%]
tests/test_residual_analysis.py::test_q_fom_hand_computed_small_case PASSED [ 76%]
tests/test_residual_analysis.py::test_q_fom_returns_finite_scalar PASSED [ 78%]
tests/test_residual_analysis.py::test_q_fom_is_time_maximum_not_mean PASSED [ 80%]
tests/test_residual_analysis.py::test_zero_residuals PASSED              [ 82%]
tests/test_residual_analysis.py::test_analytic_uniform PASSED            [ 85%]
tests/test_residual_analysis.py::test_invalid_zero_sigma PASSED          [ 87%]
tests/test_residual_analysis.py::test_empty_timesteps PASSED             [ 89%]
tests/test_residual_analysis.py::test_single_sso_single_timestep PASSED  [ 91%]
tests/test_search_readiness.py::test_anonymous_pair PASSED               [ 93%]
tests/test_search_readiness.py::test_one_mass PASSED                     [ 95%]
tests/test_search_readiness.py::test_no_precision_channel[0] PASSED      [ 97%]
tests/test_search_readiness.py::test_no_precision_channel[1] PASSED      [100%]
SKIPPED [1] tests/test_pilot_replay.py:18: requires frozen external PE inputs
======================== 46 passed, 1 skipped in 4.15s =========================
```

### Class C (Negative)

No test files deleted. Seven assertion lines removed in a7892a3, including one retained label check and six checks expecting combined forcing or silent continuation. Explicit refusal tests replace those behaviors. Earlier 37b6056 removed the obsolete G equality and 50dbde4 adjusted the amplitude tolerance. No new skip added. check_rows checks ten sites, 2007 dates, solver error and RMS. It does not independently establish monthly quotas or elongation cuts.

### Class D (Static analysis)

Touched Python files have 12 Ruff findings versus 29 on the base. One broad exception in analytic_impulse, two in n_body_simulation and nine inherited ensemble findings remain. Radon reports run_single_simulation B (7), legacy ensemble functions C (11, 17, 17). No clean type or lint claim.

### Class F (Provenance)

The signed project commits precede this metadata correction. Each current evidence record identifies its project commit, baseline and positive diff ranges. Original packet tables remain historical. Use the evidence blob at each listed commit for earlier versions of reused filenames. The current table and corrected references supersede parent-only pins.

## Verification Methodology

Compare signed transverse impulses against the independently scaled physical expectation. Verify no integrated kick mutation, no PBH worker or output, calibrated example states and valid baseline execution. Parse fenced Bash commands and check PE propagation only with a disposable path. Compare current file bytes to project revisions and check every cited range.

## Known Limitations

Independent replay pending. The archive-backed test requires separate inventory authority and was skipped. No observation access, witness creation, blind scoring, scientific clearance or production eligibility in this correction.

## Summary

Conditional corrections only. A failure of direction, magnitude, early refusal or child environment propagation falsifies the corresponding claim. Do not accept a skipped archive test as complete replay.
