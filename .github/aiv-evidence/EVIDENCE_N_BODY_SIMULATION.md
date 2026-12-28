# AIV Evidence File (v1.0)

**File:** `src/n_body_simulation.py`
**Commit:** `37cac2a`
**Previous:** `ecf63ff`
**Generated:** 2026-12-28T01:12:59Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "src/n_body_simulation.py"
  classification_rationale: "Shared search pipeline and orbit calibration. Component-wide evidence and regression checks required."
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T01:12:59Z"
```

## Claim(s)

1. NBodySimulation uses a solar gravitational parameter consistent with the internal clock
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29)
- **Requirements Verified:** Approved Build Guide v3.1: qualify Mars tracking recovery without claiming independent detection

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`37cac2a`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/37cac2a19d66b9490a5f782ed5a1ab6d1dbf9177))

- [`src/n_body_simulation.py#L4-L5`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/37cac2a19d66b9490a5f782ed5a1ab6d1dbf9177/src/n_body_simulation.py#L4-L5)
- [`src/n_body_simulation.py#L40-L41`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/37cac2a19d66b9490a5f782ed5a1ab6d1dbf9177/src/n_body_simulation.py#L40-L41)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`NBodySimulation`** (L4-L5): PASS -- 1 test(s) call `NBodySimulation` directly
  - `tests/test_primordial_f004_walk.py::test_particle_labels_resolve_in_particle_data`
- **`NBodySimulation.__init__`** (L40-L41): FAIL -- WARNING: No tests import or call `__init__`

**Coverage summary:** 1/2 symbols verified by tests.

### Code Quality (Linting & Types)

- **ruff:** 24 error(s)
- **mypy:** Found 2 errors in 2 files (checked 1 source file)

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
| 1 | NBodySimulation uses a solar gravitational parameter consist... | symbol | 1 test(s) call `NBodySimulation` | PASS VERIFIED |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 2 verified, 0 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (1/2 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

fix: calibrate gravity to the runner clock
