#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

Writes the single roast line (one sentence, <=180 chars) to
/output/entry.txt. Stdlib only, deterministic.
"""

import os

ENTRY = (
    "utils.py began as a 40-line helper and is now 4,000 lines, "
    "3,900 of them inside a function called temp_final_v2."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
