# AIV Evidence File (v1.0)

**File:** `tests/test_pilot_replay.py`
**Commit:** `fb1fd901315c48ddec9e7865336b946e7a371e7e`
**Baseline:** `0fce1ae4b733b64c819074e4aeb3c9bd896cecb5`
**Previous:** `2e9148e`
**Generated:** 2026-12-28T21:58:23Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "tests/test_pilot_replay.py"
  classification_rationale: "Incorrect pilot provenance or scoring could invalidate the full conditional handoff"
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T21:58:23Z"
```

## Claim(s)

1. check_rows verifies ten sites, 2007 dates, solver error and RMS
2. Existing test file modified, retained in tree.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f7cb5e720becfd767bac19319a749d9b24cc427/BUILD_GUIDE.md](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f7cb5e720becfd767bac19319a749d9b24cc427/BUILD_GUIDE.md)
- **Requirements Verified:** Approved v3.1 Tasks 1, 2 and 8, conditional pilot inventory and independent replay

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`fb1fd90`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/fb1fd901315c48ddec9e7865336b946e7a371e7e))

- [`tests/test_pilot_replay.py#L28-L32`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/fb1fd901315c48ddec9e7865336b946e7a371e7e/tests/test_pilot_replay.py#L28-L32)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`test_real_report`** (L28-L32): FAIL -- WARNING: No tests import or call `test_real_report`
- **`check_rows`** (unknown): PASS -- 1 test(s) call `check_rows` directly
  - `tests/test_pilot_replay.py::test_real_report`

**Coverage summary:** 1/2 symbols verified by tests.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Found 5 errors in 3 files (checked 1 source file)

### Class C (Negative Evidence)

**Search methodology:** Ran `git diff --cached` and scanned for regression indicators.

- Test file deletions: **none**
- Test file modifications: `tests/test_pilot_replay.py`
- Deleted assertions (`assert` removals in diff): **none found**
- Added skip markers (`@pytest.mark.skip`, `@unittest.skip`): **none found**

### Class F (Provenance Evidence)

**Test file chain-of-custody:**

No covering test files found.

**Recent test directory history** (`git log --oneline -5 -- tests/`):

```
99df4be test: reject missing replay and inventory drift
50dbde4 test: catch a single excess-precision duration in either blind copy
2e9148e test: verify the saved observation report and holdout boundary
9fe3af6 test: exercise synthetic blind challenges and reject tampering
d0b93f9 style: group clock test dependencies
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | check_rows verifies ten sites, 2007 dates, solver error and RMS | symbol | 1 test(s) call `check_rows` | PASS VERIFIED |
| 2 | Existing test file modified, retained in tree. | structural | Class C: test edit inspected | PASS VERIFIED |

**Verdict summary:** 2 verified, 0 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (1/2 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

test: separate ledger checks from report execution
