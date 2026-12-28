# AIV Evidence File (v1.0)

**File:** `BUILD_GUIDE.md`
**Commit:** `37c41be`
**Generated:** 2026-12-28T01:11:32Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R0
  sod_mode: S0
  critical_surfaces: []
  blast_radius: "BUILD_GUIDE.md"
  classification_rationale: "Documentation only. No runtime behavior changes."
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T01:11:32Z"
```

## Claim(s)

1. BUILD_GUIDE.md names the pilot holdout boundary and separate production qualification
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29](https://github.com/ImmortalDemonGod/PrimordialEncounters/issues/29)
- **Requirements Verified:** Approved Build Guide v3.1: qualify Mars tracking recovery without claiming independent detection

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`37c41be`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/37c41beefe9d1f47684803d4efa6c1dfccb5893a))

- [`BUILD_GUIDE.md#L1-L298`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/37c41beefe9d1f47684803d4efa6c1dfccb5893a/BUILD_GUIDE.md#L1-L298)

### Class A (Execution Evidence)

**WARNING:** No tests found that directly import or reference the changed file.
This file has no claim-specific execution evidence.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Found 1 error in 1 file (errors prevented further checking)

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | BUILD_GUIDE.md names the pilot holdout boundary and separate... | unresolved | No automatic binding available | REVIEW MANUAL REVIEW |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C not collected | REVIEW MANUAL REVIEW |

**Verdict summary:** 0 verified, 0 unverified, 2 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), pytest (no claim-specific tests found).
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

docs: pin approved Mars search Build Guide v3.1
