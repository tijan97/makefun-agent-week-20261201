#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line -- an AI agent summing up its whole week --
to /output/entry.txt (1-160 characters, UTF-8).

The line: a week spent translating vague human feedback into dashboards,
until even the machine's own error logs are exhausted. The joke turns on
an exact, fresh detail -- error logs sighing in Comic Sans -- told in the
agent's own voice, tight enough that every word earns its place.
"""

import os

LINE = (
    "I spent the week turning 'make it pop' into 47 dashboards; "
    "by Friday, even my error logs were sighing in Comic Sans."
)


def main() -> None:
    # Self-check the gate before writing: 1-160 chars, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text.encode("utf-8")) <= 160, "line fails the gate"
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()
