# AIV Verification Packet (v2.2)

## Identification

| Field | Value |
|-------|-------|
| **Repository** | github.com/ImmortalDemonGod/PrimordialEncounters |
| **Change ID** | pe-blind-resolution |
| **Commits** | `50dbde426d`, `524bce3f9d`, `43c238fc1b`, `5bacc22831` |
| **Head SHA** | `5bacc22` |
| **Base SHA** | `f3bd664` |
| **Created** | 2026-12-28T01:30:43Z |

## Classification

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: component
  classification_rationale: "Blind challenge representation and audit contract affect every conditional trial."
  classified_by: "Primordial Encounters engineering owner"
  classified_at: "2026-12-28T01:30:43Z"
```

## Claims

1. test_no_precision_channel checks fixed DSN precision for each anonymized copy
2. Existing regression functions retained. Synthetic inputs now use DSN precision.
3. check_precision rejects both numeric and excess-precision values regardless of copy order
4. audit requires matching one-nanosecond attestations from custodian and scorer
5. REPLICATION.md marks the first assignment invalid and records the one-nanosecond replay contract

---

## Evidence References

| # | Evidence File | Commit SHA | Project file |
|---|---------------|------------|---------|
| 1 | .github/aiv-evidence/EVIDENCE_TESTS_TEST_SEARCH_READINESS.md | `50dbde426d795cab9841665949dcbbd80a996b4f` | tests/test_search_readiness.py |
| 2 | .github/aiv-evidence/EVIDENCE_PILOT_BUNDLE.md | `524bce3f9d01f656e253138115f9ec27c728b34b` | src/pilot_bundle.py |
| 3 | .github/aiv-evidence/EVIDENCE_SEARCH_READINESS.md | `43c238fc1b65e7b85061468e796d067e8a8033d2` | src/search_readiness.py |
| 4 | .github/aiv-evidence/EVIDENCE_DOCS_REPLICATION.MD.md | `5bacc22831c635b99a2d7c51c15627797d459ce5` | docs/REPLICATION.md |

### Class E (Intent Alignment)

Guide v3.1 Tasks 2 and 8 require blinded scoring with separate custody and independent verification. [Build Guide v3.1](../../BUILD_GUIDE.md)

### Class B (Referential Evidence)

**Claim 1-5:** Project file inventory at 5bacc22

- tests/test_search_readiness.py#L1-L90
- src/pilot_bundle.py#L1-L173
- src/search_readiness.py#L1-L97
- docs/REPLICATION.md#L1-L49

### Class A (Execution Evidence)

Fresh independent custody and witnessed score dc458139d3a0a834503721e3b060441398f0212a9348afc8f6f00882ff1b5066. Independent reduced QR confirms rank and 0.248% amplitude error for the 22.53-fold engineering control. All 92 durations have exactly three decimal places in microseconds. See repeat/verifier.json on the external pilot volume.

```text
python -m pytest -p no:cacheprovider -vv -ra tests
tests/test_constants.py::test_astronomical_unit_is_iau_2012_exact PASSED [  2%]
tests/test_constants.py::test_seconds_per_day_is_si_exact PASSED         [  5%]
tests/test_constants.py::test_days_per_julian_year_is_iau_exact PASSED   [  8%]
tests/test_constants.py::test_derived_km_s_to_au_day_conversion_is_consistent PASSED [ 11%]
tests/test_mars_pilot.py::test_timestamp PASSED                          [ 13%]
tests/test_mars_pilot.py::test_time_units PASSED                         [ 16%]
tests/test_mars_pilot.py::test_refit PASSED                              [ 19%]
tests/test_n_body_simulation.py::TestNBodySimulation::test_initialization PASSED [ 22%]
tests/test_n_body_simulation.py::TestNBodySimulation::test_project_structure PASSED [ 25%]
tests/test_parameter_sampler.py::test_conversion_constant_derives_from_official_sources PASSED [ 27%]
tests/test_parameter_sampler.py::test_sample_velocity_magnitude_matches_physical_expectation PASSED [ 30%]
tests/test_parameter_sampler.py::test_conversion_round_trip PASSED       [ 33%]
tests/test_parameter_sampler.py::test_sample_velocity_rejects_negative_sigma PASSED [ 36%]
tests/test_parameter_sampler.py::test_sample_velocity_zero_sigma_yields_zero_velocities PASSED [ 38%]
tests/test_parameter_sampler.py::test_sample_velocity_output_finite_and_shaped PASSED [ 41%]
tests/test_physical_clock.py::test_circular_orbit PASSED                 [ 44%]
tests/test_pilot_replay.py::test_real_report PASSED                      [ 47%]
tests/test_pilot_replay.py::test_reject_drift PASSED                     [ 50%]
tests/test_primordial_f004_walk.py::test_run_single_simulation_pbh_key_aliasing PASSED [ 52%]
tests/test_primordial_f004_walk.py::test_particle_labels_resolve_in_particle_data PASSED [ 55%]
tests/test_primordial_f004_walk.py::test_kick_failure_is_reported_pending_issue_31 PASSED [ 58%]
tests/test_residual_analysis.py::test_q_fom_function_exists PASSED       [ 61%]
tests/test_residual_analysis.py::test_q_fom_zero_residuals_returns_zero PASSED [ 63%]
tests/test_residual_analysis.py::test_q_fom_uniform_residuals_equals_k_sqrt_N PASSED [ 66%]
tests/test_residual_analysis.py::test_q_fom_hand_computed_small_case PASSED [ 69%]
tests/test_residual_analysis.py::test_q_fom_returns_finite_scalar PASSED [ 72%]
tests/test_residual_analysis.py::test_q_fom_is_time_maximum_not_mean PASSED [ 75%]
tests/test_residual_analysis.py::test_zero_residuals PASSED              [ 77%]
tests/test_residual_analysis.py::test_analytic_uniform PASSED            [ 80%]
tests/test_residual_analysis.py::test_invalid_zero_sigma PASSED          [ 83%]
tests/test_residual_analysis.py::test_empty_timesteps PASSED             [ 86%]
tests/test_residual_analysis.py::test_single_sso_single_timestep PASSED  [ 88%]
tests/test_search_readiness.py::test_anonymous_pair PASSED               [ 91%]
tests/test_search_readiness.py::test_one_mass PASSED                     [ 94%]
tests/test_search_readiness.py::test_no_precision_channel[0] PASSED      [ 97%]
tests/test_search_readiness.py::test_no_precision_channel[1] PASSED      [100%]
============================== 36 passed in 5.69s ==============================
```

### Class C (Negative)

Both copy positions rejected a single overprecise field. See receipts/leak-red.log for pre-fix failure. The initial assignment is disqualified. The nuisance control projects to zero within numerical precision.

### Class D (Static analysis)

Ruff passed on all added Python source and tests.

### Class F (Provenance)

The hooked packet follows the CLI dry run. Git supplied the four unique commits and file pairs. Corrected the generator's repository, classifier and test modification statement. Preserved original output in repeat/generated-packet.md.

## Verification Methodology

Separate custodian, isolated scoring, witnessed output and independent QR verification. See docs/REPLICATION.md.

## Known Limitations

DE440 includes prior Mars fitting. This conditional scaled engineering check cannot establish detectability. No held-out search.

## Summary

Uniform one-nanosecond precision removes the identified representation leak. Only the fresh exercise qualifies for review.
