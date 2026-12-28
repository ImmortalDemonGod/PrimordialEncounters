# AIV Evidence File (v1.0)

**File:** `tests/test_pilot_evidence.py`
**Commit:** `cce1b8902a7afe10c10a77e6d6766d70aeb3c386`
**Baseline:** `8380aae67ea8485299123c5e9cacaac2e7eff4b7`
**Previous:** `6edf7ae`
**Generated:** 2026-12-28T21:59:38Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "tests/test_pilot_evidence.py"
  classification_rationale: "Incorrect pilot provenance or scoring could invalidate the full conditional handoff"
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T21:59:38Z"
```

## Claim(s)

1. test_replay_drift explicitly enumerates the required independent verification flags
2. Existing test file modified, retained in tree.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f7cb5e720becfd767bac19319a749d9b24cc427/BUILD_GUIDE.md](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f7cb5e720becfd767bac19319a749d9b24cc427/BUILD_GUIDE.md)
- **Requirements Verified:** Approved v3.1 Tasks 1, 2 and 8, conditional pilot inventory and independent replay

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`cce1b89`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/cce1b8902a7afe10c10a77e6d6766d70aeb3c386))

- [`tests/test_pilot_evidence.py#L46-L55`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/cce1b8902a7afe10c10a77e6d6766d70aeb3c386/tests/test_pilot_evidence.py#L46-L55)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`test_replay_drift`** (L46-L55): FAIL -- WARNING: No tests import or call `test_replay_drift`

**Coverage summary:** 0/1 symbols verified by tests.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Found 5 errors in 3 files (checked 1 source file)

### Class C (Negative Evidence)

**Search methodology:** Ran `git diff --cached` and scanned for regression indicators.

- Test file deletions: **none**
- Test file modifications: `tests/test_pilot_evidence.py`
- Deleted assertions (`assert` removals in diff): **none found**
- Added skip markers (`@pytest.mark.skip`, `@unittest.skip`): **none found**

### Class F (Provenance Evidence)

**Test file chain-of-custody:**

No covering test files found.

**Recent test directory history** (`git log --oneline -5 -- tests/`):

```
6edf7ae test: challenge mismatched replay ledger and amplitude
fb1fd90 test: separate ledger checks from report execution
99df4be test: reject missing replay and inventory drift
50dbde4 test: catch a single excess-precision duration in either blind copy
2e9148e test: verify the saved observation report and holdout boundary
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | test_replay_drift explicitly enumerates the required indepen... | symbol | 0 tests call `test_replay_drift` | FAIL UNVERIFIED |
| 2 | Existing test file modified, retained in tree. | structural | Class C: test edit inspected | PASS VERIFIED |

**Verdict summary:** 1 verified, 1 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (0/1 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

test: enumerate all mandatory replay attestations
