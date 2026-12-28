# AIV Evidence File (v1.0)

**File:** `src/simulation_runner.py`
**Commit:** `dda18501720e82907239f0c3878e3e9a9afe72bf`
**Baseline:** `a7892a38170866f3708bde106c8e279a606495cd`
**Previous:** `1a469d8`
**Generated:** 2026-12-28T23:25:07Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "src/simulation_runner.py"
  classification_rationale: "Wrong force or replay semantics can invalidate a conditional measurement"
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T23:25:07Z"
```

## Claim(s)

1. Any non-null PBH request raises before workers or the catch block while baseline output uses AU per day
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900](https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900)
- **Requirements Verified:** Build Guide v3.1 Tasks 2 and 8, verified calibration and conditional replay corrections

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`dda1850`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/dda18501720e82907239f0c3878e3e9a9afe72bf))

- [`src/simulation_runner.py#L1-L2`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/dda18501720e82907239f0c3878e3e9a9afe72bf/src/simulation_runner.py#L1-L2)
- [`src/simulation_runner.py#L4`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/dda18501720e82907239f0c3878e3e9a9afe72bf/src/simulation_runner.py#L4)
- [`src/simulation_runner.py#L6`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/dda18501720e82907239f0c3878e3e9a9afe72bf/src/simulation_runner.py#L6)
- [`src/simulation_runner.py#L9-L10`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/dda18501720e82907239f0c3878e3e9a9afe72bf/src/simulation_runner.py#L9-L10)
- [`src/simulation_runner.py#L12-L13`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/dda18501720e82907239f0c3878e3e9a9afe72bf/src/simulation_runner.py#L12-L13)
- [`src/simulation_runner.py#L15-L27`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/dda18501720e82907239f0c3878e3e9a9afe72bf/src/simulation_runner.py#L15-L27)
- [`src/simulation_runner.py#L33-L35`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/dda18501720e82907239f0c3878e3e9a9afe72bf/src/simulation_runner.py#L33-L35)
- [`src/simulation_runner.py#L38-L40`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/dda18501720e82907239f0c3878e3e9a9afe72bf/src/simulation_runner.py#L38-L40)
- [`src/simulation_runner.py#L47`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/dda18501720e82907239f0c3878e3e9a9afe72bf/src/simulation_runner.py#L47)
- [`src/simulation_runner.py#L51`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/dda18501720e82907239f0c3878e3e9a9afe72bf/src/simulation_runner.py#L51)
- [`src/simulation_runner.py#L55`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/dda18501720e82907239f0c3878e3e9a9afe72bf/src/simulation_runner.py#L55)
- [`src/simulation_runner.py#L61-L63`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/dda18501720e82907239f0c3878e3e9a9afe72bf/src/simulation_runner.py#L61-L63)
- [`src/simulation_runner.py#L65-L66`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/dda18501720e82907239f0c3878e3e9a9afe72bf/src/simulation_runner.py#L65-L66)
- [`src/simulation_runner.py#L70-L88`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/dda18501720e82907239f0c3878e3e9a9afe72bf/src/simulation_runner.py#L70-L88)
- [`src/simulation_runner.py#L90-L170`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/dda18501720e82907239f0c3878e3e9a9afe72bf/src/simulation_runner.py#L90-L170)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`run_single_simulation`** (L1-L2): PASS -- 2 test(s) call `run_single_simulation` directly
  - `tests/test_physical_clock.py::test_circular_orbit`
  - `tests/test_primordial_f004_walk.py::test_run_single_simulation_pbh_key_aliasing`
- **`_baseline_series`** (L4): FAIL -- WARNING: No tests import or call `_baseline_series`
- **`run_parallel_simulations`** (L6): PASS -- 2 test(s) call `run_parallel_simulations` directly
  - `tests/test_force_safety.py::test_block_before_workers_or_outputs`
  - `tests/test_force_safety.py::test_example_circular_states`
- **`circular_example`** (L9-L10): PASS -- 1 test(s) call `circular_example` directly
  - `tests/test_force_safety.py::test_example_circular_states`
- **`baseline_example`** (L12-L13): FAIL -- WARNING: No tests import or call `baseline_example`

**Coverage summary:** 3/5 symbols verified by tests.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Found 2 errors in 2 files (checked 1 source file)

### Class C (Negative Evidence)

**Search methodology:** Ran `git diff --cached` and scanned for regression indicators.

- Test file deletions: **none**
- Test file modifications: **none**
- Deleted assertions (`assert` removals in diff): **none found**
- Added skip markers (`@pytest.mark.skip`, `@unittest.skip`): **none found**

### Class F (Provenance Evidence)

**Test file chain-of-custody:**

No covering test files found.

**Recent test directory history** (`git log --oneline -5 -- tests/`):

```
a7892a3 test: require sampler keys and refusal before insertion on both body counts
db5ae31 test: specify calibrated impulses and reject combined forcing
ec0c6bf test: verify both fixed-mask injection orders and duration-cut failure
cce1b89 test: enumerate all mandatory replay attestations
6edf7ae test: challenge mismatched replay ledger and amplitude
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | Any non-null PBH request raises before workers or the catch ... | unresolved | No automatic binding available | REVIEW MANUAL REVIEW |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 1 verified, 0 unverified, 1 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (3/5 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

fix: stop unsafe paired runs and provide a calibrated baseline example
