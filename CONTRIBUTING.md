# Contributing

This repository holds public guides, invented example data and feedback channels for OpticAI. The client source is developed elsewhere and released here as a ZIP. There is no public source-development workflow yet.

## Welcome here

- **Bug reports** for the offline client or the browser demo. Use the [bug template](https://github.com/Arpita-314/OpticAI-Community/issues/new?template=bug.md).
- **Integration and format requests.** Name the simulator or instrument, its version, the export format and units, and the first check that failed. Use the [integration template](https://github.com/Arpita-314/OpticAI-Community/issues/new?template=integration.md).
- **Documentation fixes**, such as typos, broken links or unclear steps, as pull requests to `guides/` or the Markdown files at the root.
- **Worked examples** with invented data that run on the released client alone.

## Rules for every issue and pull request

- Use invented data only. Never post lab measurements, PDKs, customer names, private links, credentials or screenshots of private designs. Issues are public and indexed.
- A pull request that adds or changes a runnable example must keep `python -m unittest discover -s tests` passing with the released client installed. Put the code in a `python` block and its exact output in the `text` block that follows.
- New files are not automatically covered by the CC BY 4.0 grant in [LICENSE](LICENSE). The maintainer decides coverage before merging.
- By contributing you confirm the material is your own work or that you have the right to submit it.

## Run the checks

```text
python -m pip install --no-index --no-deps opticai_client-0.1.0rc3-py3-none-any.whl
python -m unittest discover -s tests -v
```

Run the first command in the extracted release folder and the second from the root of this repository, using the same environment.
