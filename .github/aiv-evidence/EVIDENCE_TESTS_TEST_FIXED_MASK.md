# AIV Evidence File (v1.0)

**File:** `tests/test_fixed_mask.py`
**Commit:** `ec0c6bfcdbfabce97416e1c2c989a98f6b83cb52`
**Baseline:** `cce1b8902a7afe10c10a77e6d6766d70aeb3c386`
**Generated:** 2026-12-28T22:00:12Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "tests/test_fixed_mask.py"
  classification_rationale: "Incorrect pilot provenance or scoring could invalidate the full conditional handoff"
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T22:00:12Z"
```

## Claim(s)

1. Fixed geometry and quotas preserve both encodings and score fields while a duration cut changes membership
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f7cb5e720becfd767bac19319a749d9b24cc427/BUILD_GUIDE.md](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f7cb5e720becfd767bac19319a749d9b24cc427/BUILD_GUIDE.md)
- **Requirements Verified:** Approved v3.1 Tasks 1, 2 and 8, conditional pilot inventory and independent replay

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`ec0c6bf`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/ec0c6bfcdbfabce97416e1c2c989a98f6b83cb52))

- [`tests/test_fixed_mask.py#L1-L67`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/ec0c6bfcdbfabce97416e1c2c989a98f6b83cb52/tests/test_fixed_mask.py#L1-L67)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`artificial_rows`** (L1-L67): PASS -- 1 test(s) call `artificial_rows` directly
  - `tests/test_fixed_mask.py::test_fixed_mask_equivalence`
- **`inject`** (unknown): PASS -- 1 test(s) call `inject` directly
  - `tests/test_fixed_mask.py::test_fixed_mask_equivalence`
- **`outcome`** (unknown): PASS -- 1 test(s) call `outcome` directly
  - `tests/test_fixed_mask.py::test_fixed_mask_equivalence`
- **`test_fixed_mask_equivalence`** (unknown): FAIL -- WARNING: No tests import or call `test_fixed_mask_equivalence`
- **`cut`** (unknown): PASS -- 1 test(s) call `cut` directly
  - `tests/test_fixed_mask.py::test_fixed_mask_equivalence`

**Coverage summary:** 4/5 symbols verified by tests.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Found 5 errors in 3 files (checked 1 source file)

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
cce1b89 test: enumerate all mandatory replay attestations
6edf7ae test: challenge mismatched replay ledger and amplitude
fb1fd90 test: separate ledger checks from report execution
99df4be test: reject missing replay and inventory drift
50dbde4 test: catch a single excess-precision duration in either blind copy
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | Fixed geometry and quotas preserve both encodings and score ... | symbol | 1 test(s) call `cut` | PASS VERIFIED |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 2 verified, 0 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (4/5 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

test: verify both fixed-mask injection orders and duration-cut failure
