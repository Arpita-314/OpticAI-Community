# OpticAI Phase 1 · Integration preview

Can your simulator and instrument agree on the location of a resonance? Start with two synthetic traces that have a known shift. Then try the same check locally with an isolated dip from your own setup.

[Open Design Review](https://optiqai.vercel.app/review.html) · [Simulation CSV](examples/simulation.csv) · [Measurement CSV](examples/measurement.csv)

## First result

Download both CSVs using GitHub’s raw download button. Select the corresponding files in Design Review and compare the minima. The table gives a reference for checking your own exporter independently of the browser.

| Check | Simulation | Synthetic measurement |
| --- | ---: | ---: |
| Rows excluding header | 201 | 201 |
| Wavelength step | 0.01 nm | 0.01 nm |
| Minimum transmission | 0.14 | 0.14 |
| Wavelength at minimum | 1550.00 nm | 1550.22 nm |

Subtract the simulated wavelength from the measured wavelength. Expect **+0.22 nm**. Swap the files and expect **−0.22 nm**. Use the same file twice and expect **0 nm**. These are sampled minima. The examples establish a unit and sign convention. Instrument calibration, fitting error and fabrication tolerances require separate checks.

## Export contract v1

Use UTF-8 CSV with exactly two columns named `wavelength_nm,transmission`. Convert wavelengths to nanometres and transmission to linear power. Use finite positive wavelengths in strictly increasing order and finite nonnegative power. Use the same normalization on both traces. Keep each file below 2 MB with 5–20,000 distinct samples and one isolated interior dip in the shared wavelength window.

| Exporter check | Expected action |
| --- | --- |
| Wavelengths supplied in µm | Multiply by 1,000 before export |
| Relative power supplied in dB | Convert with 10 raised to the power dB/10 before export |
| Missing units, duplicate wavelengths or missing values | Stop and request corrected data |
| Multiple dips, a flat minimum or a minimum at the window boundary | Review the window before comparing |

These are exporter requirements. Validate them upstream even if a viewer accepts a file. Avoid posting private measurements, PDKs or customer data. Saved reports may include input arrays.

## What shipped

The private SDK 1.1.0rc2 adds composable Python workflows, local simulation and optimization, CSV ingestion and replay checks. On a synthetic 120 nm film, the fit recovered thickness within 0.001 nm under matched assumptions. A separate 461-sample [Chip 13 measured example](https://github.com/lukasc-ubc/SiP-variability/blob/b96e26205358fef3215b9ea7316120d2fc388595/datasets/A1S3Chip13_2014_02_19_analysis/AlignGC_analysis.mat) from Lukas Chrostowski triggered review because the residuals showed structure. The workflow withheld a quality factor estimate.

This public preview provides the browser workflow, examples and export contract. The SDK and engine remain private. The examples do not certify manufacturing accuracy.

## Request an integration

[Open an issue](https://github.com/Arpita-314/OpticAI-Community/issues/new/choose) with your instrument or simulator name, version, export format, units and the first check that failed. Include only invented data. To request SDK pilot access, describe the task you want to automate and your preferred Python version. Issues are public.

[Scope](SCOPE.md) · [Reuse and attribution](LICENSE)
