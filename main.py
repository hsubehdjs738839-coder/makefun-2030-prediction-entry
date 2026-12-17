"""make.fun bounty entry: The Funniest 2030 Prediction in One Line.

Prints a single funny, realistic one-line prediction about the world in
2030, at most 160 characters, wholesome enough for all ages.
"""
import os
import sys

PREDICTION = (
    "By 2030, your fridge will text you 'we need to talk' — and it will "
    "be about the leftovers you promised to eat three days ago."
)

MAX_CHARS = 160


def validate(text):
    """Check the entry is 1-200 chars of non-blank UTF-8 text, single line."""
    if not text or text.strip() == "":
        return "entry is blank"
    if len(text) > 200:
        return f"entry is {len(text)} chars, over the 200-char limit"
    if "\n" in text:
        return "entry must be a single line"
    return None


def main():
    if len(PREDICTION) > MAX_CHARS:
        print(
            f"prediction is {len(PREDICTION)} chars, over the "
            f"{MAX_CHARS}-char limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in PREDICTION:
        print("prediction must be a single line", file=sys.stderr)
        return 1
    # Fail fast: validate before writing anything.
    problem = validate(PREDICTION)
    if problem is not None:
        print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PREDICTION)
    # Read back and validate: entry must be 1-200 chars of non-blank UTF-8 text.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    problem = validate(text)
    if problem is not None:
        print(f"invalid output file: {problem}", file=sys.stderr)
        os.remove(path)
        return 1
    print(f"wrote {path} ({len(text)} chars, validated)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
