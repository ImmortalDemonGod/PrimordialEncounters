# AIV Evidence File (v1.0)

**File:** `src/search_readiness.py`
**Commit:** `8380aae67ea8485299123c5e9cacaac2e7eff4b7`
**Baseline:** `d3c61f7814165de8e4bcd1a8fcb5cc8342590298`
**Previous:** `0fce1ae`
**Generated:** 2026-12-28T21:59:31Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "src/search_readiness.py"
  classification_rationale: "Incorrect pilot provenance or scoring could invalidate the full conditional handoff"
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T21:59:31Z"
```

## Claim(s)

1. main keeps the acquire and audit dispatch after import ordering
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f7cb5e720becfd767bac19319a749d9b24cc427/BUILD_GUIDE.md](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f7cb5e720becfd767bac19319a749d9b24cc427/BUILD_GUIDE.md)
- **Requirements Verified:** Approved v3.1 Tasks 1, 2 and 8, conditional pilot inventory and independent replay

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`8380aae`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/8380aae67ea8485299123c5e9cacaac2e7eff4b7))

- [`src/search_readiness.py#L10`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/8380aae67ea8485299123c5e9cacaac2e7eff4b7/src/search_readiness.py#L10)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`<module>`** (L10): FAIL -- WARNING: No tests import or call `<module>`

**Coverage summary:** 0/1 symbols verified by tests.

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
6edf7ae test: challenge mismatched replay ledger and amplitude
fb1fd90 test: separate ledger checks from report execution
99df4be test: reject missing replay and inventory drift
50dbde4 test: catch a single excess-precision duration in either blind copy
2e9148e test: verify the saved observation report and holdout boundary
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | main keeps the acquire and audit dispatch after import order... | unresolved | No automatic binding available | REVIEW MANUAL REVIEW |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 1 verified, 0 unverified, 1 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (0/1 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

style: normalize imports for the conditional command
