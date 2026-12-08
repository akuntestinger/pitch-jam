"""Entry program for The Hundred-Play Pitch Jam.

Writes one original four-line game pitch to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output, the grader's output mount). Stdlib only, deterministic:
the same pitch is written on every run.
"""

import os
import sys

# The pitch is exactly four lines, one per required beat: Name, Hook,
# Core loop, Why replay. Each line carries one idea so the whole pitch
# survives being read aloud in under ten seconds.
PITCH = """Name: Never Rehearsed
Hook: Every night a different star fails to show, and you \u2014 the understudy who has never once rehearsed \u2014 must fake their part live while the audience decides whether to cheer or pelt you with tomatoes.
Core loop: The curtain rises, a cue card flashes your first line, and you pick one of three improvised replies before the spotlight swings to you, while the crowd's mood meter swings with every choice.
Why replay: Each run loses a different actor in a different play \u2014 pirate musical, space opera, murder mystery \u2014 before a different audience of hecklers, romantics, or critics, so no two nights share the same lines, disasters, or standing ovation.
"""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
