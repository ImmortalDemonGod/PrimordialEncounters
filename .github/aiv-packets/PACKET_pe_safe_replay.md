# AIV Verification Packet (v2.2)

## Identification

| Field | Value |
|-------|-------|
| **Repository** | github.com/ImmortalDemonGod/PrimordialEncounters |
| **Change ID** | pe-safe-replay |
| **Commits** | `99df4bee85`, `2cc530ae57`, `0fce1ae4b7`, `fb1fd90131`, `fa2097689e`, `d24f823b66`, `6edf7ae151`, `d3c61f7814`, `8380aae67e`, `cce1b8902a`, `ec0c6bfcdb` |
| **Head SHA** | `ec0c6bf` |
| **Base SHA** | `28c4077` |
| **Created** | 2026-12-28T22:00:27Z |

## Classification

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: component
  classification_rationale: "Conditional evidence verification gates every replay."
  classified_by: "Primordial Encounters engineering owner"
  classified_at: "2026-12-28T22:00:27Z"
```

## Claims

1. test_replay_drift explicitly enumerates the required independent verification flags
2. Existing checks retained, report helper extracted and negative cases added.
3. acquire preserves development and sealed counts under literal serialization
4. main keeps the acquire and audit dispatch after import ordering
5. check_rows verifies ten sites, 2007 dates, solver error and RMS
6. README documents offline ingestion, report invocation and legacy runner exclusion
7. Replication instructions require a separate score, ledgers and independent QR checks
8. Both injection orders preserve selected rows, encoded arms and fitted scores for a duration-independent mask. A duration cut changes membership.

---

## Evidence References

| # | Evidence File | Commit SHA | Project file |
|---|---------------|------------|---------|
| 1 | .github/aiv-evidence/EVIDENCE_TESTS_TEST_PILOT_EVIDENCE.md | `99df4bee8524c31391719f8808264273cce2c1bd` | tests/test_pilot_evidence.py |
| 2 | .github/aiv-evidence/EVIDENCE_PILOT_EVIDENCE.md | `2cc530ae57ab14528ca6d128477fd62b11804901` | src/pilot_evidence.py |
| 3 | .github/aiv-evidence/EVIDENCE_SEARCH_READINESS.md | `0fce1ae4b733b64c819074e4aeb3c9bd896cecb5` | src/search_readiness.py |
| 4 | .github/aiv-evidence/EVIDENCE_TESTS_TEST_PILOT_REPLAY.md | `fb1fd901315c48ddec9e7865336b946e7a371e7e` | tests/test_pilot_replay.py |
| 5 | .github/aiv-evidence/EVIDENCE_README.MD.md | `fa2097689e182e05cf900a255b906939c08a5e56` | README.md |
| 6 | .github/aiv-evidence/EVIDENCE_DOCS_REPLICATION.MD.md | `d24f823b66f479ac3ddf0ff4d06edcc1325ecefb` | docs/REPLICATION.md |
| 7 | .github/aiv-evidence/EVIDENCE_TESTS_TEST_PILOT_EVIDENCE.md | `6edf7ae151057b263093c1efa2ad24552080df60` | tests/test_pilot_evidence.py |
| 8 | .github/aiv-evidence/EVIDENCE_PILOT_EVIDENCE.md | `d3c61f7814165de8e4bcd1a8fcb5cc8342590298` | src/pilot_evidence.py |
| 9 | .github/aiv-evidence/EVIDENCE_SEARCH_READINESS.md | `8380aae67ea8485299123c5e9cacaac2e7eff4b7` | src/search_readiness.py |
| 10 | .github/aiv-evidence/EVIDENCE_TESTS_TEST_PILOT_EVIDENCE.md | `cce1b8902a7afe10c10a77e6d6766d70aeb3c386` | tests/test_pilot_evidence.py |
| 11 | .github/aiv-evidence/EVIDENCE_TESTS_TEST_FIXED_MASK.md | `ec0c6bfcdbfabce97416e1c2c989a98f6b83cb52` | tests/test_fixed_mask.py |

### Class E (Intent Alignment)

Approved v3.1 Tasks 1, 2 and 8. [Build Guide v3.1](../../BUILD_GUIDE.md)

### Class B (Referential Evidence)

**Claim 1-8:** Project file inventory at ec0c6bfcdb

- tests/test_pilot_evidence.py#L1-L64
- src/pilot_evidence.py#L1-L86
- src/search_readiness.py#L1-L106
- tests/test_pilot_replay.py#L1-L50
- README.md#L1-L149
- docs/REPLICATION.md#L1-L59
- tests/test_fixed_mask.py#L1-L67

### Class A (Execution Evidence)

Locked Python 3.11 environment with PE unset. The archive-dependent test remains pending for a separate authorized replay. The CLI's system interpreter has a different collection, so the explicit locked run is the source of these results.

```text
python -m pytest -p no:cacheprovider -vv -ra tests
tests/test_constants.py::test_astronomical_unit_is_iau_2012_exact PASSED [  2%]
tests/test_constants.py::test_seconds_per_day_is_si_exact PASSED         [  5%]
tests/test_constants.py::test_days_per_julian_year_is_iau_exact PASSED   [  7%]
tests/test_constants.py::test_derived_km_s_to_au_day_conversion_is_consistent PASSED [ 10%]
tests/test_fixed_mask.py::test_fixed_mask_equivalence PASSED             [ 12%]
tests/test_mars_pilot.py::test_timestamp PASSED                          [ 15%]
tests/test_mars_pilot.py::test_time_units PASSED                         [ 17%]
tests/test_mars_pilot.py::test_refit PASSED                              [ 20%]
tests/test_n_body_simulation.py::TestNBodySimulation::test_initialization PASSED [ 22%]
tests/test_n_body_simulation.py::TestNBodySimulation::test_project_structure PASSED [ 25%]
tests/test_parameter_sampler.py::test_conversion_constant_derives_from_official_sources PASSED [ 27%]
tests/test_parameter_sampler.py::test_sample_velocity_magnitude_matches_physical_expectation PASSED [ 30%]
tests/test_parameter_sampler.py::test_conversion_round_trip PASSED       [ 32%]
tests/test_parameter_sampler.py::test_sample_velocity_rejects_negative_sigma PASSED [ 35%]
tests/test_parameter_sampler.py::test_sample_velocity_zero_sigma_yields_zero_velocities PASSED [ 37%]
tests/test_parameter_sampler.py::test_sample_velocity_output_finite_and_shaped PASSED [ 40%]
tests/test_physical_clock.py::test_circular_orbit PASSED                 [ 42%]
tests/test_pilot_evidence.py::test_acquire PASSED                        [ 45%]
tests/test_pilot_evidence.py::test_require_replay PASSED                 [ 47%]
tests/test_pilot_evidence.py::test_replay_drift PASSED                   [ 50%]
tests/test_pilot_replay.py::test_real_report SKIPPED (requires frozen external PE inputs)
tests/test_pilot_replay.py::test_reject_drift PASSED                     [ 55%]
tests/test_primordial_f004_walk.py::test_run_single_simulation_pbh_key_aliasing PASSED [ 57%]
tests/test_primordial_f004_walk.py::test_particle_labels_resolve_in_particle_data PASSED [ 60%]
tests/test_primordial_f004_walk.py::test_kick_failure_is_reported_pending_issue_31 PASSED [ 62%]
tests/test_residual_analysis.py::test_q_fom_function_exists PASSED       [ 65%]
tests/test_residual_analysis.py::test_q_fom_zero_residuals_returns_zero PASSED [ 67%]
tests/test_residual_analysis.py::test_q_fom_uniform_residuals_equals_k_sqrt_N PASSED [ 70%]
tests/test_residual_analysis.py::test_q_fom_hand_computed_small_case PASSED [ 72%]
tests/test_residual_analysis.py::test_q_fom_returns_finite_scalar PASSED [ 75%]
tests/test_residual_analysis.py::test_q_fom_is_time_maximum_not_mean PASSED [ 77%]
tests/test_residual_analysis.py::test_zero_residuals PASSED              [ 80%]
tests/test_residual_analysis.py::test_analytic_uniform PASSED            [ 82%]
tests/test_residual_analysis.py::test_invalid_zero_sigma PASSED          [ 85%]
tests/test_residual_analysis.py::test_empty_timesteps PASSED             [ 87%]
tests/test_residual_analysis.py::test_single_sso_single_timestep PASSED  [ 90%]
tests/test_search_readiness.py::test_anonymous_pair PASSED               [ 92%]
tests/test_search_readiness.py::test_one_mass PASSED                     [ 95%]
tests/test_search_readiness.py::test_no_precision_channel[0] PASSED      [ 97%]
tests/test_search_readiness.py::test_no_precision_channel[1] PASSED      [100%]
======================== 39 passed, 1 skipped in 6.57s =========================
```

### Class C (Negative)

The metadata cut keeps 24 of 48 artificial rows in either order. The negative control keeps zero if duration is perturbed before its upper bound and 24 if perturbed afterwards. An isolated mutation rejecting durations over 1000000.1 microseconds failed the new test with insufficient passes. Regressions reject missing replay and altered attestations.

### Class D (Static analysis)

Ruff passed for tests/test_fixed_mask.py. Radon maximum complexity was 9. CLI typing findings remain unresolved. No whole-repository lint or typing clearance is claimed.

### Class F (Provenance)

The signed guide and original README precede the work. Evidence rows above use chronological project commits and their historical evidence paths, deduplicating the CLI hook records. The original verification is historical only. No new science or custody acceptance is inferred.

## Verification Methodology

Repeat the locked suite and independently regenerate the report, both ledgers, isolated score and QR audit against the final signed closure. Confirm denial when replay is absent. Reject any unexpected skip or difference.

## Known Limitations

The fixed mask is independent of the perturbed duration. This observation does not extend to residual-dependent selection. Original orbital fit response, calibration, physical sensitivity and scientific clearance remain open.

## Summary

The candidate preserves the conditional pilot and adds a synthetic equivalence regression. Independent replay remains pending.
