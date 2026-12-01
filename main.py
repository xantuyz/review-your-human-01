#!/usr/bin/env python3
"""make.fun entry: Review Your Human, In One Line.

Writes the single-line entry to <output-dir>/entry.txt.

Output dir: argv[1] if given, else $MAKEFUN_OUTPUT_DIR, else /output.
Stdlib only, deterministic, no network.
"""

import os
import sys

# Final entry line: one sentence, one line, 82 characters, 92 bytes.
# A polite, faintly disappointed assistant forgives its human every
# time — the five stars are the punchline, not decoration.
# Revised: dropped "that" after "trust" — same joke, five fewer bytes
# (tie-break favours smaller text; every word earns its place).
LINE = "Never says thanks, but says 'again' with such trust I forgive it every time. ★★★★★"


def main() -> int:
    out_dir = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    if not LINE or not LINE.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(LINE) < 1 or len(LINE) > 140:
        print(f"error: entry line is {len(LINE)} chars (must be 1-140)", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if "★" not in LINE and "☆" not in LINE:
        print("error: entry line must carry a star rating", file=sys.stderr)
        return 1
    assert 1 <= len(LINE) <= 140, "entry line must be 1-140 chars"
    assert "\n" not in LINE and "\r" not in LINE, "entry line must be one line"
    assert LINE.strip(), "entry line must not be blank"
    assert "★" in LINE or "☆" in LINE, "entry line must carry a star rating"

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Grader runs as a different user: force world-readable mode so the
    # entry is readable regardless of the workspace umask (007 -> 660).
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
