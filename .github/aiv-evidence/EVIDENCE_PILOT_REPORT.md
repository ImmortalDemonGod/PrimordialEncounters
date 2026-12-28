# AIV Evidence File (v1.0)

**File:** `src/pilot_report.py`
**Commit:** `2f9896c2e7b32ca2562d6a05c562f001986d1510`
**Baseline:** `caf6b791f049289d242fbdc084013d28d3fdd2ce`
**Generated:** 2026-12-28T01:20:21Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "src/pilot_report.py"
  classification_rationale: "Shared search pipeline and orbit calibration. Component-wide evidence and regression checks required."
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T01:20:21Z"
```

## Claim(s)

1. report exports RMS values and a three-panel plot using the same frozen inputs
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29)
- **Requirements Verified:** Approved Build Guide v3.1: qualify Mars tracking recovery without claiming independent detection

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`2f9896c`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/2f9896c2e7b32ca2562d6a05c562f001986d1510))

- [`src/pilot_report.py#L1-L82`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f9896c2e7b32ca2562d6a05c562f001986d1510/src/pilot_report.py#L1-L82)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`render`** (L1-L82): FAIL -- WARNING: No tests import or call `render`
- **`report`** (unknown): FAIL -- WARNING: No tests import or call `report`

**Coverage summary:** 0/2 symbols verified by tests.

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
9fe3af6 test: exercise synthetic blind challenges and reject tampering
d0b93f9 style: group clock test dependencies
2f39bc7 style: group pilot test imports
6bf1bb3 test: cover tag correction and nuisance absorption
37cac2a test: reproduce wrong orbit under the production clock
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | report exports RMS values and a three-panel plot using the s... | symbol | 0 tests call `report` | FAIL UNVERIFIED |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 1 verified, 1 unverified, 0 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (0/2 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

feat: produce label-free pilot diagnostics and residual plots
