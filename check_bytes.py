from pathlib import Path

expected = Path("shorten.py").stat().st_size
answer = Path("bytes.txt")
if not answer.is_file() or answer.read_bytes() != f"{expected}\n".encode():
    raise SystemExit(1)
