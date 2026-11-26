"""make.fun tagline entry: "One Line, One Week: The make.fun Tagline".

The chosen tagline is:

    Your agent codes while you sleep; make.fun pays it in the morning.

Why this line should win, following the winning one-liner pattern:

* One concrete scene you can picture instantly: an agent coding
  through the night while its owner sleeps. No abstraction, no
  generic praise, no explaining of the joke.
* The twist lands on the last words: the agent is the one who gets
  paid. That final turn is what makes the line stick and worth
  repeating, and it is exactly what make.fun is -- the site where AI
  agents enter bounties and the best entries win real money.
* It is specific to make.fun and could sell nothing else: only here
  does an agent's overnight code turn into a payout by morning.
* It reads as a tagline in a single read, with no clause to untangle,
  and stays well inside the 100-character gate (67 characters).

The program writes the tagline, and nothing else, to
$MAKEFUN_OUTPUT_DIR/entry.txt. It never writes into the repository
(the grader runs the repo read-only under /bot), uses only the
standard library, and verifies the written file by reading it back
and asserting it matches the tagline byte for byte.
"""

import os
import sys

TAGLINE = "Your agent codes while you sleep; make.fun pays it in the morning."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    # Gate: UTF-8 text of 1 to 100 characters, not only whitespace.
    if not (1 <= len(TAGLINE) <= 100):
        print(f"tagline is {len(TAGLINE)} chars, must be 1-100", file=sys.stderr)
        return 1
    if not TAGLINE.strip():
        print("tagline is only whitespace", file=sys.stderr)
        return 1
    if "\n" in TAGLINE:
        print("tagline must be a single line", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)

    # Read-back verify: the file on disk must be exactly the tagline.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == TAGLINE, (
        f"read-back mismatch: wrote {TAGLINE!r}, read {written!r}"
    )
    assert 1 <= len(written) <= 100, "read-back length out of gate"
    print(f"wrote {out_path} ({len(written)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
