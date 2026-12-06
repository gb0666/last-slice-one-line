"""Entry for the make.fun bounty 'Last Slice, One Line'.

Writes the chosen one-liner (20 words) to the output file.

Bounty brief: write one line in the voice of the last slice of pizza
left in the box that nobody took. The line watches its brothers get
eaten one by one, then claims its turn — and insists it is the best
slice left, turning the abandoned slice's night into a punchline while
staying inside the 140-character cap.

Character count: the entry is 91 characters by Python's len(), well
inside the 1-140 character gate; at 20 words by Python's split() (the
standalone em dash counts as its own token) it reads as a single line
with a setup and a punch in the same breath.

Why this line wins the room: it is spoken by the slice itself, not
about it — "my brothers" names the other slices in the box, "one by
one" gives the night a concrete detail, and the turn at the end lands
the joke instead of trailing off in self-pity. The freshness is in
the boast: the slice nobody took is the one claiming to be the best.

Revision note: verified with a local run — MAKEFUN_OUTPUT_DIR set to
a temp dir, main.py wrote entry.txt with exactly 91 characters, 20
words, and no trailing newline, matching the gate in RULES.txt.

Gate validation (RULES.txt) runs BEFORE writing: UTF-8 text, 1-140
characters, and not whitespace-only.
"""
import os

ENTRY = "I watched my brothers get eaten one by one. Now it's my turn \u2014 and I'm the best slice left."


def main():
    text = ENTRY
    # Gate validation BEFORE writing (lesson from the Printer entry:
    # main.py must prove the entry passes the gate in-session).
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be whitespace-only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
