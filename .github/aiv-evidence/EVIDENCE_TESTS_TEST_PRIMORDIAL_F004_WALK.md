# AIV Evidence File (v1.0)

**File:** `tests/test_primordial_f004_walk.py`
**Commit:** `a7892a38170866f3708bde106c8e279a606495cd`
**Baseline:** `af59304fd33ea679768a18c5c8cc4dcae1bf00af`
**Previous:** `80a3a8f`
**Generated:** 2026-12-28T23:25:00Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "tests/test_primordial_f004_walk.py"
  classification_rationale: "Wrong force or replay semantics can invalidate a conditional measurement"
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T23:25:00Z"
```

## Claim(s)

1. Three and four body requests with actual sampler keys must raise before insertion or impulse
2. Existing test file modified, retained in tree.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900](https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900)
- **Requirements Verified:** Build Guide v3.1 Tasks 2 and 8, verified calibration and conditional replay corrections

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`a7892a3`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/a7892a38170866f3708bde106c8e279a606495cd))

- [`tests/test_primordial_f004_walk.py#L1`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/a7892a38170866f3708bde106c8e279a606495cd/tests/test_primordial_f004_walk.py#L1)
- [`tests/test_primordial_f004_walk.py#L6-L7`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/a7892a38170866f3708bde106c8e279a606495cd/tests/test_primordial_f004_walk.py#L6-L7)
- [`tests/test_primordial_f004_walk.py#L10-L13`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/a7892a38170866f3708bde106c8e279a606495cd/tests/test_primordial_f004_walk.py#L10-L13)
- [`tests/test_primordial_f004_walk.py#L15-L41`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/a7892a38170866f3708bde106c8e279a606495cd/tests/test_primordial_f004_walk.py#L15-L41)
- [`tests/test_primordial_f004_walk.py#L53-L59`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/a7892a38170866f3708bde106c8e279a606495cd/tests/test_primordial_f004_walk.py#L53-L59)
- [`tests/test_primordial_f004_walk.py#L62`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/a7892a38170866f3708bde106c8e279a606495cd/tests/test_primordial_f004_walk.py#L62)
- [`tests/test_primordial_f004_walk.py#L67`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/a7892a38170866f3708bde106c8e279a606495cd/tests/test_primordial_f004_walk.py#L67)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`test_run_single_simulation_pbh_key_aliasing`** (L1): FAIL -- WARNING: No tests import or call `test_run_single_simulation_pbh_key_aliasing`
- **`test_particle_labels_resolve_in_particle_data`** (L6-L7): FAIL -- WARNING: No tests import or call `test_particle_labels_resolve_in_particle_data`

**Coverage summary:** 0/2 symbols verified by tests.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Found 6 errors in 4 files (checked 1 source file)

### Class C (Negative Evidence)

**Search methodology:** Ran `git diff --cached` and scanned for regression indicators.

- Test file deletions: **none**
- Test file modifications: `tests/test_primordial_f004_walk.py`
- Deleted assertions (`assert` removals in diff): **7**. One label assertion reformatted. Six expectations of successful combined forcing or a silent no-op replaced by explicit refusal checks.
- Added skip markers (`@pytest.mark.skip`, `@unittest.skip`): **none found**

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
| 1 | Three and four body requests with actual sampler keys must r... | unresolved | No automatic binding available | REVIEW MANUAL REVIEW |
| 2 | Existing test file modified, retained in tree. | structural | Class C: test edit inspected | PASS VERIFIED |

**Verdict summary:** 1 verified, 0 unverified, 1 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (0/2 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

test: require sampler keys and refusal before insertion on both body counts
