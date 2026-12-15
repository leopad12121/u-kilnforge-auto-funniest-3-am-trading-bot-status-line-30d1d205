"""Funniest 3 AM Trading Bot Status Line — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = "03:12 status: I averaged down 14 times tonight. The dip has a basement, and I just signed the lease."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
