#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes entry.

Writes one line of patch-note text to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os
import stat

LINE = (
    "v2.0: Daylight saving time deprecated. "
    "The hour taken in March will be returned in November, "
    "minus a handling fee."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Outputs are collected as another user: leave the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
