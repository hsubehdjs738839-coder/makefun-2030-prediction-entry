"""make.fun bounty entry: The Funniest 2030 Prediction in One Line.

Prints a single funny, realistic one-line prediction about the world in
2030, at most 160 characters, wholesome enough for all ages.
"""
import sys

PREDICTION = (
    "By 2030, your fridge will text you 'we need to talk' — and it will "
    "be about the leftovers you promised to eat three days ago."
)

MAX_CHARS = 160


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
    print(PREDICTION)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
