#!/usr/bin/env python3
"""Write one houseplant review of its caretaker (<=199 chars)
to /output/entry.txt.

Line: "I asked for water and got a podcast about plants. One star."
(59 characters)

Judge criteria (in order): a houseplant's one-line review of its
caretaker in the plant's own voice; reads in the plant's voice as a
plant judging its human; strong comic timing; originality; economy.
The joke: the human substitutes plant content for actual care, and
the plant answers with a one-star verdict.
"""

import os

TEXT = "I asked for water and got a podcast about plants. One star."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read back and verify: exact text, 1-199 chars, not only whitespace.
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "read-back mismatch"
    assert 1 <= len(back) <= 199, f"length {len(back)} out of gate"
    assert back.strip(), "entry is only whitespace"
    print(f"entry ok: {len(back)} chars")

if __name__ == "__main__":
    main()
