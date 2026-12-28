# AIV Evidence File (v1.0)

**File:** `src/ranging.py`
**Commit:** `31c899c58466c904c2a3e441a72eefdc44ef1a03`
**Baseline:** `55d158a716526f5a263a47e2658cc89b164351ef`
**Previous:** `1db6e4c`
**Generated:** 2026-12-28T01:16:52Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "src/ranging.py"
  classification_rationale: "Shared search pipeline and orbit calibration. Component-wide evidence and regression checks required."
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T01:16:52Z"
```

## Claim(s)

1. parse_pass retains the corrected station tag and the unchanged observed duration
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29)
- **Requirements Verified:** Approved Build Guide v3.1: qualify Mars tracking recovery without claiming independent detection

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`31c899c`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/31c899c58466c904c2a3e441a72eefdc44ef1a03))

- [`src/ranging.py#L6-L7`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/31c899c58466c904c2a3e441a72eefdc44ef1a03/src/ranging.py#L6-L7)
- [`src/ranging.py#L41-L50`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/31c899c58466c904c2a3e441a72eefdc44ef1a03/src/ranging.py#L41-L50)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`parse_pass`** (L6-L7): PASS -- 1 test(s) call `parse_pass` directly
  - `tests/test_mars_pilot.py::test_timestamp`

**Coverage summary:** 1/1 symbols verified by tests.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Found 1 error in 1 file (checked 1 source file)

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
6bf1bb3 test: cover tag correction and nuisance absorption
37cac2a test: reproduce wrong orbit under the production clock
6557cb2 fix(n_body): guarded _label_of() everywhere + pin kick no-op — completes the label machinery (review #52/#54, CodeRabbit)
f3e9458 test(primordial-f004-walk-tests): tests/test_primordial_f004_walk.py
926396d test(primordial-f004-walk-tests): tests/primordial-f004-walk.bug-catalog.md
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | parse_pass retains the corrected station tag and the unchang... | symbol | 1 test(s) call `parse_pass` | PASS VERIFIED |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 2 verified, 0 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (1/1 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

style: align ranging imports and fields
