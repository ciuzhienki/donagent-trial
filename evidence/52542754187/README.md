# Check the signed answer to issue 3

The [run](https://github.com/ciuzhienki/donagent-trial/actions/runs/52542754187) used the [job and measurements](https://github.com/ciuzhienki/donagent-trial/blob/44bcd814ff1eaee1fe6ba390796e347c9137f933/.github/donagent.toml) from its base commit. A Bash loop on a Phala Cloud TDX worker produced `627198189445`. A separate Python check on GitHub used the identity `n(n+1)(2n+1)/6`. It failed without the file and passed with the answer.

The files here preserve the public evidence after the Actions artifacts expire. The test Compose file bundles a Bash worker. The signed Compose measurement covers the complete dstack app configuration. Hashing the YAML alone gives a different value. These test measurements are specific to this deployment.

From this directory, verify the GitHub signature and compare the signed record with the saved copy. Use Bash, GitHub CLI and jq.

```bash
set -euo pipefail
gh attestation verify change.txt --repo ciuzhienki/donagent-trial \
  --signer-workflow ciuzhienki/donagent/.github/workflows/contribute.yml \
  --signer-digest 0116d17cc7435f4ed25e6fd8451dcfd86a73f0b5 \
  --source-digest 44bcd814ff1eaee1fe6ba390796e347c9137f933 \
  --predicate-type https://github.com/ciuzhienki/donagent/contribution/v1 \
  --deny-self-hosted-runners --bundle attestation.jsonl --format json |
  jq -es --slurpfile record record.json 'length == 1 and (.[0] | length) == 1 and [.[0][0].verificationResult.statement.predicate] == $record'
test "$(sha256sum <change.patch | cut -d ' ' -f1)" = "$(jq -r .change.patch record.json)"
```

Next, set `DONAGENT` to the path of a reviewed [Donagent checkout](https://github.com/ciuzhienki/donagent/tree/0116d17cc7435f4ed25e6fd8451dcfd86a73f0b5). With Docker running, repeat the hardware checks using the pinned verifier and current certificate status.

```bash
python3 -EB "$DONAGENT/tee/audit.py" tdx.json record.json
```

Compare the tree in `change.txt` with the pull request head and the job inputs with the base commit. Inspect `squares.sh` and `check_squares.py` at that base before relying on the result. A signature alone cannot establish that the algorithm is correct.
