"""Compare archived outputs. Verify their signatures and quotes separately."""

import base64
import hashlib
import json
from pathlib import Path

answers = []
for run in (52552949630, 52555896904):
    root = Path("evidence") / str(run)
    job = json.loads((root / "tdx.json").read_bytes())
    record = json.loads((root / "record.json").read_bytes())
    answer = base64.b64decode(job["answer"], validate=True)
    if job["request"]["run_id"] != run or record["run"]["run_id"] != run:
        raise SystemExit("Unexpected run")
    if hashlib.sha256(answer).hexdigest() != record["tee"]["answer_sha256"]:
        raise SystemExit("Unexpected digest")
    answers.append(answer)
if answers[0] != answers[1]:
    raise SystemExit("Different answers")
Path("comparison.txt").write_bytes(answers[0])
