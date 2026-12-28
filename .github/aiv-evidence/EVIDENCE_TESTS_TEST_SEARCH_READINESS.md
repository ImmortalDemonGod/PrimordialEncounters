# AIV Evidence File (v1.0)

**File:** `tests/test_search_readiness.py`
**Commit:** `50dbde426d795cab9841665949dcbbd80a996b4f`
**Baseline:** `f3bd6648370dadf1386e367d9594d78feb89a456`
**Previous:** `9fe3af6`
**Generated:** 2026-12-28T01:27:43Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "tests/test_search_readiness.py"
  classification_rationale: "Shared search pipeline and orbit calibration. Component-wide evidence and regression checks required."
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T01:27:43Z"
```

## Claim(s)

1. test_no_precision_channel checks fixed DSN precision for each anonymized copy
2. Existing test file modified, retained in tree.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29)
- **Requirements Verified:** Approved v3.1 Task 2: reject any side channel that reveals the hidden assignment

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`50dbde4`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/50dbde426d795cab9841665949dcbbd80a996b4f))

- [`tests/test_search_readiness.py#L10`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/50dbde426d795cab9841665949dcbbd80a996b4f/tests/test_search_readiness.py#L10)
- [`tests/test_search_readiness.py#L31-L36`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/50dbde426d795cab9841665949dcbbd80a996b4f/tests/test_search_readiness.py#L31-L36)
- [`tests/test_search_readiness.py#L40-L42`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/50dbde426d795cab9841665949dcbbd80a996b4f/tests/test_search_readiness.py#L40-L42)
- [`tests/test_search_readiness.py#L77-L90`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/50dbde426d795cab9841665949dcbbd80a996b4f/tests/test_search_readiness.py#L77-L90)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`test_anonymous_pair`** (L10): FAIL -- WARNING: No tests import or call `test_anonymous_pair`
- **`test_no_precision_channel`** (L31-L36): FAIL -- WARNING: No tests import or call `test_no_precision_channel`

**Coverage summary:** 0/2 symbols verified by tests.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Found 6 errors in 4 files (checked 1 source file)

### Class C (Negative Evidence)

**Search methodology:** Ran `git diff --cached` and scanned for regression indicators.

- Test file deletions: **none**
- Test file modifications: `tests/test_search_readiness.py`
- Deleted assertions (`assert` removals in diff): **1**. Amplitude assertion reformatted and tolerance adjusted for quantization.
- Added skip markers (`@pytest.mark.skip`, `@unittest.skip`): **none found**

Historical correction [50dbde4](https://github.com/ImmortalDemonGod/PrimordialEncounters/commit/50dbde426d795cab9841665949dcbbd80a996b4f) · The earlier blind precision correction replaced the unit-amplitude comparison with a tolerance for quantization.

### Class F (Provenance Evidence)

**Test file chain-of-custody:**

No covering test files found.

**Recent test directory history** (`git log --oneline -5 -- tests/`):

```
2e9148e test: verify the saved observation report and holdout boundary
9fe3af6 test: exercise synthetic blind challenges and reject tampering
d0b93f9 style: group clock test dependencies
2f39bc7 style: group pilot test imports
6bf1bb3 test: cover tag correction and nuisance absorption
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | test_no_precision_channel checks fixed DSN precision for eac... | symbol | 0 tests call `test_no_precision_channel` | FAIL UNVERIFIED |
| 2 | Existing test file modified, retained in tree. | structural | Class C: test edit inspected | PASS VERIFIED |

**Verdict summary:** 1 verified, 1 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (0/2 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

test: catch a single excess-precision duration in either blind copy
