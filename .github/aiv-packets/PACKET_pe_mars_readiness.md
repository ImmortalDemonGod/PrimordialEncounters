# AIV Verification Packet (v2.2)

## Identification

| Field | Value |
|-------|-------|
| **Repository** | github.com/ImmortalDemonGod/PrimordialEncounters |
| **Change ID** | pe-mars-readiness |
| **Commits** | `2f7cb5e720`, `9f6d26f8c7`, `37cac2a19d`, `37b6056038`, `e9fadd66d9`, `70a8401e63`, `6bf1bb398a`, `1db6e4c596`, `0d2d1b3027`, `55d158a716`, `31c899c584`, `5cda733b39`, `2f39bc7657`, `d0b93f910f`, `9fe3af665e`, `2e5f4ac1a4`, `b3fd4fb706`, `caf6b791f0`, `2f9896c2e7`, `2e9148e718`, `a89b216f81` |
| **Head SHA** | `a89b216` |
| **Base SHA** | `37c41be` |
| **Created** | 2026-12-28T01:21:58Z |

## Classification

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: component
  classification_rationale: "Shared orbit calibration and DSN observation model. No public release or detection claims."
  classified_by: "Primordial Encounters engineering owner"
  classified_at: "2026-12-28T01:21:58Z"
```

## Claims

1. BUILD_GUIDE.md names the pilot holdout boundary and separate production qualification
2. All tests on origin/master are retained with no changes to pre-existing test files.
3. README.md states both detection and sensitivity goals without reporting a discovery
4. test_circular_orbit pins quarter-period position and speed
5. NBodySimulation uses a solar gravitational parameter consistent with the internal clock
6. requirements.lock pins every installed pilot wheel by SHA256
7. mars-pilot.json pins the approved Odyssey and MRO byte digests and training year
8. test_timestamp checks the measured duration remains unchanged
9. parse_pass retains the corrected station tag and the unchanged observed duration
10. equivalent converts a microsecond of two-way delay to 149.896229 metres
11. score exposes the amplitude and postfit uncertainty
12. test_anonymous_pair refuses a modified score and metadata leakage
13. launch adds one massive flyby without mutating the baseline
14. evaluate rejects unexpected challenge metadata
15. audit rejects modified score receipts and refuses production eligibility
16. report exports RMS values and a three-panel plot using the same frozen inputs
17. test_real_report verifies real Mars ledger, solver agreement, RMS and plot signature
18. REPLICATION.md records the scaled control and the limits on production interpretation

---

## Evidence References

| # | Evidence File | Commit SHA | Project file |
|---|---------------|------------|---------|
| 1 | .github/aiv-evidence/EVIDENCE_BUILD_GUIDE.MD.md | `2f7cb5e720becfd767bac19319a749d9b24cc427` | BUILD_GUIDE.md |
| 2 | .github/aiv-evidence/EVIDENCE_README.MD.md | `9f6d26f8c7fab1cf2be103576a75b98d5e55d03b` | README.md |
| 3 | .github/aiv-evidence/EVIDENCE_TESTS_TEST_PHYSICAL_CLOCK.md | `37cac2a19d66b9490a5f782ed5a1ab6d1dbf9177` | tests/test_physical_clock.py |
| 4 | .github/aiv-evidence/EVIDENCE_N_BODY_SIMULATION.md | `37b6056038569e50e18704b377b5bebc2620da2d` | src/n_body_simulation.py |
| 5 | .github/aiv-evidence/EVIDENCE_REQUIREMENTS.LOCK.md | `e9fadd66d9fc2e8d214f7452867a1093f3a8f442` | requirements.lock |
| 6 | .github/aiv-evidence/EVIDENCE_CONFIG_MARS_PILOT.JSON.md | `70a8401e6307a4a7945bba494550433841cce9af` | config/mars-pilot.json |
| 7 | .github/aiv-evidence/EVIDENCE_TESTS_TEST_MARS_PILOT.md | `6bf1bb398a11058956bae39872d8a3ad50d00664` | tests/test_mars_pilot.py |
| 8 | .github/aiv-evidence/EVIDENCE_RANGING.md | `1db6e4c5967361a5d2678ad81bab0761d869dcdd` | src/ranging.py |
| 9 | .github/aiv-evidence/EVIDENCE_LIGHT_TIME.md | `0d2d1b302727de0a2edf161328fa488268ac4f8a` | src/light_time.py |
| 10 | .github/aiv-evidence/EVIDENCE_RECOVERY.md | `55d158a716526f5a263a47e2658cc89b164351ef` | src/recovery.py |
| 11 | .github/aiv-evidence/EVIDENCE_RANGING.md | `31c899c58466c904c2a3e441a72eefdc44ef1a03` | src/ranging.py |
| 12 | .github/aiv-evidence/EVIDENCE_RECOVERY.md | `5cda733b397b238d96fa25f8e67340c2bf09c2d1` | src/recovery.py |
| 13 | .github/aiv-evidence/EVIDENCE_TESTS_TEST_MARS_PILOT.md | `2f39bc765734f6b22f4b05bfed6d5e6df3382637` | tests/test_mars_pilot.py |
| 14 | .github/aiv-evidence/EVIDENCE_TESTS_TEST_PHYSICAL_CLOCK.md | `d0b93f910f7c6cf8c747892ace5de555033d61a9` | tests/test_physical_clock.py |
| 15 | .github/aiv-evidence/EVIDENCE_TESTS_TEST_SEARCH_READINESS.md | `9fe3af665ebb98f4d2e346d878aa9c8c2bbb83c4` | tests/test_search_readiness.py |
| 16 | .github/aiv-evidence/EVIDENCE_PILOT_SIGNAL.md | `2e5f4ac1a4253ff471320e506808065a75551157` | src/pilot_signal.py |
| 17 | .github/aiv-evidence/EVIDENCE_PILOT_BUNDLE.md | `b3fd4fb7061a292f9bc9b1d1c6a9bd892bec4259` | src/pilot_bundle.py |
| 18 | .github/aiv-evidence/EVIDENCE_SEARCH_READINESS.md | `caf6b791f049289d242fbdc084013d28d3fdd2ce` | src/search_readiness.py |
| 19 | .github/aiv-evidence/EVIDENCE_PILOT_REPORT.md | `2f9896c2e7b32ca2562d6a05c562f001986d1510` | src/pilot_report.py |
| 20 | .github/aiv-evidence/EVIDENCE_TESTS_TEST_PILOT_REPLAY.md | `2e9148e7182f842672f5349829b20609d2dc0db8` | tests/test_pilot_replay.py |
| 21 | .github/aiv-evidence/EVIDENCE_DOCS_REPLICATION.MD.md | `a89b216f816a8724c2f6ff46658fd75b3167999b` | docs/REPLICATION.md |

### Class E (Intent Alignment)

- [Runner issue](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29) motivates the separate no-kick physical control. This change does not close that issue.
- Approved local file: `git show 2f7cb5e:BUILD_GUIDE.md`, Tasks 1 and 2 plus the conditional portions of 6 through 8. Private thread destinations removed from tracked text.

### Class B (Referential Evidence)

**Claim 1-18:** The following file and line inventory locates the definitions and regression tests for the numbered properties. The execution receipts below provide the behavioral checks. These commits are not on the remote.
- `BUILD_GUIDE.md#L1-L298` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `README.md#L1-L137` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `config/mars-pilot.json#L1-L27` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `docs/REPLICATION.md#L1-L44` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `requirements.lock#L1-L24` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `src/light_time.py#L1-L97` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `src/n_body_simulation.py#L1-L403` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `src/pilot_bundle.py#L1-L145` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `src/pilot_report.py#L1-L82` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `src/pilot_signal.py#L1-L130` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `src/ranging.py#L1-L104` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `src/recovery.py#L1-L48` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `src/search_readiness.py#L1-L94` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `tests/test_mars_pilot.py#L1-L29` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `tests/test_physical_clock.py#L1-L30` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `tests/test_pilot_replay.py#L1-L45` at `a89b216f816a8724c2f6ff46658fd75b3167999b`
- `tests/test_search_readiness.py#L1-L68` at `a89b216f816a8724c2f6ff46658fd75b3167999b`

