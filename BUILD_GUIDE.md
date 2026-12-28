**Build a system that searches real Solar System tracking observations for primordial black hole (PBH) flybys.** First recover a hidden test signal after fitting real Mars ranging data. Then, if the original ephemeris fit can be accounted for, measure false alarms and determine which physical signals the search can resolve.

**Execution erratum 1 to v3.1 (28 December 2026).** The [approved original](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f7cb5e720becfd767bac19319a749d9b24cc427/BUILD_GUIDE.md) remains the scientific specification. The runner now refuses combined forcing pending Task 4. Examples demonstrate baselines only. Use the conditional setup below and [replication instructions](docs/REPLICATION.md). Full-route commands remain future work.


**Enduring scientific goal** Establish whether a PBH flyby leaves a recoverable signal in real tracking observations after orbital fitting. A paper-worthy contribution would demonstrate a detection method with calibrated false alarms or quantify where recovery fails under documented data, noise and fitting assumptions. Simulated perturbations are controls. A conditional pilot alone cannot establish either result.

**Version 3.1 | Proposed final guide | 27 December 2026** • Preserved v3 • Combined review • V3 audit

## Project Charter & Role Definition

**Architect** Miguel Ingram owns the science goal, scope, approval to execute, release and merge. **Implementer** The Primordial Encounters engineering owner delivers the working code and reproducible evidence in [PrimordialEncounters](https://github.com/ImmortalDemonGod/PrimordialEncounters).

**Reviewers** The BBRL AIV reviewer checks engineering evidence independently. AI CHIP reviews this design. A separate scientific reviewer with orbit determination and statistical search expertise remains unassigned. Miguel selects that reviewer before scientific clearance. Credit the data providers, software authors and actual contributors.

## What You’re Building

Deliver the first working search on a small set of real Odyssey and Mars Reconnaissance Orbiter (MRO) passes. Predict the radio travel time, fit the background and look for a hidden injected flyby. Preserve the originals and seal observations from 2011 onward. Expand only when the early checks support it.

**Choose the deliverable at setup.** DE440 already incorporates Mars tracking. Holding out later dates locally cannot remove that history. Unless the original fit response can be verified, deliver a **conditional search rehearsal** on real measurements against fixed DE440. Report residuals, signal lost to the local fit, blind pilot scores and measured cost. This product can pass engineering review while remaining ineligible for production. An independent search requires the full qualification and validation below.

**Execution boundary** After Miguel approves the final guide and authorizes execution, make the local code changes, install necessary verified free dependencies in isolation, acquire public inputs and run the tests and simulations for the qualified scope. Keep data and scratch on the external drive. Spending, external submission, remote writes, publication, deployment and merge each require explicit authorization. Protect the holdout. Leave population limits, scientific announcements and presentation claims for a separately reviewed analysis.

## Working With an Agent

> Read the guide. Explain which background is available, what the first real-pass test proves and what could erase a flyby. Show the scope, checks and resource limits. After authorization, complete the applicable tasks and hand over the evidence, failures and remaining decisions.

## Repository structure

Extend `src/constants.py`, `src/n_body_simulation.py` and `src/simulation_runner.py`. Keep `src/flyby_benchmark.py` for the physical control. Separate `src/ranging.py`, `src/light_time.py`, `src/recovery.py` and the thin `src/search_readiness.py` command interface. Pair these with `tests/test_*.py`, `config/tran-v3.json`, `config/mars-pilot.json`, `requirements.lock`, `BUILD_GUIDE.md`, `README.md` and `docs/REPLICATION.md`. Keep raw files, kernels, wheels, manifests with local paths, caches, run records and holdout access outside Git.

## Setup and source checks

### Qualify the background before committing to the full run

Limit the initial access check to two working hours with existing, authorized free sources. Record links, versions, coverage, missing inputs and the route in `background.json`. Check [DE440’s observation history](https://ssd.jpl.nasa.gov/doc/Park.2021.AJ.DE440.pdf#page=9) against both mission IDs and dates. Do not infer independence from a different file name or a later release.

**Route A.** Obtain a documented solution excluding the tested tracking observations, including indirect reuse through prior fits. Verify its input inventory, time span, reference frame, station coverage, uncertainty and exclusion log against the pass manifest.

**Route B.** Obtain the original measurement selection, weights and correlations, priors, constraints, parameterization, derivatives and normal equations with the observation-to-parameter mapping, or equivalent full-refit access. Verify the original solution and residuals against an archived reference within its documented precision. Compare the response to at least one weak and one loud injection with an independently computed full refit, within 5% in weighted signal norm. Normal equations alone cannot establish this response.

**Fallback.** If neither route is substantiated or the independent review is missing, default to the conditional product. When inputs are available but testing is pending, use the pilot to finish qualification. Cap extra qualification work at four local compute hours within the total budget. Before expansion, require written reviewer acceptance of A or B. Log the evidence missing from each rejected route. No open-ended search for inaccessible files.

**Scope by outcome** Every route completes Tasks 1 and 2, the pilot portions of Tasks 6 and 7, and Task 8 replay. If background qualification, reviewer availability or capacity for expansion is missing, stop there with a conditional handoff. Only a qualified, budgeted run expands through Tasks 3 to 7 and repeats Task 8 at full scale. A failed engineering check is a blocked pilot, never a conditional pass.

### Prepare the workspace and verification

Use the existing macOS external drive and Python 3.11. Verify capacity, free package provenance, wheel availability, compiled dependencies, data terms, station history, time coverage and reviewer access before timed work. Record any missing dependency. Do not disturb the older local checkout or its untracked NPZ files. Record availability of a separate blind-key custodian, the AIV reviewer and an orbit-determination reviewer. The AIV reviewer may hold the key if independent of development. Without a custodian, preserve the unblinded diagnostics and stop before claiming recovery. Without a science reviewer, finish the conditional pilot and queue the science packet. Never substitute self-review.

1. Check [master at 37c41bee](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/37c41beefe9d1f47684803d4efa6c1dfccb5893a), [#29](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29), overlapping [#18](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/18), the [runner](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/37c41beefe9d1f47684803d4efa6c1dfccb5893a/src/simulation_runner.py#L74-L145), [engine](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/37c41beefe9d1f47684803d4efa6c1dfccb5893a/src/n_body_simulation.py#L6-L56), [constants](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/37c41beefe9d1f47684803d4efa6c1dfccb5893a/src/constants.py), [sampler](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/37c41beefe9d1f47684803d4efa6c1dfccb5893a/src/parameter_sampler.py), [ensemble](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/37c41beefe9d1f47684803d4efa6c1dfccb5893a/src/ensemble_runner.py#L46-L98), [residual code](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/37c41beefe9d1f47684803d4efa6c1dfccb5893a/src/residual_analysis.py), [tests](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/37c41beefe9d1f47684803d4efa6c1dfccb5893a/tests) and [README](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/37c41beefe9d1f47684803d4efa6c1dfccb5893a/README.md). Record any upstream drift and reconcile the plan before proceeding.

2. Read [paper pp. 6–8](https://arxiv.org/pdf/2312.17217v3#page=6), [Horizons vector settings](https://ssd-api.jpl.nasa.gov/doc/horizons.html), [JPL physical parameters](https://ssd.jpl.nasa.gov/astro_par.html), [small-body data](https://ssd-api.jpl.nasa.gov/doc/sbdb.html) and the pinned build’s [REBOUND documentation](https://rebound.hanno-rein.de/). Freeze the exact inputs and numerical thresholds below before looking at results. These are proposed project choices where the article leaves details open. Verify [Tran’s mock recovery](https://arxiv.org/html/2312.17217#A1), [Thoss and Burkert](https://arxiv.org/pdf/2409.04518#page=8) and the [Cline correction](https://arxiv.org/abs/2409.01993) before interpreting sensitivity.

3. Follow [Start PR](https://github.com/Black-Box-Research-Labs/aiv-workflow/blob/f6607a503f9a83317e84d9c013beb6a0b87e387c/skills/start-pr/SKILL.md), [AIV workflow](https://github.com/Black-Box-Research-Labs/aiv-workflow/tree/f6607a503f9a83317e84d9c013beb6a0b87e387c), [CLI](https://github.com/Black-Box-Research-Labs/aiv-protocol/blob/474899f9d380759c668e4bd3bf71baa884ce1c22/README.md) and [repo configuration](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/37c41beefe9d1f47684803d4efa6c1dfccb5893a/.aiv-workflow.yml). Use a fresh, clean, external-drive clone as the primary base and an isolated branch/worktree from verified origin/master. Preserve all other checkouts, worktrees, untracked files and historical evidence. Show the ritual, intent, scope, review plan and unresolved prerequisites before editing.

4. Verify CLI provenance, `aiv status`, effective hooks path, executable pre-commit and pre-push hooks and their actual interpreter. Compare installed commands with the pins. If missing, resolve only the authorized prerequisite in isolation. Prove a valid atomic change passes and an invalid staging set and bypassed history are rejected in disposable external fixtures. Capture exit codes. Never bypass hooks or overwrite existing hooks.

5. After signoff, use `aiv begin pe-mars-readiness --description "Validate real Mars ranging and blind PBH recovery"` with an unused context. First project file via `aiv commit BUILD_GUIDE.md` with the approved repository-safe guide, then one project file per `aiv commit` with its generated evidence even if the active context permits batching. Supply message, risk, rationale, summary, falsifiable claim, the approved guide as intent for the full scope and #29 for the runner repair per CLI. Plain Git with hooks does not qualify. Propose R2 for shared physics and interface changes, reassess against the spec. Close with the change packet and classes A–F per config. Keep immutable test logs, source lines, negative searches, regression comparisons, intent and provenance tied to their actual commits.

**Input check** Freeze the JPL files in Task 1, the reference and comparison cases in Task 3, the Task 6 kernels before Task 2 and the pilot protocol before Task 2 and the full blind trial plan before Task 7. All thresholds marked as project gates are proposed engineering tests. Approve and hash them before examining outcomes. Keep failed runs. Changing a threshold requires a new version, reason and fresh independent test. Check [Tudat’s two-leg model tests](https://github.com/tudat-team/tudat/blob/c5f3d4f52a04eb514aabe1cdfe3903c15d41152b/tests/src/astro/observation_models/unitTestNWayRangeObservationModel.cpp) as an independent reference. Verify conventions before comparing reduced ranges.

## Task 1. Read real Mars tracking data and record the starting baseline

**Goal** Load both JPL files and show exactly what the unchanged project can run.

**Requirements** Record OS, architecture, interpreter, packages and compiled REBOUND version. Resolve a compatible Python 3.11 environment with NumPy, SciPy, REBOUND, Matplotlib, tqdm, pytest, SpiceyPy and the selected time and fitting libraries. Check actual imports, including optional demo dependencies. Lock exact versions and hashes after validation. The current requirements are unpinned. Confirm the volume is mounted and writable. The following archive-backed test requires separate inventory clearance. Before running the following commands set PE to a fresh external run directory, and redirect all tool caches there. Stop if any data or scratch path resolves to internal storage. Avoid legacy NPZ loading (#37).

```bash
: "${PE:?Set PE to a fresh approved external directory}"
export PE
export TMPDIR="$PE/tmp" XDG_CACHE_HOME="$PE/cache" MPLCONFIGDIR="$PE/mpl"
export PIP_CACHE_DIR="$PE/pip" PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
mkdir -p "$TMPDIR" "$XDG_CACHE_HOME" "$MPLCONFIGDIR" "$PIP_CACHE_DIR"
git rev-parse HEAD
python -VV
python -m pip freeze
python -c 'from src import simulation_runner, n_body_simulation, parameter_sampler, residual_analysis, ensemble_runner'
python -m pytest -p no:cacheprovider --collect-only -q tests
python -m pytest -p no:cacheprovider -vv -ra tests
```

Use [JPL Planetary Observational Data](https://ssd.jpl.nasa.gov/planets/obs_data.html) and retain the headers. Both files contain reduced Deep Space Network (DSN) two-way travel times corrected to the Mars system barycentre using spacecraft orbit estimates. Each row represents a tracking pass. The files contain measurements, with no prediction subtracted. Cite Konopliv et al., Icarus 211, 401–428 (2011), as requested by JPL.

- [Odyssey](https://ssd.jpl.nasa.gov/dat/planets/odyrange2002-2013.txt) • 7,328 rows, 19 Feb 2002 to 31 Dec 2013. SHA-256 `e7ba38c7fb3658d27d0b04a1947e006f1e00a56f36d8cf0b8cad67c00f8f0994`.

- [MRO](https://ssd.jpl.nasa.gov/dat/planets/mrorange2006-2013.txt) • 1,993 rows, 11 Sep 2006 to 10 Jan 2014 despite the filename. SHA-256 `180f9358b5a678c66837ebb0ee3fa0e7490dfaa1b805a1eaaec9d2eadd931d30`.

Preserve source hash and line, mission, transmitting and receiving station, raw UTC receipt, round-trip microseconds and trailing field. DSS 24/25/26 require subtracting 77 μs from the receive timestamp once. The ninth field tracks that convention in these files. Validate it against station and header. Never subtract it from the measured duration. Keep 2002 through 2010 for development. Restrict 2011 onward to checksum, schema and inventory checks until separate approval. Enforce the split in the loader before fitting or plotting.

**Acceptance evidence**

- [ ] Save exact commands, exit status, collected test IDs, pass/fail/skip reasons, import errors and the Task 2 orbit trace from a separate harness against the base. Distinguish blocked execution, inherited failures and genuine passes. Require real engine initialization even if the placeholder test passes. Recheck the same harness on the candidate.

- [ ] Save `inventory.json`, `passes.csv` for development and the sealed split manifest. Reconcile all 9,321 rows. The first MRO row is mission 6, DSS 26, 2006-09-11 22:11:48 UTC, 2593643056.162 μs, tag 77. Expect corrected receipt 22:11:47.999923 UTC and unchanged duration. Reject corrupt bytes, bad units, duplicates and leaked holdout IDs. Report changed source hashes for review instead of silently refreshing.

## Task 2. Calibrate the clock and recover a hidden signal in real passes

**Goal** Check a known orbit, then find one blinded injection in actual tracking measurements.

**Requirements** The pre-calibration engine sets G = 4π² while the runner multiplies years by 2π and converts AU/day by 365.25/(2π). For the proposed internal clock retain τ = 2π × Julian years. Define D = 365.25 × 86400 seconds and A = 149597870700 metres. Set code G = GM☉ × (D/2π)² / A³ for solar mass ratios, with JPL GM☉ = 1.32712440041279419 × 10²⁰ m³/s². Convert velocities back on output. Remove reliance on equality to the impulse module’s G. Audit every affected caller and example. Explain changed physical values while keeping the public time, shape and label contract.

**Acceptance evidence**

- [ ] In `tests/test_n_body_simulation.py` exercise `run_single_simulation` with Sun mass 1, massless tracer at (1,0,0) AU, speed √(GM☉/A) m/s along +y converted independently to AU/day. Predict T = 2π√(A³/GM☉) seconds. Sample T/4 and T with IAS15. Require position error ≤10⁻⁸ AU, relative speed error ≤10⁻⁸ and conversion round-trip relative error ≤10⁻¹². Show why the previous constant fails.

### First real-pass test

**Select before reading residuals.** Use January through December 2007, within training data. In each month take the first two eligible passes per mission in corrected UTC order, breaking ties by source line. Apply the Task 6 station and 15° rules using metadata and geometry only. Keep missing slots empty. Hash the selection and require at least 24 passes, both missions, three stations and coverage on both sides of 1 July. Report insufficient coverage rather than choosing a friendlier sample.

**Run the smallest complete calculation.** Use the Task 6 two-leg calculation on these rows. Verify the 1 μs test and compare 20 of the selected passes, stratified by site, to the independent calculation before scoring. Use a deliberately limited weighted fit with mission intercepts, one reference station and identifiable station offsets. Freeze weights from calibration metadata before fitting. Document rank and unmodelled terms. Never treat this fit as a global ephemeris adjustment.

**Hide one injection.** Use direct paired IAS15 gravity with the calibrated units and Task 3 body and direction conventions, bypassing the unrepaired runner for this independent control. Use Task 7’s epoch targeting for 1 July 2007, 2 AU nominal impact, 200 km/s and 10²³ g. Derive the two-leg perturbation at each pass. The custodian independently generates the injection and privately randomizes its assignment to one of two copies, leaving the other unchanged. If needed, scale the engineering control to expected postfit signal-to-noise 20 using the frozen weights. Log the physical amplitude and scale separately. No hidden labels or original-row differences may reach the scorer.

**Score before unblinding.** Add the signal to measured durations before the frozen cut. Refit the same nuisance terms in both hypotheses. Rank the two blind copies by improvement in weighted χ² with one nonnegative flyby amplitude. Record the score, fitted amplitude, uncertainty and input hashes for both before revealing the key. Require the injected copy to rank first and the difference in fitted amplitudes to recover the hidden addition within 20%. A tie, leak, zero projected template or failed timing check blocks the pilot. Show a nuisance-like injection is absorbed. This test establishes the measurement path only.

- [ ] Save `pilot_ids.csv`, `pilot_residuals.csv`, `blind_scores.json`, score digest, separate key receipt, fit coefficients, prefit and postfit signal norms and timing. Independently replay the frozen copies. Compare the control to the repaired runner before reusing its templates.

### Measure cost before expanding

**Proposed local limits** Use at most two CPU workers, half of initially available RAM and the lesser of 20 GiB or half of free external storage. Record actual available resources before starting. Bound the pilot to 60 minutes of elapsed computation, including the first signal test, 10 paired refits and 10 null scores. Stop safely at the limit. These are planning limits, not measured performance.

**Forecast** Time cold generation and warm loading separately. Record wall and CPU seconds, peak resident memory, bytes saved and scratch peak. If background qualification is available, before a full launch, time one complete bank search on development rows, including nuisance refits, masks and vetoes. Measure a representative nonlinear validation batch. Include this sizing work in the overall 24-hour elapsed compute ceiling, including qualification and independent replay. Do not touch reserved observations.

Count 52 date/sign/impact templates when amplitude scaling is valid. Otherwise count every actual mass-dependent template. Budget at least 3,000 null searches, 1,200 physical injections and 100 loud controls, plus impostors, calibration comparisons, alternatives and replay. Forecast serial time from measured preparation plus job counts times the slowest representative per-job costs. Use measured parallel throughput only. Apply a 2× safety margin to forecast time and storage. Save the arithmetic in `budget.json` before dispatching batches.

**Reuse only after validation.** Key cached templates by source SHA, physical parameters, timestamps, background, corrections, masks and fit configuration. Compare against fresh calculations at extremes and off-grid examples using Task 7’s interpolation, mismatch and refit gates. On failure regenerate directly and recost. Check actual use after each batch of at most 100 searches. Checkpoint and stop before exceeding any ceiling. Return the conditional pilot and measured shortfall, or a blocked receipt if incomplete. Escalate an explicit revised resource plan to Miguel. Never trim sample counts silently or buy compute.

- [ ] On the full route after Task 3, run the frozen body set alone. Require correct initial vectors, finite increasing times, positive ranges, unchanged labels, agreement with independent direct REBOUND control at the same settings to 10⁻⁸ AU in range and relative energy drift ≤10⁻⁷ over 20 years. Compare against the corrected baseline again after Task 4. A legacy unit error is not the regression oracle.

## Task 3. Pin a reproducible flyby

**Goal** Reconstruct the published encounter with documented assumptions.

**Requirements**

- **Published case** Tran et al. v3, Table 1 and §III.A use grouped planets and moons, Horizons initial conditions, WHFast, 10²¹ g, 450 AU from the Solar System barycentre, Π₀ = φ₀ = 0, α = 2/450 radians, β = π and 200 km/s. Use the PDF for the speed unit. Figure 2 reports 1.98 AU at solar perihelion. Figure 3 gives 3.05 AU closest to Mars. Those two distances describe different events.

- **Frozen reconstruction** Use JD 2451545.0 TDB (J2000) as the declared reference epoch for continuity with v1. Request geometric VECTORS, CENTER=@0, REF_SYSTEM=ICRF, REF_PLANE=ECLIPTIC, OUT_UNITS=AU-D, VEC_CORR=NONE, VEC_TABLE=2. In order use Sun 10, system barycentres 1–9, Ceres `1;` and Vesta `4;` with explicit small-body selectors for the latter two. Verify returned names and IDs. Earth and Mars here mean systems 3 and 4. Never add the Moon again. This groups all system satellites and may differ from the selected moons in Table 1. The authors’ exact epoch, state file and integration step remain unverified.

- **Masses** Use JPL DE440 system GM values, Earth plus Moon for ID 3, and JPL SBDB physical GM for Ceres and Vesta. Convert to SI before division by GM☉. PBH mass ratio = 10¹⁸ kg × 6.67430 × 10⁻¹¹ m³ kg⁻¹ s⁻² / GM☉. Archive request parameters, returned ephemeris versions, timestamps, units, source responses, parsed decimal values, stable labels and SHA-256 hashes. Missing GM or a target mismatch blocks the case.

- **Geometry** Interpret Π as polar angle from +z with β = 0 pointing transversely toward +x. Use r = (0,0,450) AU and v = 200 × 86400 / 149597870.7 × (−sin α,0,−cos α) AU/day. Confirm inward motion, speed and |r × v|/|v| = 450 sin α AU. Preserve the same initial barycentric frame in both arms. Never translate just one arm to its new centre of mass.

Check coauthor Benjamin Lehmann’s [time origin and units](https://github.com/benvlehmann/pbh_encounters/blob/b047b20ffb33f74e34ab6aadcf13deb37ac1f068/pbh_encounters/common.py), [cached states](https://github.com/benvlehmann/pbh_encounters/blob/b047b20ffb33f74e34ab6aadcf13deb37ac1f068/pbh_encounters/data.py) and [Cartesian equations](https://github.com/benvlehmann/pbh_encounters/blob/b047b20ffb33f74e34ab6aadcf13deb37ac1f068/pbh_encounters/simulation.py#L517-L535). The repository uses 14 Oct 2023 as its time origin and a 365-day convention. Substitution of θ = φ = 0 and β = π gives positive vx, while the paper’s β convention and Appendix A input point toward negative x. The appendix also quotes a different tilt. Do not treat these as identical.

Keep the paper interpretation primary. Run the opposite x sign at the same epoch as a diagnostic and repeat both with 2023-10-14 00:00 TDB as an explicitly assumed secondary epoch. Compare cached states after unit conversion and disclose grouping, time-scale and precision differences. Keep the production observation dates independent of this illustrative geometry.

**Acceptance evidence**

- [ ] Preserve `states.csv` with id, label, mass ratio, x/y/z in AU and vx/vy/vz in AU/day, `sources.json`, hashes and the reviewed config. Verify 12 distinct baseline bodies, no network required for replay, wrong units, duplicate targets, stale hashes and missing rows rejected. Do not tune epoch, angles or phase to make the plot agree.

## Task 4. Apply PBH gravity once

**Goal** Make the shared runner integrate a single physical encounter from the first sample.

The [pre-calibration runner](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/37c41beefe9d1f47684803d4efa6c1dfccb5893a/src/simulation_runner.py#L74-L133) inserts a massive PBH at a placeholder position and then tries to kick body_3. That target is absent in the prior three-body test. A failed kick in that case does not protect other configurations. Use REBOUND gravity alone. Keep analytic impulses outside the integration path.

**Requirements** Start the experimental arm with exactly one massive particle from explicit `position_au`, `velocity_au_day` and `mass_msun`. Remove the hardcoded position, automatic impulse, target and advance to closest approach. Allocate once after insertion, record both arms at day zero and keep PBH diagnostics separate from matched Solar System columns. Preserve the baseline tuple API. Reject nonpositive steps, invalid states and failed integrations explicitly.

For existing sampler calls preserve the #21 keys. Define an explicit documented compatibility geometry for positive requested time Δt in days from start and impact b. Let v be the supplied AU/day vector and n the normalized projection of the least-aligned Cartesian axis onto its perpendicular plane, with x/y/z tie order. Set r = b n − v Δt. This specifies a straight-line aim only. Check nonzero speed and time bounds, distinguish nominal from measured passage and reject conflicting inputs. Keep this deterministic convention out of population statistics and the explicit Tran case.

**Acceptance evidence**

- [ ] During full migration replace the interim refusal tests for the [old kick-failure assertion](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/37c41beefe9d1f47684803d4efa6c1dfccb5893a/tests/test_primordial_f004_walk.py) with a failing-on-call spy and real runs with and without a fourth body. Retain key, import and label coverage. Assert N versus N+1 bodies, matching initial planetary arrays, no time jump, unchanged inputs, a nonzero gravity response and agreement with a direct massive-particle reference. Test body permutations, out-of-window input and time-grid mismatch.

- [ ] Exercise two fixed member inputs through the shared paired runner and compare each to serial results. Show a duplicated-force negative control fails the test. Document remaining ensemble limitations under #33 and #49. Do not mark #29 complete until its ensemble and baseline criteria are independently demonstrated.

## Task 5. Check the forward model against a published example

**Goal** Distinguish a reproducible range perturbation from numerical noise before using it as a template.

**Requirements** Integrate both arms for 7305 days. Use WHFast at fixed 1-day internal steps, synchronized output, no shortened final steps at samples. Use integer step indices. Record Mars every 40 days from day 0 through 7280 inclusive (183 rows). Store day 7305 separately. The paper uses 20 days for other targets. Find solar perihelion by bracketing the minimum PBH–Sun separation and refining on a copied trajectory to 0.001 day. Measure PBH–Mars minimum independently. Use the same time origin for both arms. At 450 AU the inbound travel takes about 10.7 years, so keep the 20-year panel and explicitly extend both arms on the original grid to the first sample at or beyond +10 years for the decade test.

For each identical timestamp form u = Mars − Earth in the flyby and w in the control. Compute δr₀ = (‖u‖ − ‖w‖) × A in metres. Cross-check with A × [(u − w) · (u + w)] / (‖u‖ + ‖w‖). Store full-precision vectors and ranges. Test signed ±1 m examples, equal radii with different directions, translation invariance, mismatched timestamps and missing labels. Do not use RMS, the norm of the coordinate difference, a fitted curve or q as the observable.

**Acceptance evidence · proposed gates fixed before running**

- [ ] Save `ranges.csv` with day_tdb_from_start, years_from_perihelion, control_au, flyby_au, delta_m and extension flag, plus states, encounter minima, commands and `metrics.json`. Require identical finite grids, exactly zero initial difference, direct and stable formula agreement within 0.001 m and two identical control runs giving zero. A zero-mass perturber must stay below 0.01 m peak absolute residual.

- [ ] Repeat the pair with 0.5-day WHFast and IAS15 at ε = 10⁻¹¹ using the same sample days. Require each comparison to the primary series to have RMS disagreement ≤0.02 m and maximum ≤0.05 m, with crossing times within one sample. Record pre-event noise through −1 year and require peak ≤0.02 m. If precision fails, investigate roundoff, step size and matched initial states. Preserve failed trials and request review before changing a gate.

- [ ] Compare with [Fig. 3 left and §III.B](https://arxiv.org/pdf/2312.17217v3#page=8). The paper describes a signed oscillation reaching about 0.1 m on a year scale and about 1 m in a decade. For the reference comparison only, check solar minimum 1.98 ±0.05 AU, Mars minimum 3.05 ±0.15 AU, first post-perihelion |δr₀| ≥0.1 m by +2 years, both signs and at least three sign reversals outside ±0.02 m, and peak |δr₀| of 0.5–2 m during years 8–10 exceeding the first two years’ peak. Report actual minima, crossings, peaks and deviations side by side. These are engineering comparison bands, not published uncertainties.

- [ ] Report separate verdicts for numerical stability, encounter geometry and signal agreement. A geometry miss is a different encounter even if the amplitude passes. A stable mismatch is a useful negative result and leaves the paper comparison open. Even a pass supports only consistency with the published scale under the disclosed reconstruction. Exact replication requires the authors’ initial states and settings. No post-fit detectability conclusion follows.

- [ ] Report the four cases side by side. Require numerical gates on the primary case and convergence for any template used downstream. A geometry or signal mismatch needs independent explanation before reuse. A documented phase difference may explain a failed comparison. It cannot turn a miss into a pass or establish search sensitivity.

## Task 6. Predict the recorded travel time and fit the real observations

**Goal** Produce a traceable observed-minus-computed range for each retained development pass.

For the pilot, use only the preselected rows, two-leg prediction, corrections, independent timing checks and limited Task 2 fit. The expanded fit, 2009–10 validation and full residual acceptance gates below apply before any full search.

**Inputs** Pin and checksum [DE440s](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/), [naif0012.tls](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/lsk/), [earth_1962_260806_2126_combined.bpc](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/) and [earthstns_itrf93_260814.bsp with comments](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/stations/). Check actual segments, coverage, frames, site velocities and discontinuities. Verify historical DSS 65 coordinates before its March 2005 move or quarantine that station through March 2005. Document the usable exposure lost.

**Prediction** Use DE440 as a fitted background trajectory. Starting at corrected UTC reception, convert through the proper time scales, solve backward for Mars barycentre bounce and DSN transmission with moving stations, Earth orientation, relativistic clock transformations and solar gravitational delay. Compare elapsed station time and the observed interval in the same convention. Use compensated differences or split times. Report one-way equivalent metres as c × (observed seconds − computed seconds)/2, c = 299792458 m/s. A simultaneous Earth–Mars distance cannot replace this model.

**Corrections** The headers report pre-applied atmospheric, station and spacecraft calibrations. Do not repeat them. Solar plasma is untreated. Predeclare a 15° minimum Sun–Earth–Mars elongation, test 10° and 20° as sensitivity checks and model remaining dispersive delay using the documented X-band frequencies. Keep one common quality mask for both hypotheses and every trial. Preserve rejection reasons, station and mission breakdowns, cadence, gaps and pre/post-cut counts. Never remove a point simply because a candidate improves the fit. Compare [Kuchynka et al.](https://ipnpr.jpl.nasa.gov/progress_report/42-190/190C.pdf) and [Park et al., Fig. 7](https://ssd.jpl.nasa.gov/doc/Park.2021.AJ.DE440.pdf#page=12). Park et al.’s roughly 0.7 m one-way RMS for these missions is context for a full ephemeris fit, not a guaranteed precision here.

**Fit** Use development data through 2008 for training and 2009–10 for validation. Estimate mission offsets, constrained station biases, propagation terms and identifiable corrections to Earth and Mars initial states and relevant mass parameters. Justify priors with their sources. Use a fixed reference bias and whiten with a training-only noise model for station, pass and time correlations. Save the design matrix, rank, covariance, priors and residuals. Diagnose degeneracy, unidentifiable columns and shared spacecraft or ephemeris error. Require a documented reduced basis if full parameters cannot be identified.

**Apply the setup verdict.** An excluded background replaces the nominal DE440 trajectory in the qualified run. Keep DE440 as the comparison. For reconstructed fits, propagate the original fit response into both model predictions and injection trials before the local refit. Test for double subtraction. If qualification fails, retain only the fixed-background interpretation. Neither the time split nor a strong local recovery proves what survived the original ephemeris fit.

**Acceptance evidence**

- [ ] Save `residuals.csv` with row ID, corrected epoch, selection reason, observed and predicted time, prefit and postfit metres, uncertainty model, station, mission and fit ID. Test 1 μs positive duration error gives +149.896229 m. Demonstrate a factor-of-two, wrong timestamp or omitted motion fails. Compare at least 20 preselected passes across sites with a separately implemented two-leg calculation under identical corrections. Require ≤0.01 m difference and <0.001 m iteration change.

- [ ] Reconcile every pass. Report validation RMS, median, robust scatter, autocorrelation and station trends by mission. Proposed one-way gates on retained validation rows are RMS ≤3 m per mission and absolute median ≤1 m per mission. Test whitened residuals against predeclared 99% simultaneous correlation envelopes from the training noise model. Investigate failures before calibration. Report the independent-fit dependency and any absent weights as separate blockers.

## Task 7. Measure recovery after refitting

**Goal** Show how often a blind search finds injected signals and how often noise or another disturbance fools it.

For the pilot, use the single hidden pair and nuisance test in Task 2. The bank, false-alarm and sensitivity requirements below apply to expansion. No pilot score is a discovery threshold.

**Pre-register a small test** Freeze code, sample IDs, masks, seeds, fit, trial count, search bank and score before validation. Use actual pass times and a bank of perihelia at 90-day spacing from 2006-10-01 to 2009-10-01 on the 13 dates that fall on this grid, two transverse signs, nominal impact parameters 1 and 2 AU and speed 200 km/s. For injection tests use 10²¹, 10²² and 10²³ g. Hold back off-grid times and directions for blind tests. This narrow family measures conditional recovery only. Before using a 2011 onward holdout, reserve sufficient fresh observations for pre-event and post-event coverage. Fit a separate validation bank with the intended shorter search window and recalibrate its global threshold. A 2006–09 template grid cannot be reused unchanged for a later event.

**Generate signals** Start the physical pair sufficiently before the earliest observation. Aim from the declared inbound distance for each epoch, refine to the requested perihelion and retain the achieved geometry. Derive perturbations at both radio legs, including Earth station and Mars motion, with the same frame, Earth centre versus Earth–Moon barycentre mapping and time conversion in both arms. Verify interpolation with direct integrations at withheld times to ≤0.01 m. Compare the simplified model against a higher-fidelity independent calculation including lunar and asteroid effects and relativistic corrections. Require whitened waveform mismatch ≤5% for the test bank or restrict it and revalidate.

**Blind injection** A separate verifier hides trial labels. Add 2δr/c to the observed durations before selection and nuisance fitting in private development copies. Refit both the no-flyby model and the flyby model from the same inputs with the same priors and covariance. Save signal norm before and after fitting and the absorbed fraction. Check linear projection against full nonlinear refits on a stratified subset, including weak and loud signals. Require recovered weighted amplitudes to agree within 5% of the injected amplitude or run the full fit for every trial. Include a deliberate signal inside the fitted nuisance subspace and verify it disappears within numerical precision. Derive all projected templates using the same fit as the observations.

**Score** Use the maximum improvement in penalized χ² over the whole bank with nonnegative amplitude. Calibrate the maximum including all tried cuts, windows and templates. Reserve the primary cut in advance. Any alternate cut used for selection counts as another trial. Freeze the 99th percentile from ≥2,000 separate null searches. Include correlated noise draws and contiguous residual block resampling that preserves station and cross-mission covariance. Repeat the full pipeline on ≥1,000 disjoint validation null trials. Report Monte Carlo uncertainty and effective independent sample size. Resampling the same sky does not create independent observing years.

**Selection** A simulated trigger must exceed the frozen global threshold and localize perihelion within 90 days. Check predicted sign and cross-mission consistency, station removal and held-out predictive improvement. Treat time-reversed degeneracies as an equivalence class. Test station jumps, conjunction plasma, asteroid mass errors, missing tracking arcs and a wrong clock correction as impostors. Save veto reasons and efficiency lost. A trigger would require independent data and alternative explanations to be checked before any PBH attribution.

**Acceptance evidence**

- [ ] Save `trials.csv`, `thresholds.json`, `fit_response.csv`, masks and a blind-key receipt. For each of 12 mass × sign × impact bins, run ≥100 blinded trials with randomized noise and offsets. Balance the 13 epochs within one trial per bin and report per-epoch counts. Do not claim independent per-epoch sensitivity. Report counts, recovery with 95% intervals, false alarms, localization error, amplitude bias and recovery versus impact, epoch, station coverage and noise. Fail if labels leak or tuning uses validation data.

- [ ] Require the one-sided 95% upper bound on the validation false-alarm probability per complete search to be ≤2% at the nominal 1% threshold. Use exact binomial limits for independent trials and dependence-aware intervals otherwise. Test ≥100 controls with postfit expected signal-to-noise ≥10, scaling only separately labelled engineering controls if necessary. Require ≥90% recovery and median absolute fractional amplitude error ≤20% on those controls. Require at least one unscaled physical bin with a 95% lower recovery bound ≥50% for a useful search in that bin. Never count scaled controls as astrophysical sensitivity.

- [ ] If no physical bin passes, quantify the limiting noise, absorbed signal and exposure needed. Keep the production search blocked. A genuine null result about pipeline sensitivity is useful evidence. It cannot exclude a PBH abundance or justify changing the threshold after inspection.

## Task 8. Replay the approved scope independently

**Goal** Give another reviewer one offline path from the saved observations to a defensible readiness verdict.

**Demonstrate the improvement.** Compare with the [pinned public package](https://github.com/benvlehmann/pbh_encounters/tree/b047b20ffb33f74e34ab6aadcf13deb37ac1f068). Record a source path or reproducible receipt for each capability on both sides. Cover simulation conventions, real DSN ingestion, two-way prediction, blinded postfit recovery, calibrated false alarms and offline replay. Show the saved pass IDs and independently recovered hidden amplitude for our implementation. Mark undocumented or untested capabilities unknown. Report only demonstrated improvements. Claims about speed, accuracy or sensitivity require a matched head-to-head run.

**Archive boundary.** Only an authorized inventory operator may use the frozen eleven files and the verified offline wheels below. Setup downloads nothing. The real-report test and report command hash the complete files and parse every row for schema, duplicates and counts before retaining 2007. A development CSV alone cannot satisfy those checks. Without fresh inventory clearance, leave PE unset, run synthetic tests only and report the real-report skip as a hold. No sealed fitting or scoring. Never give the scorer the source tree containing data.

Use Task 1 external storage and cache checks. Stage verified wheels under wheels and the eleven frozen files under inputs. The independent verifier skips acquisition and must have inventory clearance for the report. Fresh outputs stay outside Git.

```bash
set -eu
: "${PE:?set an approved external root}"
export PE
python3.11 -c 'import os, sys; sys.exit(0 if os.environ.get("PE") else 1)'
python3.11 -m venv "$PE/venv"
. "$PE/venv/bin/activate"
python -m pip install --no-index --find-links "$PE/wheels" --require-hashes -r requirements.lock
python -m pip check
# Initial inventory operator only. Omit during independent verification.
python -m src.search_readiness acquire --config config/mars-pilot.json --inputs "$PE/inputs"
python -m pytest -p no:cacheprovider -vv -ra tests
python -m src.pilot_report --config config/mars-pilot.json --inputs "$PE/inputs" --out "$PE/report-new"
```

**Pilot replay for every route** The independent custodian prepares the selected copies and matching public model inputs. The scorer sees only the blind directory. Use distinct offline role roots. Deny the scorer network, original data, earlier scores and private material. Witness the score before key access. The verifier independently repeats scoring and checks the measurements before issuing a verdict. Keep private files on the external volume.

```bash
# Custodian only for a new challenge. Never regenerate a witnessed pair.
python -m src.search_readiness prepare-pilot --config config/mars-pilot.json --inputs "$PE/inputs" --blind "$PE/blind" --private "$PE/private" --offline
# Isolated scorer only
python -m src.search_readiness pilot --config config/mars-pilot.json --blind "$PE/blind" --out "$PE/early" --offline
```

**Stop before audit.** Follow [Blind roles](docs/REPLICATION.md#blind-roles). The custodian records the witnessed score digest in private/witness.sha256. The verifier places committed outputs in early and independent blind_scores.json, pilot_ids.csv, pilot_residuals.csv and verifier.json in the sibling replay directory. Verify QR and the nuisance control independently. Keep these files out of the scorer environment.

```bash
# Verifier after score commitment and independent replay
python -m src.search_readiness audit --run "$PE/early" --private "$PE/private" --scope conditional --offline
```

**Full replay after qualification and sizing**

```bash
# Future full route only. This module and configuration are unavailable in the pilot.
python -m src.flyby_benchmark acquire --config config/tran-v3.json --out "$PE/inputs"
python -m src.flyby_benchmark baseline --config config/tran-v3.json --inputs "$PE/inputs" --out "$PE/control" --offline
python -m src.flyby_benchmark pair --config config/tran-v3.json --inputs "$PE/inputs" --out "$PE/pair" --offline
python -m src.flyby_benchmark verify --config config/tran-v3.json --inputs "$PE/inputs" --control "$PE/control" --pair "$PE/pair" --out "$PE/checks" --offline
python -m src.search_readiness rehearse --config config/mars-pilot.json --inputs "$PE/inputs" --physics "$PE/checks" --out "$PE/pilot" --offline
python -m src.search_readiness audit --run "$PE/pilot" --scope full --offline
```

**Acceptance evidence**

- [ ] For the full route the `verify` command runs the nulls, refinements, reference comparison and figure generation from saved data. Fail with a nonzero status for corrupt inputs, incomplete execution or failed numerical gates. Record paper-comparison misses separately. Save the individual verdicts even on failure. Plot signed metres against years from perihelion, show raw samples, distinguish extension and include a numerical error panel. Never interpolate away a failed check.

- [ ] A different reviewer checks out the exact candidate, verifies input hashes, skips acquisition, repeats the applicable offline commands with fresh outputs and recomputes the pilot score independently. On the full route also recompute the signed series from vectors. Require matching timestamps and verdicts, maximum replay difference ≤0.001 m on the locked platform, and record toolchain differences and checksums. Retain the reviewer’s own command log and disposition.

- [ ] For full review rebuild the light-time sample, refit response, null maximum and blind efficiency independently. Require identical selected IDs, thresholds within recorded Monte Carlo uncertainty, identical decisions on fixed trials and no holdout access. Run an intentional corrupted-input and a missing-covariance case. `audit` must exit nonzero on any required failure or unresolved gate and name the missing evidence.

- [ ] The conditional audit returns success only for the complete independently replayed pilot with its explicit limitations and `production_eligible=false`. A full audit must fail on missing qualification, absent scientific clearance or any unresolved full gate. Test both outcomes.

## Final Deliverables Checklist

- [ ] After execution approval, add the following exact section near the top of `README.md`. Use a dedicated `aiv commit README.md` with the approved intent and verification evidence, after the guide-first commit. Verify the heading and paragraph against this text in the final diff and rendered README. Keep measured findings separate from the project goal.

```markdown
## Why this project exists

Can we recover the signal of a primordial black hole flyby in real Solar System tracking data after fitting planetary orbits? We aim to find out by injecting known signals into measured data, repeating the fit and counting recoveries and false alarms. Our goal is a validated detection method or a defensible account of which signals the data cannot resolve and why.
```

- [ ] Hand over `readiness.json`, the actual real-pass ledger, blind score receipt, light-time and fit diagnostics, error and residual plots, background disposition, measured cost, input hashes and independent replay. Keep `engineering_complete` separate from `production_eligible`. For conditional work, label each deferred full gate `not_run` with reason and retest. For a full run add numerical and observation tables, recovery plots, fit response, false alarms, independent science signoff and physical sensitivity. No production recommendation unless every required gate passes.

- [ ] Supply the production guide with the exact eligible data split, coverage, validated template domain, calibrated thresholds, selection function, retained fit model, rejection and follow-up rules, measured runtime, memory, storage and replay cost. If blocked, give the owner, missing input or failed command and smallest retest. Keep the reserved scan and subsequent candidate investigation for that guide.

- [ ] Prepare one coherent review package with intent, approved guide, model and migration notes, lock, test suite, README, replication instructions, scrubbed evidence and limitations. Split when the runner repair can ship independently and observation work needs separate scientific review, when the approved pilot ends at a resource boundary, or when risk tiers differ. In that case keep the runner and its regressions together, then base the dependent search package on that exact SHA. Preserve the approved guide, repeat Start PR and AIV checks for each branch, and rerun the integrated replay on the final combined SHA. No unrelated infrastructure changes. Compare clean base and final SHA test lists and counts. Include targeted red/green evidence, full suite, lint, secret scan and changed-function complexity below 10 or the stricter project limit. Record any unavailable CI honestly. Recheck all evidence after changes. Link the actual execution revision, never a future commit.

- [ ] Supply `aiv status`, per-file receipts, `aiv close` with the approved requirement, `aiv check` on the actual packet and `aiv audit --commits N` with N covering the entire branch including evidence. Compare inherited findings separately. Block new violations, missing evidence, hook bypasses and unresolved independent objections. Use SVP only when required. After permission, submit each authorized non-draft PR with the actual evidence and rendered results and leave merge to Miguel.

## Record the handoff

Record actual dispatch and review-ready times, shared usage readings at both, measured review effort and interventions, and any later merge separately. Waiting time is separate from hands-on review. Shared usage changes describe the window only. Stop on a data-rights issue, an invalid fit or a holdout leak and preserve the evidence. Explain to Miguel how much of the injected signal survived fitting, which false alarms survived and exactly what remains untested.
