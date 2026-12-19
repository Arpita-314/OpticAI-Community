# OpticAI guides

Pick the task you have. Every example uses invented data and runs with the offline client alone.

| I want to | Go to |
| --- | --- |
| Install the offline client on Windows, macOS or Linux | [Install](install.md) |
| Compare two CSV spectra and get a signed shift | [Compare spectra](01-signed-shift.md) |
| Try it without installing anything | [Browser demo](https://optiqai.vercel.app/review.html) |
| Export from my simulator or instrument in the right format | [Exporter contract](../PHASE-1.md#export-contract-v1) · [S-parameters to power](03-s-parameters.md) |
| Understand a `review` result or a withheld shift | [Interpret a review result](02-review.md) |
| Check my FDTD or solver setup against exact answers | [Planar reference cases](../reference/README.md) |
| Fix an install or file error | [Troubleshooting](install.md#troubleshooting) |
| Ask for a new file format or integration | [Request an integration](https://github.com/Arpita-314/OpticAI-Community/issues/new?template=integration.md) |
| Report a bug | [Report a problem](https://github.com/Arpita-314/OpticAI-Community/issues/new?template=bug.md) |
| Tell us how the five-minute test went | [Beta thread](https://github.com/Arpita-314/OpticAI-Community/issues/1) |
| Check what I may reuse | [Client license](#licenses) · [Community materials](../LICENSE) · [Scope and data handling](../SCOPE.md) |
| Contribute | [Contributing](../CONTRIBUTING.md) |

## What is public and what is not

| Part | Where | License |
| --- | --- | --- |
| Offline Python client `opticai_client` | ZIP on [GitHub Releases](https://github.com/Arpita-314/OpticAI-Community/releases/tag/client-v0.1.0rc3) | Apache-2.0, in the ZIP's LICENSE and NOTICE |
| Browser demo | [optiqai.vercel.app](https://optiqai.vercel.app/review.html) | No software license granted |
| Guides, examples and demo media in this repository | Here | See [LICENSE](../LICENSE) for which files are covered |
| Scientific engine, SDK and layout tools | Private | Not distributed |

## Licenses

The client code inside the ZIP is Apache-2.0. Its LICENSE and NOTICE files travel with the wheel. The community repository's [LICENSE](../LICENSE) lists which documents and examples are CC BY 4.0. Files not listed there are not covered by that grant. Ask in an issue if you need to reuse one.

The checks in [tests/test_guides.py](../tests/test_guides.py) run every example on this page set against the released client. They compare the printed output with what the guides show.
