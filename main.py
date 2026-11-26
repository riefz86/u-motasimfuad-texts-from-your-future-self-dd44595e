#!/usr/bin/env python3
"""Texts From Your Future Self - make.fun entry.

Writes one funny text message from the writer's future self to
/output/entry.txt. Deterministic: the same text on every run.
"""

import os

TEXT = (
    "Hey, it's you from 2046. Good news: your sourdough starter "
    "survived. Bad news: it hired a lawyer and now it owns the "
    "kitchen. Stop feeding it at 2am."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
