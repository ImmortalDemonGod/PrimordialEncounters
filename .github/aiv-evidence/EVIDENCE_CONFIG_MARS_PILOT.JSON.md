# AIV Evidence File (v1.0)

**File:** `config/mars-pilot.json`
**Commit:** `70a8401e6307a4a7945bba494550433841cce9af`
**Baseline:** `e9fadd66d9fc2e8d214f7452867a1093f3a8f442`
**Generated:** 2026-12-28T01:14:52Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "config/mars-pilot.json"
  classification_rationale: "Shared search pipeline and orbit calibration. Component-wide evidence and regression checks required."
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T01:14:52Z"
```

## Claim(s)

1. mars-pilot.json pins the approved Odyssey and MRO byte digests and training year
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29)
- **Requirements Verified:** Approved Build Guide v3.1: qualify Mars tracking recovery without claiming independent detection

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`70a8401`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/70a8401e6307a4a7945bba494550433841cce9af))

- [`config/mars-pilot.json#L1-L27`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/70a8401e6307a4a7945bba494550433841cce9af/config/mars-pilot.json#L1-L27)

### Class A (Execution Evidence)

**WARNING:** No tests found that directly import or reference the changed file.
This file has no claim-specific execution evidence.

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
37cac2a test: reproduce wrong orbit under the production clock
6557cb2 fix(n_body): guarded _label_of() everywhere + pin kick no-op — completes the label machinery (review #52/#54, CodeRabbit)
f3e9458 test(primordial-f004-walk-tests): tests/test_primordial_f004_walk.py
926396d test(primordial-f004-walk-tests): tests/primordial-f004-walk.bug-catalog.md
39900e0 ownership: write out 'astronomical_units' in full — no half-abbreviated names
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | mars-pilot.json pins the approved Odyssey and MRO byte diges... | unresolved | No automatic binding available | REVIEW MANUAL REVIEW |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 1 verified, 0 unverified, 1 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), pytest (no claim-specific tests found), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

config: freeze pilot kernels, sample and selection
