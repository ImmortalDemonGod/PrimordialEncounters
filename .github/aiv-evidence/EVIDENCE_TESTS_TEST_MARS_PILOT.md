# AIV Evidence File (v1.0)

**File:** `tests/test_mars_pilot.py`
**Commit:** `70a8401`
**Generated:** 2026-12-28T01:14:58Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "tests/test_mars_pilot.py"
  classification_rationale: "Shared search pipeline and orbit calibration. Component-wide evidence and regression checks required."
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T01:14:58Z"
```

## Claim(s)

1. test_refit rejects an unidentifiable template
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29)
- **Requirements Verified:** Approved Build Guide v3.1: qualify Mars tracking recovery without claiming independent detection

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`70a8401`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/70a8401e6307a4a7945bba494550433841cce9af))

- [`tests/test_mars_pilot.py#L1-L28`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/70a8401e6307a4a7945bba494550433841cce9af/tests/test_mars_pilot.py#L1-L28)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`test_timestamp`** (L1-L28): FAIL -- WARNING: No tests import or call `test_timestamp`
- **`test_time_units`** (unknown): FAIL -- WARNING: No tests import or call `test_time_units`
- **`test_refit`** (unknown): FAIL -- WARNING: No tests import or call `test_refit`

**Coverage summary:** 0/3 symbols verified by tests.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Found 3 errors in 2 files (checked 1 source file)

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
37cac2a test: reproduce wrong orbit under the production clock
6557cb2 fix(n_body): guarded _label_of() everywhere + pin kick no-op — completes the label machinery (review #52/#54, CodeRabbit)
f3e9458 test(primordial-f004-walk-tests): tests/test_primordial_f004_walk.py
926396d test(primordial-f004-walk-tests): tests/primordial-f004-walk.bug-catalog.md
39900e0 ownership: write out 'astronomical_units' in full — no half-abbreviated names
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | test_refit rejects an unidentifiable template | symbol | 0 tests call `test_refit` | FAIL UNVERIFIED |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 1 verified, 1 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (0/3 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

test: cover tag correction and nuisance absorption
