"""Fourth Opening: Rent for the Raccoon.

Canonical fridge scene (Lesson 53): family fridge judging the 2 AM fourth
opening, shredded cheese eaten by the handful, a whispered denial, and the
raccoon-with-a-mortgage closer -- ending on an action (charging rent), not
a summary. Delivery rule (Lesson 41): print is not delivery; this program
must write $OUTPUT_DIR/entry.txt (default /output) and assert the
1-139 character gate before writing.
"""

import os

LINE = (
    "2 AM, fourth opening: you ate shredded cheese by the handful, "
    "whispered 'just looking,' so I charged the raccoon with a mortgage rent."
)


def main():
    # Robustness: ASCII-only (byte count == char count), no stray padding,
    # single line -- so the 1-139 gate measures exactly what is judged.
    assert LINE == LINE.strip(), "LINE must not have leading/trailing space"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be one line"
    assert LINE.isascii(), "LINE must be ASCII so bytes equal chars"
    assert 1 <= len(LINE) <= 139, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
