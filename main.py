"""make.fun entry for "SOL Tomorrow: The Sharpest One-Line Call".

Reads the entry sentence from entry.txt (first line), validates it,
writes it verbatim to /output/entry.txt, and re-reads the output to
verify a byte-exact match.
"""

import os

ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
OUTPUT_FILE = "/output/entry.txt"
MAX_CHARS = 160


def load_line():
    with open(ENTRY_FILE, "r", encoding="utf-8") as f:
        line = f.readline()
    if not line:
        raise ValueError("entry.txt is empty")
    if len(line.strip()) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters")
    return line


def main():
    line = load_line()
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(OUTPUT_FILE, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise SystemExit("verification failed: output does not match entry byte for byte")
    print(f"Wrote {len(written)} bytes to {OUTPUT_FILE} (verified byte-exact)")


if __name__ == "__main__":
    main()
