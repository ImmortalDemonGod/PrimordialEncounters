# AIV Evidence File (v1.0)

**File:** `README.md`
**Commit:** `a51932cedd59018c27b8aa0a1d88f3879459b4ea`
**Baseline:** `b370ddfadd80d3cf04d82faecb1e2a74d3828736`
**Previous:** `fa20976`
**Generated:** 2026-12-28T23:26:15Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "README.md"
  classification_rationale: "Wrong force or replay semantics can invalidate a conditional measurement"
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T23:26:15Z"
```

## Claim(s)

1. README names both baseline examples and the combined-force refusal
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900](https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900)
- **Requirements Verified:** Build Guide v3.1 Tasks 2 and 8, verified calibration and conditional replay corrections

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`a51932c`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/a51932cedd59018c27b8aa0a1d88f3879459b4ea))

- [`README.md#L56`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/a51932cedd59018c27b8aa0a1d88f3879459b4ea/README.md#L56)
- [`README.md#L68`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/a51932cedd59018c27b8aa0a1d88f3879459b4ea/README.md#L68)
- [`README.md#L70`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/a51932cedd59018c27b8aa0a1d88f3879459b4ea/README.md#L70)
- [`README.md#L82`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/a51932cedd59018c27b8aa0a1d88f3879459b4ea/README.md#L82)
- [`README.md#L86`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/a51932cedd59018c27b8aa0a1d88f3879459b4ea/README.md#L86)
- [`README.md#L91`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/a51932cedd59018c27b8aa0a1d88f3879459b4ea/README.md#L91)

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
a7892a3 test: require sampler keys and refusal before insertion on both body counts
db5ae31 test: specify calibrated impulses and reject combined forcing
ec0c6bf test: verify both fixed-mask injection orders and duration-cut failure
cce1b89 test: enumerate all mandatory replay attestations
6edf7ae test: challenge mismatched replay ledger and amplitude
```

## Claim Verification Matrix

| # | Claim | Type | Evidence | Verdict |
|---|-------|------|----------|---------|
| 1 | README names both baseline examples and the combined-force r... | unresolved | No automatic binding available | REVIEW MANUAL REVIEW |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 1 verified, 0 unverified, 1 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), pytest (no claim-specific tests found), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

docs: describe disabled legacy entry points and inventory clearance
