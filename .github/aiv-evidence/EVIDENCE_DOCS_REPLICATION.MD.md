# AIV Evidence File (v1.0)

**File:** `docs/REPLICATION.md`
**Commit:** `fa20976`
**Previous:** `5bacc22`
**Generated:** 2026-12-28T21:58:53Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "docs/REPLICATION.md"
  classification_rationale: "Incorrect pilot provenance or scoring could invalidate the full conditional handoff"
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T21:58:53Z"
```

## Claim(s)

1. Replication instructions require a separate score, ledgers and independent QR checks
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f7cb5e720becfd767bac19319a749d9b24cc427/BUILD_GUIDE.md](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/2f7cb5e720becfd767bac19319a749d9b24cc427/BUILD_GUIDE.md)
- **Requirements Verified:** Approved v3.1 Tasks 1, 2 and 8, conditional pilot inventory and independent replay

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`fa20976`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/fa2097689e182e05cf900a255b906939c08a5e56))

- [`docs/REPLICATION.md#L27`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/fa2097689e182e05cf900a255b906939c08a5e56/docs/REPLICATION.md#L27)
- [`docs/REPLICATION.md#L38-L48`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/fa2097689e182e05cf900a255b906939c08a5e56/docs/REPLICATION.md#L38-L48)

### Class A (Execution Evidence)

**WARNING:** No tests found that directly import or reference the changed file.
This file has no claim-specific execution evidence.

### Code Quality (Linting & Types)

- **ruff:** All checks passed
- **mypy:** Found 1 error in 1 file (errors prevented further checking)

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
fb1fd90 test: separate ledger checks from report execution
99df4be test: reject missing replay and inventory drift
50dbde4 test: catch a single excess-precision duration in either blind copy
2e9148e test: verify the saved observation report and holdout boundary
9fe3af6 test: exercise synthetic blind challenges and reject tampering
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | Replication instructions require a separate score, ledgers a... | unresolved | No automatic binding available | REVIEW MANUAL REVIEW |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 1 verified, 0 unverified, 1 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), pytest (no claim-specific tests found), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

docs: specify offline intake and independent evidence contract
