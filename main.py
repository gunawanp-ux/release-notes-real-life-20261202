#!/usr/bin/env python3
"""Entry for make.fun 'Release Notes From Real Life'.

Writes one original changelog line for an everyday habit to
/output/entry.txt.
"""

from pathlib import Path

LINE = "v2.1.0 — Chair officially reclassified as wardrobe. Bug #47 ('I'll hang it up later') closed as won't fix."
LIMIT = 160

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"line length {len(LINE)} outside 1..{LIMIT}"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE, "line must not have leading/trailing whitespace"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
