# AIV Evidence File (v1.0)

**File:** `src/pilot_bundle.py`
**Commit:** `2e5f4ac`
**Generated:** 2026-12-28T01:17:51Z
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
  classified_at: "2026-12-28T01:17:51Z"
```

## Claim(s)

1. evaluate rejects unexpected challenge metadata
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29)
- **Requirements Verified:** Approved Build Guide v3.1: qualify Mars tracking recovery without claiming independent detection

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`2e5f4ac`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/2e5f4ac1a4253ff471320e506808065a75551157))

- [`src/pilot_bundle.py#L1-L145`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2e5f4ac1a4253ff471320e506808065a75551157/src/pilot_bundle.py#L1-L145)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`write`** (L1-L145): FAIL -- WARNING: No tests import or call `write`
- **`table`** (unknown): FAIL -- WARNING: No tests import or call `table`
- **`geometry`** (unknown): FAIL -- WARNING: No tests import or call `geometry`
- **`timings`** (unknown): FAIL -- WARNING: No tests import or call `timings`
- **`prepare`** (unknown): FAIL -- WARNING: No tests import or call `prepare`
- **`evaluate`** (unknown): PASS -- 1 test(s) call `evaluate` directly
  - `tests/test_search_readiness.py::test_anonymous_pair`

**Coverage summary:** 1/6 symbols verified by tests.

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

- `write` is called by:
  - `src/search_readiness.py::audit`
- `prepare` is called by:
  - `src/search_readiness.py::main`
- `evaluate` is called by:
  - `src/search_readiness.py::main`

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
| 1 | evaluate rejects unexpected challenge metadata | symbol | 1 test(s) call `evaluate` | PASS VERIFIED |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 2 verified, 0 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (1/6 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

feat: isolate the pilot challenge and record the score digest
