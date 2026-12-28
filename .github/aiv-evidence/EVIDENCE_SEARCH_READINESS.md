# AIV Evidence File (v1.0)

**File:** `src/search_readiness.py`
**Commit:** `524bce3`
**Previous:** `caf6b79`
**Generated:** 2026-12-28T01:28:08Z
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
  classified_at: "2026-12-28T01:28:08Z"
```

## Claim(s)

1. audit requires matching one-nanosecond attestations from custodian and scorer
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29)
- **Requirements Verified:** Approved v3.1 Task 2: reject any side channel that reveals the hidden assignment

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`524bce3`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/524bce3f9d01f656e253138115f9ec27c728b34b))

- [`src/search_readiness.py#L23-L24`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/524bce3f9d01f656e253138115f9ec27c728b34b/src/search_readiness.py#L23-L24)
- [`src/search_readiness.py#L48`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/524bce3f9d01f656e253138115f9ec27c728b34b/src/search_readiness.py#L48)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`verify_receipts`** (L23-L24): FAIL -- WARNING: No tests import or call `verify_receipts`
- **`audit`** (L48): PASS -- 1 test(s) call `audit` directly
  - `tests/test_search_readiness.py::test_anonymous_pair`

**Coverage summary:** 1/2 symbols verified by tests.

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
50dbde4 test: catch a single excess-precision duration in either blind copy
2e9148e test: verify the saved observation report and holdout boundary
9fe3af6 test: exercise synthetic blind challenges and reject tampering
d0b93f9 style: group clock test dependencies
2f39bc7 style: group pilot test imports
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | audit requires matching one-nanosecond attestations from cus... | symbol | 1 test(s) call `audit` | PASS VERIFIED |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 2 verified, 0 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (1/2 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

fix: require identical precision attestations for conditional audit
