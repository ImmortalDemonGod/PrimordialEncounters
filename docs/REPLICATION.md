# Replaying the conditional Mars pilot

Start with the approved Build Guide v3.1. The executable scope here is the fixed-DE440s route. There is no independent ephemeris fit, calibrated bank search, production mode or candidate result. The legacy perturbed runner still attempts a kick after inserting a mass (#29). This pilot uses a separate direct IAS15 pair and makes no claim that #29 is closed.

## Offline environment

Use a fresh macOS arm64 Python 3.11 checkout. Set PE to the mounted external run root containing the verified wheels and original inputs. Keep new outputs on that volume, outside Git. Do not point a scorer at the input root. From the repository root in a fresh shell, verify the mount, then run

```bash
: "${PE:?set an external run root}"
df -h "$PE"
export TMPDIR="$PE/tmp" XDG_CACHE_HOME="$PE/cache" MPLCONFIGDIR="$PE/mpl"
export PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
mkdir -p "$TMPDIR" "$XDG_CACHE_HOME" "$MPLCONFIGDIR"
python3.11 -m venv "$PE/replay-env"
. "$PE/replay-env/bin/activate"
python -m pip install --no-index --find-links "$PE/wheels" --require-hashes -r requirements.lock
python -m pip check
python -m pytest -p no:cacheprovider -vv -ra tests
python -m src.pilot_report --config config/mars-pilot.json --inputs "$PE/inputs" --out "$PE/replay-report"
```

Every output directory must be new. A missing PE skips the saved-data test, which disqualifies acceptance. The report emits inventory, pass selection, light-time and perturbation ledger, geometry, RMS values, local timing and a three-panel PNG. The plotted response is the physical template before the blinded control multiplier. Do not place generated data in Git.

## Inputs and interpretation

Use the frozen eleven files named and hashed in config/mars-pilot.json. Acquisition during this run was separate from the offline commands. The proposed full-bank acquire and flyby_benchmark commands are outside this conditional build. Never replace a file to make a changed hash pass.

* [JPL tracking](https://ssd.jpl.nasa.gov/planets/obs_data.html) includes Odyssey and MRO reduced two-way range times. Credit Konopliv et al., Icarus 211, 401–428 (2011). Preserve both headers. Only 2007 passes go to selection. Later years are limited to file integrity, schema and counts. Correct station reception tags once. Use first two passes per mission per month that satisfy the elongation rule.
* [NAIF generic kernels](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/) supply the planetary SPK, leap seconds, binary Earth orientation, station SPK and station comments. [JPL parameters](https://ssd.jpl.nasa.gov/astro_par.html) supply system masses. The Sun and systems 1 through 9 use DE440s at JD 2450386.5 TDB. The Ceres and Vesta states are Horizons responses ast1.txt and ast4.txt with small-body selectors 1 and 4, centre @0, geometric ECLIPJ2000, AU/day, vector table 2 at the same epoch. Corresponding SBDB responses sb1.json and sb4.json include physical GM. Horizons labels the asteroid reference centre DE441. Generated timestamps and fitted solutions can change. Re-querying is a new snapshot.
* The two delay solvers share kernels and a station clock convention. Their difference checks numerical implementation only. They include moving sites, both legs and solar monopole delay. The limited fit absorbs mission offsets and station differences. Equal scale comes from combining the stated 7 and 2 ns errors in quadrature. Plasma beyond the angular cut, relative spacecraft orbit errors, cross-pass correlations and the original ephemeris fit remain limitations.
* The signal is a first-order line-of-sight projection of N-body displacements evaluated on both nominal legs. Earth-system translation is applied to the station. Higher-order changes in light time, external perturbers and lunar differential motion are outside the pilot. The timing refinement moved the launch epoch while keeping 450 AU and 200 km/s fixed. This is a 2007 control, not a reproduction of Tran et al. Figure 3.

## Blind roles

The custodian runs prepare-pilot from the guide once and retains the private directory. Copy only the anonymous challenge, approved configuration, source modules and locked dependencies into an isolated offline scoring environment. Deny the scorer access to original files, private directory and network. The scorer runs pilot once in a fresh output directory. Freeze blind_scores.json and send its SHA-256 to the verifier before key access. Preserve the exact JSON bytes.

The verifier independently checks the challenge and score digest, writes the witnessed digest as the first field in private/witness.sha256 and runs audit with --scope conditional per the guide. Keep the truth file outside Git and away from the scorer. Independently recompute both amplitudes by QR projection. Replaying the same challenge must reproduce the committed digest. A new challenge has a fresh assignment and cannot replace the first receipt.

## Blind integrity and reference run

The first exercise at f3bd664 is disqualified. Its injected durations had more fractional digits than the original data. Keep the first receipts for diagnosis only. The corrected protocol uses a fresh custodian assignment and a new output tree. It rounds both streams to the source resolution of 0.001 microseconds and serializes each duration with exactly three places. The custodian checks every field before release. The scorer rejects mixed precision or numeric rather than fixed-place fields. The verifier requires both precision attestations and an independently witnessed digest. A new assignment may coincidentally have the same order as an earlier one.

Use only the repeated exercise for the following recovery result. Preserve the source archives unchanged. At 1 ns per tick, half a tick corresponds to about 0.075 m in one-way equivalent range. Any change in model, file precision or score implementation requires new verification.


The fixed selection contains 46 passes at 10 stations. The prefit and postfit RMS were 6.5000 and 2.0952 m. The largest two-solver discrepancy was 0.000137 m rounded up. The local fit removed 29.12% of the template norm. The unscaled expected postfit signal-to-noise was 0.888 using the assumed weights. The custodian used a 22.53-fold scaled control. The score ranked it first and recovered its added amplitude to 0.248% relative error (22.47485 recovered versus 22.53064 injected). This measures a controlled numerical recovery using the same waveform family. Neither the unscaled signal nor the error distribution was validated as a detectable physical event.

[Lehmann’s pinned implementation](https://github.com/benvlehmann/pbh_encounters/tree/b047b20ffb33f74e34ab6aadcf13deb37ac1f068) contains simulations, cached Horizons states, sampling and inference. The added evidence here is a reproducible path from reduced DSN passes through two-leg delay, refitted anonymous control and independent replay. See src/ranging.py, src/light_time.py, src/pilot_bundle.py and src/recovery.py. Corresponding performance on that package is untested. Neither superiority in precision nor a false-alarm threshold follows. The next scientific gate is an independently qualified observation-excluded background or original-fit response, followed by science review and measured bank sizing.
