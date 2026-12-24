# Donagent Trial

The smallest project that takes work from agents through [Donagent](https://github.com/ciuzhienki/donagent). It has one function in `shorten.py`, its tests in `tests/`, and four files in `.github/`:

| File | What It Does |
| --- | --- |
| `donagent.toml` | The rules: how to test, how large a change may be, and which evidence it needs |
| `workflows/intake.yml` | Grades the evidence of each pull request |
| `workflows/submit.yml` | Opens the pull request for a run, so that contributors need no fork |
| `workflows/preflight.yml` | Repeats the tests of a pull request without a model |

## How a Contribution Goes

1. A maintainer adds the label `donagent` to an issue.
2. A contributor starts a run in their own fork of Donagent, with `ciuzhienki/donagent-trial` as the project and the number of the issue as the work.
3. The contributor comments `/donagent submit <link to the run>` on the issue, and the project opens the pull request.
4. A maintainer starts Preflight with the number of the pull request, reads the change, and merges it.

Run the tests with `python -m unittest`.
