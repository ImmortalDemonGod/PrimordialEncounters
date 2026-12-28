# AIV Evidence File (v1.0)

**File:** `BUILD_GUIDE.md`
**Commit:** `b370ddfadd80d3cf04d82faecb1e2a74d3828736`
**Baseline:** `e373e017de2484a5c680b8dc53c255d9bdf7a762`
**Previous:** `2f7cb5e`
**Generated:** 2026-12-28T23:26:11Z
**Protocol:** AIV v2.0 + Addendum 2.7 (Zero-Touch Mandate)

---

## Classification (required)

```yaml
classification:
  risk_tier: R2
  sod_mode: S1
  critical_surfaces: []
  blast_radius: "BUILD_GUIDE.md"
  classification_rationale: "Wrong force or replay semantics can invalidate a conditional measurement"
  classified_by: "Miguel Ingram"
  classified_at: "2026-12-28T23:26:11Z"
```

## Claim(s)

1. Only full instructions invoke flyby_benchmark and audit follows witness and replay preparation
2. No existing tests were modified or deleted during this change.

---

## Evidence

### Class E (Intent Alignment)

- **Link:** [https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900](https://github.com/ImmortalDemonGod/PrimordialEncounters/pull/57#pullrequestreview-6537689900)
- **Requirements Verified:** Build Guide v3.1 Tasks 2 and 8, verified calibration and conditional replay corrections

### Class B (Referential Evidence)

**Scope Inventory** (SHA: [`b370ddf`](https://github.com/ImmortalDemonGod/PrimordialEncounters/tree/b370ddfadd80d3cf04d82faecb1e2a74d3828736))

- [`BUILD_GUIDE.md#L3-L5`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/b370ddfadd80d3cf04d82faecb1e2a74d3828736/BUILD_GUIDE.md#L3-L5)
- [`BUILD_GUIDE.md#L66`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/b370ddfadd80d3cf04d82faecb1e2a74d3828736/BUILD_GUIDE.md#L66)
- [`BUILD_GUIDE.md#L69-L70`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/b370ddfadd80d3cf04d82faecb1e2a74d3828736/BUILD_GUIDE.md#L69-L70)
- [`BUILD_GUIDE.md#L100`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/b370ddfadd80d3cf04d82faecb1e2a74d3828736/BUILD_GUIDE.md#L100)
- [`BUILD_GUIDE.md#L156`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/b370ddfadd80d3cf04d82faecb1e2a74d3828736/BUILD_GUIDE.md#L156)
- [`BUILD_GUIDE.md#L164`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/b370ddfadd80d3cf04d82faecb1e2a74d3828736/BUILD_GUIDE.md#L164)
- [`BUILD_GUIDE.md#L240-L242`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/b370ddfadd80d3cf04d82faecb1e2a74d3828736/BUILD_GUIDE.md#L240-L242)
- [`BUILD_GUIDE.md#L245-L248`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/b370ddfadd80d3cf04d82faecb1e2a74d3828736/BUILD_GUIDE.md#L245-L248)
- [`BUILD_GUIDE.md#L252-L253`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/b370ddfadd80d3cf04d82faecb1e2a74d3828736/BUILD_GUIDE.md#L252-L253)
- [`BUILD_GUIDE.md#L255-L256`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/b370ddfadd80d3cf04d82faecb1e2a74d3828736/BUILD_GUIDE.md#L255-L256)
- [`BUILD_GUIDE.md#L259`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/b370ddfadd80d3cf04d82faecb1e2a74d3828736/BUILD_GUIDE.md#L259)
- [`BUILD_GUIDE.md#L262`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/b370ddfadd80d3cf04d82faecb1e2a74d3828736/BUILD_GUIDE.md#L262)
- [`BUILD_GUIDE.md#L266-L271`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/b370ddfadd80d3cf04d82faecb1e2a74d3828736/BUILD_GUIDE.md#L266-L271)
- [`BUILD_GUIDE.md#L278-L279`](https://github.com/ImmortalDemonGod/PrimordialEncounters/blob/b370ddfadd80d3cf04d82faecb1e2a74d3828736/BUILD_GUIDE.md#L278-L279)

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
| 1 | Only full instructions invoke flyby_benchmark and audit foll... | unresolved | No automatic binding available | REVIEW MANUAL REVIEW |
| 2 | No existing tests were modified or deleted during this chang... | structural | Class C: all structural indicators clean | PASS VERIFIED |

**Verdict summary:** 1 verified, 0 unverified, 1 manual review.
---

## Verification Methodology

**Zero-Touch Mandate:** Verifier inspects artifacts only.
Evidence collected by `aiv commit` running: git diff (scope inventory), pytest (no claim-specific tests found), anti-cheat scan.
Ruff/mypy results are in Code Quality (not Class A) because they prove syntax/types, not behavior.

---

## Summary

docs: version the conditional execution erratum and gate full acquisition
