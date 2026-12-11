"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence: an exact BTC/USD close call for tomorrow plus the
single catalyst behind it. Deterministic, standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "BTC closes tomorrow, Dec 12, at $44,850, down hard as $600 million "
    "in spot ETF outflows smashes the $46,000 support floor."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = Path(output_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
