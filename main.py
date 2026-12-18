"""Entry: the worst advice ever actually followed.

One line, at most 140 characters, written to entry.txt
in the output directory. The advice and the cost in a
single breath: he winged it into his own apology slide.
"""
import os

# Revised after counting: 101 characters, inside the cap.
# Second pass: the double 'wing' carries the whole joke.
TEXT = (
    "I followed 'just wing the presentation' and winged it "
    "straight into reading my own apology slide."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 140, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
