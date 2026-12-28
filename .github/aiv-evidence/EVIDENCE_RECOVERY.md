# AIV Evidence File (v1.0)

**File:** `src/recovery.py`
**Commit:** `0d2d1b3`
**Generated:** 2026-12-28T01:15:26Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "src/recovery.py"
  classification_rationale: "Shared search pipeline and orbit calibration. Component-wide evidence and regression checks required."
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T01:15:26Z"
```

## Claim(s)

1. score refuses an absorbed template instead of fitting an arbitrary amplitude
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29)
- **Requirements Verified:** Approved Build Guide v3.1: qualify Mars tracking recovery without claiming independent detection

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`0d2d1b3`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/0d2d1b302727de0a2edf161328fa488268ac4f8a))

- [`src/recovery.py#L1-L48`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/0d2d1b302727de0a2edf161328fa488268ac4f8a/src/recovery.py#L1-L48)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`design`** (L1-L48): FAIL -- WARNING: No tests import or call `design`
- **`residual`** (unknown): FAIL -- WARNING: No tests import or call `residual`
- **`score`** (unknown): PASS -- 1 test(s) call `score` directly
  - `tests/test_mars_pilot.py::test_refit`

**Coverage summary:** 1/3 symbols verified by tests.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Success: no issues found in 1 source file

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
| 1 | score refuses an absorbed template instead of fitting an arb... | symbol | 1 test(s) call `score` | PASS VERIFIED |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 2 verified, 0 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (1/3 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

feat: fit both hypotheses and reject nuisance degeneracy
