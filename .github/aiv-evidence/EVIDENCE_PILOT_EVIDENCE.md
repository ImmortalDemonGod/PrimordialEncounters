# AIV Evidence File (v1.0)

**File:** `src/pilot_evidence.py`
**Commit:** `d3c61f7814165de8e4bcd1a8fcb5cc8342590298`
**Baseline:** `6edf7ae151057b263093c1efa2ad24552080df60`
**Previous:** `2cc530a`
**Generated:** 2026-12-28T21:59:24Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "src/pilot_evidence.py"
  classification_rationale: "Incorrect pilot provenance or scoring could invalidate the full conditional handoff"
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T21:59:24Z"
```

## Claim(s)

1. acquire preserves development and sealed counts under literal serialization
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f7cb5e720becfd767bac19319a749d9b24cc427/BUILD_GUIDE.md](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f7cb5e720becfd767bac19319a749d9b24cc427/BUILD_GUIDE.md)
- **Requirements Verified:** Approved v3.1 Tasks 1, 2 and 8, conditional pilot inventory and independent replay

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`d3c61f7`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/d3c61f7814165de8e4bcd1a8fcb5cc8342590298))

- [`src/pilot_evidence.py#L43`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/d3c61f7814165de8e4bcd1a8fcb5cc8342590298/src/pilot_evidence.py#L43)
- [`src/pilot_evidence.py#L47-L52`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/d3c61f7814165de8e4bcd1a8fcb5cc8342590298/src/pilot_evidence.py#L47-L52)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`acquire`** (L43): PASS -- 1 test(s) call `acquire` directly
  - `tests/test_pilot_evidence.py::test_acquire`

**Coverage summary:** 1/1 symbols verified by tests.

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

- `acquire` is called by:
  - `src/search_readiness.py::main`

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
| 1 | acquire preserves development and sealed counts under litera... | symbol | 1 test(s) call `acquire` | PASS VERIFIED |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 2 verified, 0 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (1/1 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

refactor: serialize inventory using explicit manifest fields
