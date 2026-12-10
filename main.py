"""Read the entry line, check its length, copy it to /output, verify the copy."""

import os

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
DEST = "/output/entry.txt"
LIMIT = 159


def load_entry(path, limit):
    """Return the first line of the file, checked to be non-empty and short."""
    with open(path, encoding="utf-8") as handle:
        text = handle.readline().rstrip("\n")
    if not text:
        raise SystemExit(f"{path} is empty")
    if len(text) > limit:
        raise SystemExit(
            f"{path} is {len(text)} characters, over the {limit} limit"
        )
    return text


def main():
    line = load_entry(SOURCE, LIMIT)

    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as handle:
        handle.write(line)

    with open(DEST, encoding="utf-8") as handle:
        copied = handle.read()
    if copied != line:
        raise SystemExit("copy does not match the original")
    print(f"entry verified: {len(line)} characters copied to {DEST}")


if __name__ == "__main__":
    main()
