#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers.

Writes a single one-line fortune cookie message for a software engineer
to $MAKEFUN_OUTPUT_DIR/entry.txt (falls back to /output/entry.txt).
Pure Python standard library only.
"""

import os

FORTUNE = (
    "Your pull request will be approved in minutes. "
    "Nobody read a word of it, but everyone loved the emoji."
)


def main() -> None:
    # Gate: the fortune must be a single line of 1-120 characters,
    # not only white space, as UTF-8 text.
    assert 1 <= len(FORTUNE) <= 120, "fortune must be 1-120 characters"
    assert "\n" not in FORTUNE and "\r" not in FORTUNE, "fortune must be one line"
    assert FORTUNE.strip(), "fortune must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = FORTUNE.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    # Guarantee world-readable output regardless of the caller's umask
    # (a default umask of 027 would otherwise leave the file 0640).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
