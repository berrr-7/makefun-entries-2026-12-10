"""Write the make.fun entry from entry.txt to /output/entry.txt and verify it.

The entry is resolved from this program's own directory, so the program
works no matter which working directory it is run from.
"""

import os

ENTRY_NAME = "entry.txt"
OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 160


def read_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, ENTRY_NAME)
    with open(path, "r", encoding="utf-8") as f:
        return f.readline().rstrip("\n")


def validate(entry):
    if not entry:
        raise SystemExit("entry.txt is empty")
    if len(entry) > MAX_LENGTH:
        raise SystemExit(
            "entry is %d characters, over the %d-character limit" % (len(entry), MAX_LENGTH)
        )


def main():
    entry = read_entry()
    validate(entry)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != entry:
        raise SystemExit("verification failed: /output/entry.txt does not match entry.txt")

    print("Entry verified (%d chars): %s" % (len(entry), entry))


if __name__ == "__main__":
    main()
