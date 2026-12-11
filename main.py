#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes exactly one line to /output/entry.txt: the sentence an
Indonesian mom repeats at every single meal, word for word the way
she says it — phone down first, food second.
"""

import os

# The line, written in this session. One sentence, one recurring moment
# (the dinner table), one exact detail only this mom drops every time.
LINE = "Makan dulu, HP-nya taruh \u2014 itu HP bukan lauk, nanti nasinya dingin, Nak!"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
