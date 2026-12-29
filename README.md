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

## One That Really Happened

[Issue 1](https://github.com/ciuzhienki/donagent-trial/issues/1) became [pull request 2](https://github.com/ciuzhienki/donagent-trial/pull/2) in [this run](https://github.com/ciuzhienki/donagent/actions/runs/51581637054), which used 19,231 tokens. The comment on the pull request has the signed evidence, and says whether the new tests fail without the fix.

Run the tests with `python -m unittest`.

## A Compute Contribution

[Issue 3](https://github.com/ciuzhienki/donagent-trial/issues/3) asked for a sum of squares. A Phala Cloud worker ran `squares.sh` inside a dstack TDX machine. GitHub checked the hardware evidence and ran `check_squares.py` with and without the answer. [Submit](https://github.com/ciuzhienki/donagent-trial/actions/runs/52543809763) opened [pull request 4](https://github.com/ciuzhienki/donagent-trial/pull/4). You can [check the saved evidence](evidence/52542754187/) without renting another machine.

The trial ended at the signed pull request. We removed the temporary workflows, admission key and worker. The job definition remains so reviewers can check the record. Use your own approved measurements for a new deployment.
