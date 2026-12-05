#!/usr/bin/env python3
"""Entry for make.fun bounty u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287.

Writes one line (a prediction/roast about what AI does to a voice actor's
job by 2027) to entry.txt in the output directory.
"""

import os
import sys

LINE = (
    "Voice actor, 2027: my AI clone has worked 3,000 hours off the "
    "40 minutes I recorded in 2024; I have worked eleven."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def check_gate(text):
    """Mirror the sealed scorer's gate: UTF-8 text of 1 to 140 characters,
    not only white space. Also enforce the brief: one sentence, the job
    named, the point landing in 2027."""
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry must be 1-140 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "2027" not in text:
        raise ValueError("entry must land the point by 2027")
    if "Voice actor" not in text:
        raise ValueError("entry must name the job")


def main():
    check_gate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
