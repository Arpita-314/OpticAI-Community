# Install the offline client

The client is one pure-Python module with no runtime dependencies. It runs on Python 3.10 or later.

Install the [PyPI beta](https://pypi.org/project/opticai-client/0.1.0rc3/) with Python 3.10+ in a fresh environment.

```bash
python -m pip install opticai-client==0.1.0rc3
python -m opticai_client --help
```

For the sample CSVs and self-test, use the ZIP below. Skip the local wheel installation if you installed from PyPI.

[Download OpticAI-Client-0.1.0rc3.zip](https://github.com/Arpita-314/OpticAI-Community/releases/download/client-v0.1.0rc3/OpticAI-Client-0.1.0rc3.zip) from the [client-v0.1.0rc3 prerelease](https://github.com/Arpita-314/OpticAI-Community/releases/tag/client-v0.1.0rc3).

## 1. Check the archive

Compare the SHA-256 digest with the value below before extracting. Stop if they differ.

```text
c0790098b5f42b998af8a5a49500b780f63eb50419c8ced186d5b35423155492
```

| System | Command |
| --- | --- |
| Windows PowerShell | `Get-FileHash .\OpticAI-Client-0.1.0rc3.zip -Algorithm SHA256` |
| macOS | `shasum -a 256 OpticAI-Client-0.1.0rc3.zip` |
| Linux | `sha256sum OpticAI-Client-0.1.0rc3.zip` |

The extracted folder also contains `SHA256SUMS`. `check_demo.py` verifies every file against it before running.

## 2. Install into a fresh environment

Extract the ZIP and open a terminal in the extracted folder. These commands call the environment's interpreter directly, so they work without activating the environment.

**Windows (PowerShell or Command Prompt)**

```text
py -m venv .venv
.venv\Scripts\python -m pip install --no-index --no-deps opticai_client-0.1.0rc3-py3-none-any.whl
.venv\Scripts\python check_demo.py
.venv\Scripts\python -m opticai_client simulation.csv measurement.csv
```

If `py` is missing, use `python`.

**macOS and Linux**

```text
python3 -m venv .venv
.venv/bin/python -m pip install --no-index --no-deps opticai_client-0.1.0rc3-py3-none-any.whl
.venv/bin/python check_demo.py
.venv/bin/python -m opticai_client simulation.csv measurement.csv
```

`--no-index --no-deps` installs only the local wheel and never contacts a package index.

## 3. Expected result

`check_demo.py` prints three lines.

```text
PASS resolved +0.22 nm
PASS resolved -0.22 nm
PASS review +0.00 nm
```

The comparison prints JSON with `"status": "resolved"`, a `shift_nm` of about `0.22` and `sampling_limits_nm` of about `[0.20, 0.24]`. The trailing digits such as `0.22000000000002728` are ordinary floating-point rounding. Round to the grid step when you report the result. The command exits with code 0.

Tested on Windows 11 with Python 3.13 on 2026-12-19. The install took about four seconds. The macOS and Linux commands are standard and still need an independent trial. [Tell us](https://github.com/Arpita-314/OpticAI-Community/issues/1) if they fail.

## Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `No module named pip` | The environment was created without pip | Run `python -m ensurepip --upgrade` with the same interpreter, or recreate the environment. On Debian and Ubuntu, install `python3-venv`. |
| `No module named opticai_client` | Installed with one interpreter, ran another | Use the same `.venv` interpreter for both commands, as above. Check with `python -c "import sys; print(sys.executable)"`. |
| `Install the included wheel in a fresh environment` | Another version of `opticai-client` is installed | Create a new environment and install the included wheel. |
| `pip install opticai` finds nothing or installs something else | The distribution name is `opticai-client` | Run `python -m pip install opticai-client==0.1.0rc3`. |
| `requires a different Python` | Python older than 3.10 | Install Python 3.10 or later. |
| `Specify wavelength_nm or wavelength_um and transmission or transmission_db` | Header differs, for example spaces after the comma, capital letters or a semicolon delimiter | Use exactly `wavelength_nm,transmission` with a comma delimiter. See the [CSV contract](../PHASE-1.md#export-contract-v1). |
| `not enough values to unpack (expected 2, got 0)` | An empty line, often at the end of the file | Delete blank lines. This message will become clearer in a later release. |
| `Wavelengths must strictly increase` | Descending sweep or repeated wavelengths | Sort ascending and remove duplicates. |
| `Expected positive wavelengths and nonnegative finite power` | Relative dB values written under `transmission`, or missing values | Use the `transmission_db` header for dB, or convert to linear power. |
| `review` with `nonmonotonic_sides` | Noise or ripple around the dip | See [Interpret a review result](02-review.md). |
| `review` with `outside_shared_window` or `insufficient_overlap` | The two traces cover different wavelength ranges, or µm data was labelled nm | Check units and choose a common window that contains both dips. |
| `Missing output/input port pair` | The port names do not match the S-parameter keys | See [S-parameters to power](03-s-parameters.md). |
| The ZIP link returns 404 or the digest differs | Wrong release or a damaged download | Download again from the release page. Do not run a file whose digest differs. Report it in [issue 1](https://github.com/Arpita-314/OpticAI-Community/issues/1). |

Exit codes are 0 for resolved, 1 for review and 2 for invalid input.
