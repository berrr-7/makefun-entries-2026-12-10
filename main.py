"""Copy the one-sentence dev horror story from entry.txt to /output/.

The entry must be a single non-empty sentence of at most 200 characters.
The output copy is re-read and checked byte-for-byte so nothing is lost.
"""

import os
import sys

MAX_LENGTH = 200
DEST = "/output/entry.txt"


def load_entry(source_path):
    """Read the first line of the entry file and validate its length."""
    with open(source_path, "r", encoding="utf-8") as handle:
        sentence = handle.readline().rstrip("\n")

    if not sentence:
        raise ValueError("entry.txt is empty")
    if len(sentence) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(sentence), MAX_LENGTH)
        )
    return sentence


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(base, "entry.txt")

    try:
        sentence = load_entry(source)
    except (OSError, ValueError) as problem:
        print("error: %s" % problem, file=sys.stderr)
        sys.exit(1)

    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as handle:
        handle.write(sentence)

    with open(DEST, "r", encoding="utf-8") as handle:
        copied = handle.read()

    if copied != sentence:
        print("error: /output/entry.txt does not match entry.txt", file=sys.stderr)
        sys.exit(1)

    print("OK: wrote %d-character entry to %s" % (len(sentence), DEST))


if __name__ == "__main__":
    main()
