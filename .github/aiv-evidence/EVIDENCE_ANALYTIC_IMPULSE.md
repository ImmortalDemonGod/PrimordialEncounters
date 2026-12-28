# AIV Evidence File (v1.0)

**File:** `src/analytic_impulse.py`
**Commit:** `2d812a2237b1bf6dc889873404d92c9d44fe536d`
**Baseline:** `c8ca3e68a87cf49797ab3ee06babc46ca0f92aa6`
**Generated:** 2026-12-28T23:23:59Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "src/analytic_impulse.py"
  classification_rationale: "Wrong force or replay semantics can invalidate a conditional measurement"
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T23:23:59Z"
```

## Claim(s)

1. Both signed impacts accelerate toward the passing mass with magnitude 2 G_CODE M over b v
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900](https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900)
- **Requirements Verified:** Build Guide v3.1 Tasks 2 and 8, verified calibration and conditional replay corrections

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`2d812a2`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/2d812a2237b1bf6dc889873404d92c9d44fe536d))

- [`src/analytic_impulse.py#L3-L9`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2d812a2237b1bf6dc889873404d92c9d44fe536d/src/analytic_impulse.py#L3-L9)
- [`src/analytic_impulse.py#L69-L70`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2d812a2237b1bf6dc889873404d92c9d44fe536d/src/analytic_impulse.py#L69-L70)
- [`src/analytic_impulse.py#L108-L109`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2d812a2237b1bf6dc889873404d92c9d44fe536d/src/analytic_impulse.py#L108-L109)
- [`src/analytic_impulse.py#L115`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2d812a2237b1bf6dc889873404d92c9d44fe536d/src/analytic_impulse.py#L115)
- [`src/analytic_impulse.py#L154`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2d812a2237b1bf6dc889873404d92c9d44fe536d/src/analytic_impulse.py#L154)
- [`src/analytic_impulse.py#L161`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2d812a2237b1bf6dc889873404d92c9d44fe536d/src/analytic_impulse.py#L161)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`calculate_velocity_kick`** (L3-L9): PASS -- 2 test(s) call `calculate_velocity_kick` directly
  - `tests/test_force_safety.py::test_impulse_points_toward_flyby`
  - `tests/test_force_safety.py::test_degenerate_kick`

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

**Downstream impact analysis (AST):**

- `calculate_velocity_kick` is called by:
  - `src/n_body_simulation.py::apply_analytic_kick`

### Class F (Provenance Evidence)

**Test file chain-of-custody:**

No covering test files found.

**Recent test directory history** (`git log --oneline -5 -- tests/`):

```
db5ae31 test: specify calibrated impulses and reject combined forcing
ec0c6bf test: verify both fixed-mask injection orders and duration-cut failure
cce1b89 test: enumerate all mandatory replay attestations
6edf7ae test: challenge mismatched replay ledger and amplitude
fb1fd90 test: separate ledger checks from report execution
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | Both signed impacts accelerate toward the passing mass with ... | unresolved | No automatic binding available | REVIEW MANUAL REVIEW |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 1 verified, 0 unverified, 1 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (1/1 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

fix: point the standalone impulse toward the perturber in calibrated units
