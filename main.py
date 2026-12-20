"""One-line excuse for calling in sick.

The joke: the narrator is not even claiming to be ill. Their alarm clock
has unionized overnight and refuses to let anyone out of bed until the
blanket's demands are negotiated, which turns a lazy morning into a
full-blown labor dispute the boss is somehow expected to respect.
Revision pass: tightened the setup so the punchline lands on the
negotiation, and confirmed the line stays a single sentence under
the 200-character cap.
"""

import os

LINE = (
    "Can't come in today — my alarm clock unionized overnight, and it "
    "won't let me out of bed until I negotiate with my blanket."
)

assert "\n" not in LINE, "entry must be a single line"
assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
