# AIV Evidence File (v1.0)

**File:** `src/search_readiness.py`
**Commit:** `b3fd4fb`
**Generated:** 2026-12-28T01:17:57Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "src/search_readiness.py"
  classification_rationale: "Shared search pipeline and orbit calibration. Component-wide evidence and regression checks required."
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T01:17:57Z"
```

## Claim(s)

1. audit rejects modified score receipts and refuses production eligibility
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29)
- **Requirements Verified:** Approved Build Guide v3.1: qualify Mars tracking recovery without claiming independent detection

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`b3fd4fb`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/b3fd4fb7061a292f9bc9b1d1c6a9bd892bec4259))

- [`src/search_readiness.py#L1-L94`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/b3fd4fb7061a292f9bc9b1d1c6a9bd892bec4259/src/search_readiness.py#L1-L94)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`verify_receipts`** (L1-L94): FAIL -- WARNING: No tests import or call `verify_receipts`
- **`audit`** (unknown): PASS -- 1 test(s) call `audit` directly
  - `tests/test_search_readiness.py::test_anonymous_pair`
- **`main`** (unknown): PASS -- 1 test(s) call `main` directly
  - `tests/test_search_readiness.py::test_anonymous_pair`

**Coverage summary:** 2/3 symbols verified by tests.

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
9fe3af6 test: exercise synthetic blind challenges and reject tampering
d0b93f9 style: group clock test dependencies
2f39bc7 style: group pilot test imports
6bf1bb3 test: cover tag correction and nuisance absorption
37cac2a test: reproduce wrong orbit under the production clock
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | audit rejects modified score receipts and refuses production... | symbol | 1 test(s) call `audit` | PASS VERIFIED |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 2 verified, 0 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (2/3 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

feat: enforce conditional audit and separate operator roles
