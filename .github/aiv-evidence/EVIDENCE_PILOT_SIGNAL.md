# AIV Evidence File (v1.0)

**File:** `src/pilot_signal.py`
**Commit:** `2e5f4ac1a4253ff471320e506808065a75551157`
**Baseline:** `9fe3af665ebb98f4d2e346d878aa9c8c2bbb83c4`
**Generated:** 2026-12-28T01:17:45Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "src/pilot_signal.py"
  classification_rationale: "Shared search pipeline and orbit calibration. Component-wide evidence and regression checks required."
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T01:17:45Z"
```

## Claim(s)

1. launch adds one massive flyby without mutating the baseline
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29)
- **Requirements Verified:** Approved Build Guide v3.1: qualify Mars tracking recovery without claiming independent detection

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`2e5f4ac`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/2e5f4ac1a4253ff471320e506808065a75551157))

- [`src/pilot_signal.py#L1-L130`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2e5f4ac1a4253ff471320e506808065a75551157/src/pilot_signal.py#L1-L130)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`particle`** (L1-L130): PASS -- 1 test(s) call `particle` directly
  - `tests/test_search_readiness.py::test_one_mass`
- **`initial`** (unknown): FAIL -- WARNING: No tests import or call `initial`
- **`launch`** (unknown): PASS -- 1 test(s) call `launch` directly
  - `tests/test_search_readiness.py::test_one_mass`
- **`aim`** (unknown): FAIL -- WARNING: No tests import or call `aim`
- **`displacements`** (unknown): FAIL -- WARNING: No tests import or call `displacements`
- **`template`** (unknown): FAIL -- WARNING: No tests import or call `template`
- **`change`** (unknown): FAIL -- WARNING: No tests import or call `change`

**Coverage summary:** 2/7 symbols verified by tests.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Found 4 errors in 2 files (checked 1 source file)

### Class C (Negative Evidence)

**Search methodology:** Ran `git diff --cached` and scanned for regression indicators.

- Test file deletions: **none**
- Test file modifications: **none**
- Deleted assertions (`assert` removals in diff): **none found**
- Added skip markers (`@pytest.mark.skip`, `@unittest.skip`): **none found**

**Downstream impact analysis (AST):**

- `template` is called by:
  - `src/pilot_bundle.py::geometry`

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
| 1 | launch adds one massive flyby without mutating the baseline | symbol | 1 test(s) call `launch` | PASS VERIFIED |
| 2 | No existing tests were modified or deleted during this chang... | symbol | 0 tests call `change` | FAIL UNVERIFIED |

**Verdict summary:** 1 verified, 1 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (2/7 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

feat: calculate the single-mass IAS15 control on both legs
