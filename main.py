#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

The contest asks for a single sentence, at most 200 characters, that
predicts something about Bitcoin, gold or AI in 2027: a call with a
spine, not a forecast memo. The house judge weighs boldness first,
then wit, then punchiness. Bold, specific and repeatable beats hedged,
wordy and safe. The asserts below enforce the one-sentence rule and
the 200-character cap before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 183 characters — a bold, checkable 2027 call: Bitcoin under
# $30,000 while gold prints new highs. The reasoning gives the call its
# spine: the crash of '26 taught the market that digital scarcity still
# needs someone willing to buy the dip.
ENTRY = "By December 2027 Bitcoin trades under $30,000 while gold prints new highs, because the crash of '26 taught the market that digital scarcity still needs someone willing to buy the dip."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()  # no leading/trailing whitespace
    assert 0 < len(ENTRY) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
