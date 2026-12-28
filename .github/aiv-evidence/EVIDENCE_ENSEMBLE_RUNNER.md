# AIV Evidence File (v1.0)

**File:** `src/ensemble_runner.py`
**Commit:** `71fb918858de1d6e4f9b5f5220441717fea535e5`
**Baseline:** `dda18501720e82907239f0c3878e3e9a9afe72bf`
**Generated:** 2026-12-28T23:25:13Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "src/ensemble_runner.py"
  classification_rationale: "Wrong force or replay semantics can invalidate a conditional measurement"
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T23:25:13Z"
```

## Claim(s)

1. Both ensemble entry points refuse before sampling or writing and the example runs only a baseline
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900](https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900)
- **Requirements Verified:** Build Guide v3.1 Tasks 2 and 8, verified calibration and conditional replay corrections

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`71fb918`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/71fb918858de1d6e4f9b5f5220441717fea535e5))

- [`src/ensemble_runner.py#L1-L4`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/71fb918858de1d6e4f9b5f5220441717fea535e5/src/ensemble_runner.py#L1-L4)
- [`src/ensemble_runner.py#L29-L37`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/71fb918858de1d6e4f9b5f5220441717fea535e5/src/ensemble_runner.py#L29-L37)
- [`src/ensemble_runner.py#L157`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/71fb918858de1d6e4f9b5f5220441717fea535e5/src/ensemble_runner.py#L157)
- [`src/ensemble_runner.py#L169`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/71fb918858de1d6e4f9b5f5220441717fea535e5/src/ensemble_runner.py#L169)
- [`src/ensemble_runner.py#L429-L431`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/71fb918858de1d6e4f9b5f5220441717fea535e5/src/ensemble_runner.py#L429-L431)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`_suspend_combined_force`** (L1-L4): FAIL -- WARNING: No tests import or call `_suspend_combined_force`
- **`refused`** (L29-L37): FAIL -- WARNING: No tests import or call `refused`
- **`run_ensemble`** (L157): PASS -- 1 test(s) call `run_ensemble` directly
  - `tests/test_force_safety.py::test_block_before_workers_or_outputs`

**Coverage summary:** 1/3 symbols verified by tests.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Found 13 errors in 4 files (checked 1 source file)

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
| 1 | Both ensemble entry points refuse before sampling or writing... | unresolved | No automatic binding available | REVIEW MANUAL REVIEW |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 1 verified, 0 unverified, 1 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (1/3 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

fix: refuse combined-force ensembles before writing outputs
