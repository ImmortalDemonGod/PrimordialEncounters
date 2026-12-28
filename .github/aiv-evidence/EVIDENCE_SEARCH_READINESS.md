# AIV Evidence File (v1.0)

**File:** `src/search_readiness.py`
**Commit:** `2cc530a`
**Previous:** `43c238f`
**Generated:** 2026-12-28T21:58:04Z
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
  classified_at: "2026-12-28T21:58:04Z"
```

## Claim(s)

1. main dispatches acquire and audit requires separate matching replay evidence before writing readiness
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f7cb5e720becfd767bac19319a749d9b24cc427/BUILD_GUIDE.md](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f7cb5e720becfd767bac19319a749d9b24cc427/BUILD_GUIDE.md)
- **Requirements Verified:** Approved v3.1 Tasks 1, 2 and 8, conditional pilot inventory and independent replay

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`2cc530a`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/2cc530ae57ab14528ca6d128477fd62b11804901))

- [`src/search_readiness.py#L10`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2cc530ae57ab14528ca6d128477fd62b11804901/src/search_readiness.py#L10)
- [`src/search_readiness.py#L44`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2cc530ae57ab14528ca6d128477fd62b11804901/src/search_readiness.py#L44)
- [`src/search_readiness.py#L46-L47`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2cc530ae57ab14528ca6d128477fd62b11804901/src/search_readiness.py#L46-L47)
- [`src/search_readiness.py#L78-L80`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2cc530ae57ab14528ca6d128477fd62b11804901/src/search_readiness.py#L78-L80)
- [`src/search_readiness.py#L93-L95`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2cc530ae57ab14528ca6d128477fd62b11804901/src/search_readiness.py#L93-L95)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`audit`** (L10): PASS -- 1 test(s) call `audit` directly
  - `tests/test_search_readiness.py::test_anonymous_pair`
- **`main`** (L44): PASS -- 1 test(s) call `main` directly
  - `tests/test_search_readiness.py::test_anonymous_pair`

**Coverage summary:** 2/2 symbols verified by tests.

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
99df4be test: reject missing replay and inventory drift
50dbde4 test: catch a single excess-precision duration in either blind copy
2e9148e test: verify the saved observation report and holdout boundary
9fe3af6 test: exercise synthetic blind challenges and reject tampering
d0b93f9 style: group clock test dependencies
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | main dispatches acquire and audit requires separate matching... | symbol | 2 test(s) call `audit`, `main` | PASS VERIFIED |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 2 verified, 0 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (2/2 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

fix: gate conditional audit on independent replay and expose local acquisition
