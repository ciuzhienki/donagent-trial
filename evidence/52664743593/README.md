# Verify the comparison of both public answers

The [GitHub runner](https://github.com/ciuzhienki/donagent/actions/runs/52664743593) compared the archived decimal answers for [issue 9](https://github.com/ciuzhienki/donagent-trial/issues/9). The [program](https://github.com/ciuzhienki/donagent-trial/blob/2d7719b9625de57ffbc66ecf2405f55b6efc4ba9/compare.py) matched the bytes against each recorded answer digest. The independent check used the square of 4,000. To check the original hardware evidence, follow [the first run](../52552949630) and [the second run](../52555896904) separately.

Use Bash, GitHub CLI and jq in this directory.

```bash
set -euo pipefail
gh attestation verify change.txt --repo ciuzhienki/donagent \
  --signer-workflow ciuzhienki/donagent/.github/workflows/contribute.yml \
  --signer-digest 8b60e35ae32573151cc7d62484af54e674739b68 \
  --source-digest 47082a8d9b31f2ebac1acfe4bc573bc90d4c8c6d \
  --predicate-type https://github.com/ciuzhienki/donagent/contribution/v1 \
  --deny-self-hosted-runners --bundle attestation.jsonl --format json |
  jq -e --slurpfile record record.json '
    any(.[] | .verificationResult;
      .signature.certificate.runInvocationURI == "https://github.com/ciuzhienki/donagent/actions/runs/52664743593/attempts/1" and
      .statement.predicate == $record[0])'
test "$(sha256sum <change.patch | cut -d ' ' -f1)" = "$(jq -r .change.patch record.json)"
```

## Check the independent review

The review came from [a separate run](https://github.com/ciuzhienki/donagent/actions/runs/52665461762). It covered the base and head of [pull request 12](https://github.com/ciuzhienki/donagent-trial/pull/12) and the SHA-256 digest of the GitHub compare diff. Check the subject, policy at the base commit, and review separately from the contribution.

```bash
set -euo pipefail
gh attestation verify review.txt --repo ciuzhienki/donagent \
  --signer-workflow ciuzhienki/donagent/.github/workflows/certify.yml \
  --signer-digest 8b60e35ae32573151cc7d62484af54e674739b68 \
  --predicate-type https://github.com/ciuzhienki/donagent/review/v1 \
  --deny-self-hosted-runners --bundle review.jsonl --format json |
  jq -e --slurpfile subject review.txt '
    any(.[] | .verificationResult;
      .signature.certificate.runInvocationURI == "https://github.com/ciuzhienki/donagent/actions/runs/52665461762/attempts/1" and
      (.statement.predicate | .clean == true and .effort == "high" and
       .provider == "claude-subscription" and .model == "claude-opus-5-6" and
       {repository,number,base,head,patch} == $subject[0]))'
test "$(sha256sum <review.patch | cut -d ' ' -f1)" = "$(jq -r .patch review.txt)"
```

The two patch files represent the same change. GitHub's compare diff abbreviates blob IDs. The original contribution patch uses full IDs.

The [Merge workflow](https://github.com/ciuzhienki/donagent-trial/actions/runs/52665814917) rechecked the evidence and merged [PR 12](https://github.com/ciuzhienki/donagent-trial/pull/12) with a squash commit. The [trial policy](https://github.com/ciuzhienki/donagent-trial/blob/2d7719b9625de57ffbc66ecf2405f55b6efc4ba9/.github/donagent.toml) applied to this run. The trial merge workflow was removed after the test.

```bash
test "$(git rev-parse 486d15e96b76975c05a0090f5126a3f1716a4dc8^{tree})" = "$(jq -r .change.tree record.json)"
```
