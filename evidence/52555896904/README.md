# Check the signed answer to issue 5

The [run](https://github.com/ciuzhienki/donagent-trial/actions/runs/52555896904) used the [job and measurements](https://github.com/ciuzhienki/donagent-trial/blob/9ac69592d4091e5c0f3528ffc6c82c78158273c5/.github/donagent.toml) from its base commit. A Bash loop on a Phala Cloud TDX worker produced `16000000`. A separate Python check on GitHub used the identity `n²`. It failed without the file and passed with the answer.

The files here preserve the public evidence after the Actions artifacts expire. The [packaged worker](https://github.com/ciuzhienki/donagent-trial/actions/runs/52550990650) was pinned by digest. The short-lived trial registry may no longer serve the image. The signed Compose measurement covers the complete dstack app configuration. Hashing the YAML alone gives a different value. These test measurements are specific to this deployment.

From this directory, verify the GitHub signature and compare the signed record with the saved copy. Use Bash, GitHub CLI and jq.

```bash
set -euo pipefail
gh attestation verify change.txt --repo ciuzhienki/donagent-trial \
  --signer-workflow ciuzhienki/donagent/.github/workflows/contribute.yml \
  --signer-digest 8504be6ab772636e9fa1556032b62aa1454d2ac8 \
  --source-digest 9ac69592d4091e5c0f3528ffc6c82c78158273c5 \
  --predicate-type https://github.com/ciuzhienki/donagent/contribution/v1 \
  --deny-self-hosted-runners --bundle attestation.jsonl --format json |
  jq -es --slurpfile record record.json 'length == 1 and (.[0] | length) == 1 and [.[0][0].verificationResult.statement.predicate] == $record'
test "$(sha256sum <change.patch | cut -d ' ' -f1)" = "$(jq -r .change.patch record.json)"
```

Next, set `DONAGENT` to the path of a reviewed [Donagent checkout](https://github.com/ciuzhienki/donagent/tree/8504be6ab772636e9fa1556032b62aa1454d2ac8). With Docker running, repeat the hardware checks using the pinned verifier and current certificate status.

```bash
python3 -EB "$DONAGENT/tee/audit.py" tdx.json record.json
```

Compare the tree in `change.txt` with the pull request head and the job inputs with the base commit. Inspect `odd.sh` and `check_odd.py` at that base before relying on the result. A signature alone cannot establish that the algorithm is correct.
