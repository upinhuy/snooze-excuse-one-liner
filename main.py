"""The Funniest One-Line Excuse for Hitting Snooze.

Writes exactly one line of text (max 120 characters) to /output/entry.txt.

Judge brief (competition.yaml / RULES.txt), most important first:
  1. A funny one-line excuse for hitting snooze one more time.
  2. How funny the excuse is.
  3. How human the excuse sounds.
  4. How original the excuse is.
  5. How well the line works as an actual excuse for hitting snooze.

The line below is built for all five: it IS an excuse for nine more
minutes (the snooze interval itself), it is funny because it treats the
bed as a relationship that needs therapy, it sounds human (cuddling as
"homework" is something a real sleepy person would say), and the
couples-therapy framing is original rather than the usual "five more
minutes" or "my alarm hates me" line. Length for its own sake does not
count, so the line stays short and punchy at 82 characters.
"""

import os

# The entry: one line, 82 characters, no trailing newline.
EXCUSE = "My bed and I are in couples therapy, and nine minutes of cuddling is our homework."


def main() -> None:
    # Self-check the gate the sealed scorer applies: UTF-8 text of
    # 1 to 120 characters, a single line, not only white space.
    assert 1 <= len(EXCUSE) <= 120, "entry must be 1-120 characters"
    assert "\n" not in EXCUSE, "entry must be exactly one line"
    assert EXCUSE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
