"""Check the exact answer independently of the loop used by the worker."""

from pathlib import Path

n = 12_345
expected = n * (n + 1) * (2 * n + 1) // 6
answer = Path("squares.txt")
if not answer.is_file() or answer.read_bytes() != f"{expected}\n".encode():
    raise SystemExit(1)
