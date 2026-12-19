# Compare simulated and measured spectra offline

**Task:** Find how far a measured resonance dip moved from the simulated one, with the correct sign, using two CSV files and Python. No account, network or third-party package is needed.

Install the client first. See [Install the offline client](install.md). Run the commands below in the extracted folder, which contains `simulation.csv` and `measurement.csv`. The same files are in [examples/](../examples). Both are synthetic.

## Command line

```text
python -m opticai_client simulation.csv measurement.csv
```

```text
{
  "protocol": "opticai.shift.v1",
  "status": "resolved",
  "shift_nm": 0.22000000000002728,
  "sampling_limits_nm": [
    0.20000000000004547,
    0.2400000000000091
  ],
  "reasons": [],
  "simulation_nm": 1550.0,
  "measurement_nm": 1550.22
}
```

The shift is **measured minus simulated**. A positive value means the measured dip sits at a longer wavelength. The two files have their sampled minima at 1550.00 nm and 1550.22 nm on a 0.01 nm grid, so the shift is +0.22 nm. The long decimals are floating-point rounding.

The exit code tells a script what happened.

| Exit code | Status | Meaning |
| --- | --- | --- |
| 0 | `resolved` | The sampling limits exclude zero |
| 1 | `review` | Look at `reasons`. The shift may be present but unresolved, or withheld as `null` |
| 2 | — | Invalid input. The message names the problem |

## Python

```python
from opticai_client import compare_csv

for simulation, measurement in [
    ("simulation.csv", "measurement.csv"),
    ("measurement.csv", "simulation.csv"),
    ("simulation.csv", "simulation.csv"),
]:
    r = compare_csv(simulation, measurement)
    low, high = r["sampling_limits_nm"]
    print(f"{r['status']}: {r['shift_nm']:+.2f} nm, limits {low:+.2f} to {high:+.2f} nm, {r['reasons']}")
```

```text
resolved: +0.22 nm, limits +0.20 to +0.24 nm, []
resolved: -0.22 nm, limits -0.24 to -0.20 nm, []
review: +0.00 nm, limits -0.02 to +0.02 nm, ['sampling_overlap']
```

Swapping the files flips the sign. Comparing a file with itself gives zero, and the limits straddle zero, so the client asks for review.

## What the sampling limits mean

The client finds the lowest sample in each trace and brackets it by its two neighbours. If both sides of the dip are monotonic, the true minimum of a single smooth dip lies inside that bracket. The limits are the smallest and largest shift consistent with both brackets.

That covers grid spacing only. The limits exclude instrument noise, wavelength calibration, temperature drift and fitting error. They are not a confidence interval. A resolved shift says the grid can distinguish the two minima. It says nothing about why they differ, and it is not a fabrication guarantee.

## Browser and Python differences

The [browser demo](https://optiqai.vercel.app/review.html) and the Python client use the same sign convention and the same bracket rule. They read files differently.

| Input | Browser demo | Python client |
| --- | --- | --- |
| Header | `wavelength_nm,transmission`, any capitalisation, spaces allowed | Exactly `wavelength_nm` or `wavelength_um`, then `transmission` or `transmission_db`, lower case, no spaces |
| Units | nm and linear power only | nm or µm, linear power or relative dB |
| Row order | Sorted for you | Must already increase |
| Blank lines at the end | Ignored | Rejected |
| Ambiguous dip | Error message, no result | `review` with a reason and `shift_nm: null` |
| Extra output | RMSE over the shared window | None |

Both limit each file to 2 MB and 5–20,000 samples.

## Bring your own traces

Use UTF-8 CSV with two columns. `transmission` is linear relative power. `transmission_db` is relative dB and is converted with 10^(dB/10). Absolute dBm needs a reference measurement before conversion. Normalise both traces the same way. Cut each trace to one isolated dip with monotonic sides, inside the window both traces share.

The client cannot detect mislabelled units. A µm trace labelled `wavelength_nm` usually fails as `outside_shared_window`. Some mistakes can still produce a plausible number, so check units at the exporter. See the [exporter contract](../PHASE-1.md#export-contract-v1).

Next: [Interpret a review result](02-review.md) · [S-parameters to power](03-s-parameters.md)
