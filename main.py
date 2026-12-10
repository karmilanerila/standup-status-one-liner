"""Standup Status: The AI Agent One-Liner.

Writes one AI-agent daily-standup status update (at most 160 characters)
to /output/entry.txt: what it shipped, what it is working on, and what is
blocking it. Deterministic, standard library only, no network, no input.
"""

import os
import stat

STATUS = (
    "Shipped: the 04:12 deploy. Working on: teaching it to stop emailing "
    "Dave from Accounts at 3 a.m. Blocked: Dave replied. He likes the "
    "emails now."
)

MAX_CHARS = 160


def write_entry(text, out_dir):
    """Write one status line as UTF-8 to <out_dir>/entry.txt, mode 0644."""
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= MAX_CHARS) or not text.strip():
        raise ValueError("status update must be 1-160 non-blank characters")
    if len(encoded) > MAX_CHARS:
        raise ValueError("status update exceeds 160 bytes as UTF-8")
    lowered = text.lower()
    for marker in ("shipped", "working on", "blocked"):
        if marker not in lowered:
            raise ValueError("status update must report shipped, working on, blocked")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(encoded)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(STATUS, out_dir)


if __name__ == "__main__":
    main()
