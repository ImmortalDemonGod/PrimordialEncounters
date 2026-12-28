# AIV Evidence File (v1.0)

**File:** `src/constants.py`
**Commit:** `c8ca3e68a87cf49797ab3ee06babc46ca0f92aa6`
**Baseline:** `db5ae31cab576c9c4752bd9852ccf1a557b8c786`
**Generated:** 2026-12-28T23:23:52Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "src/constants.py"
  classification_rationale: "Wrong force or replay semantics can invalidate a conditional measurement"
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T23:23:52Z"
```

## Claim(s)

1. G_CODE converts DE440 solar GM using the IAU astronomical unit and Julian year divided by tau
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900](https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900)
- **Requirements Verified:** Build Guide v3.1 Tasks 2 and 8, verified calibration and conditional replay corrections

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`c8ca3e6`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/c8ca3e68a87cf49797ab3ee06babc46ca0f92aa6))

- [`src/constants.py#L4`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/c8ca3e68a87cf49797ab3ee06babc46ca0f92aa6/src/constants.py#L4)
- [`src/constants.py#L7-L8`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/c8ca3e68a87cf49797ab3ee06babc46ca0f92aa6/src/constants.py#L7-L8)
- [`src/constants.py#L11-L12`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/c8ca3e68a87cf49797ab3ee06babc46ca0f92aa6/src/constants.py#L11-L12)
- [`src/constants.py#L23-L29`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/c8ca3e68a87cf49797ab3ee06babc46ca0f92aa6/src/constants.py#L23-L29)

### Class A (Execution Evidence)

**Per-symbol test coverage (AST analysis):**

- **`<module>`** (L4): FAIL -- WARNING: No tests import or call `<module>`

**Coverage summary:** 0/1 symbols verified by tests.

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
db5ae31 test: specify calibrated impulses and reject combined forcing
ec0c6bf test: verify both fixed-mask injection orders and duration-cut failure
cce1b89 test: enumerate all mandatory replay attestations
6edf7ae test: challenge mismatched replay ledger and amplitude
fb1fd90 test: separate ledger checks from report execution
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | G_CODE converts DE440 solar GM using the IAU astronomical un... | unresolved | No automatic binding available | REVIEW MANUAL REVIEW |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 1 verified, 0 unverified, 1 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), AST symbol-to-test binding (0/1 symbols verified), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

fix: derive one solar gravity scale for the Julian code clock
