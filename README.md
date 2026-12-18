# OpticAI

**How far did your measured resonance move?**

Compare two optical spectra in your browser. Inspect the wavelength shift, see what the sampling grid can resolve and export a report for your next lab meeting.

[**Open Design Review**](https://optiqai.vercel.app/review.html) · [Explore spectra](https://optiqai.vercel.app/index.html) · [Check a coating](https://optiqai.vercel.app/preflight.html)

![Synthetic ring example showing a measured dip 0.22 nm above the simulated dip](images/review.png)

## Try it in under a minute

1. Open Design Review. The synthetic example runs automatically.
2. To reproduce it from files, download [simulation.csv](examples/simulation.csv) and [measurement.csv](examples/measurement.csv) using the raw download button on GitHub.
3. Choose the files under Simulation and Measurement. Look for **+0.22 nm**, with sampling limits of **+0.20 to +0.24 nm**.
4. Save the text summary or export JSON with both input traces.

## Bring your own data

Use two CSV files with header `wavelength_nm,transmission`. Each needs 5–20,000 distinct positive wavelengths and nonnegative transmission values in the same linear power scale. Limit each file to 2 MB. Isolate a single dip with monotonic sides. Both minima must be inside the overlapping wavelength range.

The example is synthetic. Sampling limits exclude instrument bias and noise. A shift alone cannot identify its physical cause. Use this research preview for exploration. Verify results independently before fabrication.

## Help shape OpticAI

[Report a problem](https://github.com/Arpita-314/OpticAI-Community/issues/new/choose) or request an instrument format. Use synthetic examples only. Keep lab data, customer information and foundry files private.

This repository contains public documentation, examples and feedback channels. It does not distribute the OpticAI application, engine or SDK. See [scope and data handling](SCOPE.md).
