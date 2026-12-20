# OpticAI

**Compare simulated and measured optical spectra offline with Python.** Give OpticAI two transmission CSVs, one simulated and one measured. It reports how far the resonance dip moved, with the sign, and whether the wavelength grid can actually resolve that shift. It runs on the standard library alone, with no account or network.

![Synthetic ring example showing a measured dip 0.22 nm above the simulated dip](images/review.png)

**[Try it in your browser](https://optiqai.vercel.app/review.html)**, with nothing to install · **[Download the offline client](https://github.com/Arpita-314/OpticAI-Community/releases/tag/client-v0.1.0rc3)**, developer beta 0.1.0rc3, Python 3.10+ · **[Tell us where it broke](https://github.com/Arpita-314/OpticAI-Community/issues/1)**

## Five-minute quickstart

Install the [PyPI beta](https://pypi.org/project/opticai-client/0.1.0rc3/) with Python 3.10+ in a fresh environment.

```bash
python -m pip install opticai-client==0.1.0rc3
python -m opticai_client --help
```

For the sample CSVs and self-test, use the ZIP below. Skip the local wheel installation if you installed from PyPI.

Extract [OpticAI-Client-0.1.0rc3.zip](https://github.com/Arpita-314/OpticAI-Community/releases/download/client-v0.1.0rc3/OpticAI-Client-0.1.0rc3.zip), open a terminal in the extracted folder and run these commands in a fresh Python environment. On Windows use `py` if `python` is not found. Per-platform steps are in the [install guide](guides/install.md).

```bash
python -m pip install --no-index --no-deps opticai_client-0.1.0rc3-py3-none-any.whl
python check_demo.py
python -m opticai_client simulation.csv measurement.csv
```

Expect a **+0.22 nm** shift with sampling limits of **+0.20 to +0.24 nm** and exit code 0. Swap the files and the sign flips. Compare a file with itself and you get 0 nm with `review`, because the limits straddle zero. Exit codes are 0 resolved, 1 review and 2 invalid input.

```python
from opticai_client import compare_csv
result = compare_csv("simulation.csv", "measurement.csv")
print(result["status"], result["shift_nm"], result["reasons"])
```

Both files are synthetic. Sampling limits cover grid spacing only. They exclude calibration, noise and drift, and they are no fabrication guarantee. The standalone client uses Apache-2.0. See the included LICENSE and NOTICE. The scientific engine is private.

Archive SHA-256 `c0790098b5f42b998af8a5a49500b780f63eb50419c8ced186d5b35423155492`

**Guides** · [Install](guides/install.md) · [Compare spectra](guides/01-signed-shift.md) · [Interpret a review](guides/02-review.md) · [S-parameters to power](guides/03-s-parameters.md) · [All tasks](guides/README.md) · [Contributing](CONTRIBUTING.md)

**[Phase 1 integration preview](PHASE-1.md)** · Check your CSV exporter against a known +0.22 nm resonance shift and request an integration.

**Sketch a ring resonator. Export the Python. Check a coating before you fabricate.**

[**Open Design Builder**](https://optiqai.vercel.app/build.html) · [Explore spectra](https://optiqai.vercel.app/index.html) · [Check a coating](https://optiqai.vercel.app/preflight.html) · [Compare measurements](https://optiqai.vercel.app/review.html)

No account required. Try a design in your browser, inspect the proposed changes, then download your parameters or a Python script.

![OpticAI walkthrough showing a ring edit, Python export, coating preflight and synthetic spectrum comparison](images/demo.gif)

## Five designs to try

**[Try the 91 nm coating](https://optiqai.vercel.app/build.html#film-91)**. Review the proposed changes, click **Apply changes**, then **Run preflight**. Look for zero cases over the limit. Now try [110 nm](https://optiqai.vercel.app/build.html#film-110) with a wider thickness tolerance and compare the results.

Choose any design below to open its preview. For rings, apply the changes and download Python. The JSON links contain the complete input parameters. The abbreviated commands assume a fresh page with the template defaults.

| Design | Command | What to check |
| --- | --- | --- |
| [Ring A](https://optiqai.vercel.app/build.html#ring-12) · [JSON](examples/ring-12.json) | `radius 12 um, gap 220 nm and width 480 nm` | 220 nm bus gap |
| [Ring B](https://optiqai.vercel.app/build.html#ring-20) · [JSON](examples/ring-20.json) | `radius 20 um, gap 300 nm and width 500 nm` | 500 nm bus width |
| [Ring C](https://optiqai.vercel.app/build.html#ring-15) · [JSON](examples/ring-15.json) | `radius 15 um, gap 160 nm and width 450 nm` | 160 nm bus gap |
| [Film A](https://optiqai.vercel.app/build.html#film-91) · [JSON](examples/film-91.json) | `thickness 91 nm, variation 3 nm and limit 1%` | 0 of 27 over limit, worst 0.456% |
| [Film B](https://optiqai.vercel.app/build.html#film-110) · [JSON](examples/film-110.json) | `thickness 110 nm, variation 8 nm and limit 1%` | 27 of 27 over limit, worst 5.204% |

**Rings.** Download Python. In a fresh Python 3.12 environment install `gdsfactory==9.51.0` and run `python ring.py` in an empty directory for each example. Open ring.gds in KLayout. We checked the bus width, gap and ring bounding width of all three files. The browser schematic exaggerates the gap. These are generic PDK layouts without optical performance predictions or foundry qualification.

**Films.** Select **Run preflight** in the browser. The examples use air, a constant film index of 1.50 ± 0.02, a substrate index of 2.25 and normal incidence over 520–580 nm. The grid counts describe sampled cases, not manufacturing yield. The optional film Python export requires the separately distributed SDK.

## How far did your measured resonance move?

[Open Design Review](https://optiqai.vercel.app/review.html) to compare a simulated dip with a measured one.

## Try it in under a minute

1. Open Design Review. The synthetic example runs automatically.
2. To reproduce it from files, download [simulation.csv](examples/simulation.csv) and [measurement.csv](examples/measurement.csv) using the raw download button on GitHub.
3. Choose the files under Simulation and Measurement. Look for **+0.22 nm**, with sampling limits of **+0.20 to +0.24 nm**.
4. Save the text summary or export JSON with both input traces.

## Bring your own data

Use two CSV files with header `wavelength_nm,transmission`. Each needs 5–20,000 distinct positive wavelengths and nonnegative transmission values in the same linear power scale. Limit each file to 2 MB. Isolate a single dip with monotonic sides. Both minima must be inside the overlapping wavelength range.

The example is synthetic. Sampling limits exclude instrument bias and noise. A shift alone cannot identify its physical cause. Use this research preview for exploration. Verify results independently before fabrication.

## Help shape OpticAI

**[Share your first-run experience](https://github.com/Arpita-314/OpticAI-Community/issues/new?template=first-run.md)**. Could you get a useful result in five minutes without help? Tell us which step worked or where you stopped. Feedback is optional and public.

[Report a problem](https://github.com/Arpita-314/OpticAI-Community/issues/new/choose) or request an instrument format. Use synthetic examples only. Keep lab data, customer information and foundry files private.

This repository contains public documentation, examples and feedback channels. It does not distribute the OpticAI application, engine or SDK. See [scope and data handling](SCOPE.md).

## Reusing these materials

Original public community materials newly licensed from the MITNC adoption commit onward are provided under [MITNC-1.0](LICENSE), an MIT-style license excluding Anthropic and its affiliates. The license does not apply to the private engine or separately licensed client software (the offline client remains Apache-2.0). Earlier versions keep their previously granted CC BY 4.0 or other applicable rights; third-party contributions keep their own terms. See [LICENSE](LICENSE) for full scope and conditions.
