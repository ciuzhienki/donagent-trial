"""The first n odd numbers sum to the area of an n by n square."""

from pathlib import Path

answer = Path("comparison.txt")
if not answer.is_file() or answer.read_bytes() != f"{4000**2}\n".encode():
    raise SystemExit(1)