### Class A (Execution Evidence)

Direct candidate output, with host paths omitted:

```text
tests/test_constants.py::test_astronomical_unit_is_iau_2012_exact PASSED [  2%]
tests/test_constants.py::test_seconds_per_day_is_si_exact PASSED         [  5%]
tests/test_constants.py::test_days_per_julian_year_is_iau_exact PASSED   [  8%]
tests/test_constants.py::test_derived_km_s_to_au_day_conversion_is_consistent PASSED [ 11%]
tests/test_mars_pilot.py::test_timestamp PASSED                          [ 14%]
tests/test_mars_pilot.py::test_time_units PASSED                         [ 17%]
tests/test_mars_pilot.py::test_refit PASSED                              [ 20%]
tests/test_n_body_simulation.py::TestNBodySimulation::test_initialization PASSED [ 23%]
tests/test_n_body_simulation.py::TestNBodySimulation::test_project_structure PASSED [ 26%]
tests/test_parameter_sampler.py::test_conversion_constant_derives_from_official_sources PASSED [ 29%]
tests/test_parameter_sampler.py::test_sample_velocity_magnitude_matches_physical_expectation PASSED [ 32%]
tests/test_parameter_sampler.py::test_conversion_round_trip PASSED       [ 35%]
tests/test_parameter_sampler.py::test_sample_velocity_rejects_negative_sigma PASSED [ 38%]
tests/test_parameter_sampler.py::test_sample_velocity_zero_sigma_yields_zero_velocities PASSED [ 41%]
tests/test_parameter_sampler.py::test_sample_velocity_output_finite_and_shaped PASSED [ 44%]
tests/test_physical_clock.py::test_circular_orbit PASSED                 [ 47%]
tests/test_pilot_replay.py::test_real_report PASSED                      [ 50%]
tests/test_pilot_replay.py::test_reject_drift PASSED                     [ 52%]
tests/test_primordial_f004_walk.py::test_run_single_simulation_pbh_key_aliasing PASSED [ 55%]
tests/test_primordial_f004_walk.py::test_particle_labels_resolve_in_particle_data PASSED [ 58%]
tests/test_primordial_f004_walk.py::test_kick_failure_is_reported_pending_issue_31 PASSED [ 61%]
tests/test_residual_analysis.py::test_q_fom_function_exists PASSED       [ 64%]
tests/test_residual_analysis.py::test_q_fom_zero_residuals_returns_zero PASSED [ 67%]
tests/test_residual_analysis.py::test_q_fom_uniform_residuals_equals_k_sqrt_N PASSED [ 70%]
tests/test_residual_analysis.py::test_q_fom_hand_computed_small_case PASSED [ 73%]
tests/test_residual_analysis.py::test_q_fom_returns_finite_scalar PASSED [ 76%]
tests/test_residual_analysis.py::test_q_fom_is_time_maximum_not_mean PASSED [ 79%]
tests/test_residual_analysis.py::test_zero_residuals PASSED              [ 82%]
tests/test_residual_analysis.py::test_analytic_uniform PASSED            [ 85%]
tests/test_residual_analysis.py::test_invalid_zero_sigma PASSED          [ 88%]
tests/test_residual_analysis.py::test_empty_timesteps PASSED             [ 91%]
tests/test_residual_analysis.py::test_single_sso_single_timestep PASSED  [ 94%]
tests/test_search_readiness.py::test_anonymous_pair PASSED               [ 97%]
tests/test_search_readiness.py::test_one_mass PASSED                     [100%]
============================== 34 passed in 5.17s ==============================
```

