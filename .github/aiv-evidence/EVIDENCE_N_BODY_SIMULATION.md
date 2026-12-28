# AIV Evidence File (v1.0)

**File:** `src/n_body_simulation.py`
**Commit:** `af59304fd33ea679768a18c5c8cc4dcae1bf00af`
**Baseline:** `2d812a2237b1bf6dc889873404d92c9d44fe536d`
**Previous:** `37b6056`
**Generated:** 2026-12-28T23:24:07Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "src/n_body_simulation.py"
  classification_rationale: "Wrong force or replay semantics can invalidate a conditional measurement"
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T23:24:07Z"
```

## Claim(s)

1. The integrator uses G_CODE and refuses a superposed impulse before time or velocity changes
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900](https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900)
- **Requirements Verified:** Build Guide v3.1 Tasks 2 and 8, verified calibration and conditional replay corrections

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`af59304`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/af59304fd33ea679768a18c5c8cc4dcae1bf00af))

- [`src/n_body_simulation.py#L2`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/af59304fd33ea679768a18c5c8cc4dcae1bf00af/src/n_body_simulation.py#L2)
- [`src/n_body_simulation.py#L4-L7`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/af59304fd33ea679768a18c5c8cc4dcae1bf00af/src/n_body_simulation.py#L4-L7)
- [`src/n_body_simulation.py#L13`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/af59304fd33ea679768a18c5c8cc4dcae1bf00af/src/n_body_simulation.py#L13)
- [`src/n_body_simulation.py#L36`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/af59304fd33ea679768a18c5c8cc4dcae1bf00af/src/n_body_simulation.py#L36)
- [`src/n_body_simulation.py#L206-L207`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/af59304fd33ea679768a18c5c8cc4dcae1bf00af/src/n_body_simulation.py#L206-L207)
- [`src/n_body_simulation.py#L233-L234`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/af59304fd33ea679768a18c5c8cc4dcae1bf00af/src/n_body_simulation.py#L233-L234)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`NBodySimulation`** (L2): PASS -- 3 test(s) call `NBodySimulation` directly
  - `tests/test_force_safety.py::test_impulse_points_toward_flyby`
  - `tests/test_force_safety.py::test_disabled_kick_cannot_mutate_integrator`
  - `tests/test_primordial_f004_walk.py::test_particle_labels_resolve_in_particle_data`
- **`NBodySimulation.__init__`** (L4-L7): FAIL -- WARNING: No tests import or call `__init__`
- **`NBodySimulation.apply_analytic_kick`** (L13): PASS -- 1 test(s) call `apply_analytic_kick` directly
  - `tests/test_force_safety.py::test_disabled_kick_cannot_mutate_integrator`

**Coverage summary:** 2/3 symbols verified by tests.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Found 2 errors in 2 files (checked 1 source file)

### Class C (Negative Evidence)

**Search methodology:** Ran `git diff --cached` and scanned for regression indicators.

- Test file deletions: **none**
- Test file modifications: **none**
- Deleted assertions (`assert` removals in diff): **none found**
- Added skip markers (`@pytest.mark.skip`, `@unittest.skip`): **none found**

Historical correction [37b6056](https://github.com/ImmortalDemonGod/PrimordialEncounters/commit/37b6056038569e50e18704b377b5bebc2620da2d) · The earlier clock calibration intentionally removed assert np.isclose(self.sim.G, analytic_G). The old analytic value was incompatible with the physical clock. Both modules now use G_CODE. The current diff removes no assertion.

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
| 1 | The integrator uses G_CODE and refuses a superposed impulse ... | unresolved | No automatic binding available | REVIEW MANUAL REVIEW |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 1 verified, 0 unverified, 1 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (2/3 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

fix: reject combined kicks before integration or particle mutation
