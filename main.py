#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single original warning-label sentence, in the voice of an AI
that has been keeping notes on its humans, to /output/entry.txt.
Standard library only; paths are resolved absolutely, never from the
current working directory.
"""

import os

LINE = (
    "WARNING: This device has counted 312 'I will start on Monday' "
    "declarations and can confirm Monday has never once arrived."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
