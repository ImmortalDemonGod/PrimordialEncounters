# AIV Evidence File (v1.0)

**File:** `src/pilot_bundle.py`
**Commit:** `524bce3f9d01f656e253138115f9ec27c728b34b`
**Baseline:** `50dbde426d795cab9841665949dcbbd80a996b4f`
**Previous:** `b3fd4fb`
**Generated:** 2026-12-28T01:27:56Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "src/pilot_bundle.py"
  classification_rationale: "Shared search pipeline and orbit calibration. Component-wide evidence and regression checks required."
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T01:27:56Z"
```

## Claim(s)

1. check_precision rejects both numeric and excess-precision values regardless of copy order
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29)
- **Requirements Verified:** Approved v3.1 Task 2: reject any side channel that reveals the hidden assignment

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`524bce3`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/524bce3f9d01f656e253138115f9ec27c728b34b))

- [`src/pilot_bundle.py#L5`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/524bce3f9d01f656e253138115f9ec27c728b34b/src/pilot_bundle.py#L5)
- [`src/pilot_bundle.py#L90-L110`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/524bce3f9d01f656e253138115f9ec27c728b34b/src/pilot_bundle.py#L90-L110)
- [`src/pilot_bundle.py#L131`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/524bce3f9d01f656e253138115f9ec27c728b34b/src/pilot_bundle.py#L131)
- [`src/pilot_bundle.py#L142`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/524bce3f9d01f656e253138115f9ec27c728b34b/src/pilot_bundle.py#L142)
- [`src/pilot_bundle.py#L156`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/524bce3f9d01f656e253138115f9ec27c728b34b/src/pilot_bundle.py#L156)
- [`src/pilot_bundle.py#L166-L171`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/524bce3f9d01f656e253138115f9ec27c728b34b/src/pilot_bundle.py#L166-L171)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`check_precision`** (L5): PASS -- 1 test(s) call `check_precision` directly
  - `tests/test_search_readiness.py::test_no_precision_channel`
- **`encode`** (L90-L110): PASS -- 1 test(s) call `encode` directly
  - `tests/test_search_readiness.py::test_no_precision_channel`
- **`prepare`** (L131): FAIL -- WARNING: No tests import or call `prepare`
- **`evaluate`** (L142): PASS -- 1 test(s) call `evaluate` directly
  - `tests/test_search_readiness.py::test_anonymous_pair`

**Coverage summary:** 3/4 symbols verified by tests.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Found 5 errors in 3 files (checked 1 source file)

### Class C (Negative Evidence)

**Search methodology:** Ran `git diff --cached` and scanned for regression indicators.

- Test file deletions: **none**
- Test file modifications: **none**
- Deleted assertions (`assert` removals in diff): **none found**
- Added skip markers (`@pytest.mark.skip`, `@unittest.skip`): **none found**

**Downstream impact analysis (AST):**

- `prepare` is called by:
  - `src/search_readiness.py::main`
- `evaluate` is called by:
  - `src/search_readiness.py::main`

### Class F (Provenance Evidence)

**Test file chain-of-custody:**

No covering test files found.

**Recent test directory history** (`git log --oneline -5 -- tests/`):

```
50dbde4 test: catch a single excess-precision duration in either blind copy
2e9148e test: verify the saved observation report and holdout boundary
9fe3af6 test: exercise synthetic blind challenges and reject tampering
d0b93f9 style: group clock test dependencies
2f39bc7 style: group pilot test imports
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | check_precision rejects both numeric and excess-precision va... | symbol | 1 test(s) call `check_precision` | PASS VERIFIED |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 2 verified, 0 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (3/4 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

fix: preserve the DSN nanosecond grid in both blinded arms
