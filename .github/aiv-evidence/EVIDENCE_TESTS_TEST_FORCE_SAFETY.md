# AIV Evidence File (v1.0)

**File:** `tests/test_force_safety.py`
**Commit:** `db5ae31cab576c9c4752bd9852ccf1a557b8c786`
**Baseline:** `478e921b6bc9d91d229fa55f8be388f353869533`
**Generated:** 2026-12-28T23:23:31Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "tests/test_force_safety.py"
  classification_rationale: "Wrong force or replay semantics can invalidate a conditional measurement"
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T23:23:31Z"
```

## Claim(s)

1. Synthetic tests require attractive signed impulses and prohibit worker launch before legacy refusal
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900](https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900)
- **Requirements Verified:** Build Guide v3.1 Tasks 2 and 8, verified calibration and conditional replay corrections

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`db5ae31`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/db5ae31cab576c9c4752bd9852ccf1a557b8c786))

- [`tests/test_force_safety.py#L1-L86`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/db5ae31cab576c9c4752bd9852ccf1a557b8c786/tests/test_force_safety.py#L1-L86)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`test_impulse_points_toward_flyby`** (L1-L86): FAIL -- WARNING: No tests import or call `test_impulse_points_toward_flyby`
- **`test_degenerate_kick`** (unknown): FAIL -- WARNING: No tests import or call `test_degenerate_kick`
- **`test_disabled_kick_cannot_mutate_integrator`** (unknown): FAIL -- WARNING: No tests import or call `test_disabled_kick_cannot_mutate_integrator`
- **`test_block_before_workers_or_outputs`** (unknown): FAIL -- WARNING: No tests import or call `test_block_before_workers_or_outputs`
- **`test_example_circular_states`** (unknown): FAIL -- WARNING: No tests import or call `test_example_circular_states`

**Coverage summary:** 0/5 symbols verified by tests.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Found 17 errors in 5 files (checked 1 source file)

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
ec0c6bf test: verify both fixed-mask injection orders and duration-cut failure
cce1b89 test: enumerate all mandatory replay attestations
6edf7ae test: challenge mismatched replay ledger and amplitude
fb1fd90 test: separate ledger checks from report execution
99df4be test: reject missing replay and inventory drift
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | Synthetic tests require attractive signed impulses and prohi... | unresolved | No automatic binding available | REVIEW MANUAL REVIEW |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 1 verified, 0 unverified, 1 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (0/5 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

test: specify calibrated impulses and reject combined forcing
