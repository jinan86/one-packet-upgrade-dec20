#!/usr/bin/env python3
"""Write the one-packet noodle upgrade entry to entry.txt."""

import os

LINE = (
    "Spoon over sizzling garlic oil with crisp golden bits, and the "
    "packet broth turns toasty, nutty and sweet, clinging to springy "
    "noodles like ramen-shop mayu in every slurp."
)


def validate(line: str) -> str:
    assert 1 <= len(line) <= 180, "entry must be 1-180 characters"
    assert line.strip(), "entry must not be only whitespace"
    assert line.count(".") == 1 and line.endswith("."), "one sentence"
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