- Base: 26 passed. Against base, tests/test_physical_clock.py fails with maximum position component error 0.89050562 AU. Candidate: python -m pytest -p no:cacheprovider -vv -ra tests with the frozen PE inputs, 34 passed, zero failed or skipped. See docs/REPLICATION.md for the replay contract.
- External receipts/final-suite.log SHA256 ba81cd48dbfa19bdbdceaba591e7bd4719cf615ab30fcec791659eec0069e921.
- Conditional challenge, 46 real 2007 passes, 10 sites. Committed score digest 8867ca0e692225b7c0244ca463d779e9e0fc5866d934944be79529fcb2934f94. Independent QR verifier confirmed rank and fractional amplitude error 8.16e-7 or less with the 22.53 times scaled engineering control. Unscaled expected postfit SNR 0.888. Private verifier aggregate SHA256 08e0b6a8706e7c4ef52f0ab8f9b576a438b62836b5973d80a05c1abc1b72f73d.
- Same pilot source as caf6b79. The report, replay regression and replication notes followed it. test_real_report validates the report on the frozen observations. It is subsequent evidence for the report change and did not run in the earlier commit.

### Class C (Negative)

**Claim 2:** No file changed under tests that existed on the base. Verify with `git diff --diff-filter=MD --name-only 37c41be..a89b216 -- tests`.

Holdout, source drift, malformed challenge, score tampering, rank degeneracy and full-scope refusal tests are in tests/test_pilot_replay.py, tests/test_mars_pilot.py and tests/test_search_readiness.py. No real-data discovery, unscaled detection or full search is claimed.

### Class D (Static analysis)

New pilot modules pass Ruff. The six pre-existing n_body_simulation.py findings match the base list. Mypy using the isolated interpreter reports missing SciPy and REBOUND type information. No clean type-check claim. Radon reports new production functions below 10. The untouched legacy kick function has complexity 12.

### Class F (Provenance)

The project-file commits above are actual Git history. Each carries one evidence file. Retrieve it with git show at that row's SHA. The installed pinned CLI and post-commit hook both record the same change. This table removes duplicate context rows, corrects the hardcoded packet repository name and uses actual commit SHAs instead of the evidence generator's parent SHA. Use the explicit suite receipt above for counts. The CLI subset count is not the full suite. Earlier claim-binding warnings remain visible in original evidence.

## Verification Methodology

Review artifacts offline. This packet was generated with aiv close --dry-run, corrected against Git and committed as packet-only metadata with normal hooks. The pinned CLI's automatic packet commit bypasses hooks, which the approved guide forbids.

## Known Limitations

DE440 response unqualified. Expanded bank, science clearance and production eligibility are blocked. Data and custody remain on external storage. Remote links to local-only revisions will not resolve before submission.

## Summary

21 atomic project commits. The local conditional engineering pilot requires independent replay and final audit before handoff.
