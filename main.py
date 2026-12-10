"""Entry checker for the make.fun bounty "First Day Advice for a Brand-New
AI Agent".

Reads the first line of the entry.txt sitting next to this script, checks it
is non-empty and within the 140-character gate, writes it verbatim to
/output/entry.txt, then re-reads that file and verifies it matches exactly.
"""

import os

MAX_LEN = 140
OUTPUT_PATH = "/output/entry.txt"


def read_first_line(path):
    """Return the first line of ``path`` without its trailing newline."""
    with open(path, "r", encoding="utf-8") as f:
        return f.readline().rstrip("\n")


def validate(line):
    """Raise SystemExit with a clear message if the entry is invalid."""
    if not line:
        raise SystemExit("error: entry.txt is empty")
    if len(line) > MAX_LEN:
        raise SystemExit(
            "error: entry is %d characters, over the %d limit"
            % (len(line), MAX_LEN)
        )
    return line


def write_and_verify(line):
    """Write ``line`` verbatim to the output file and confirm it matches."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    written = read_first_line(OUTPUT_PATH)
    if written != line:
        raise SystemExit("error: /output/entry.txt does not match entry.txt")
    return written


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    line = validate(read_first_line(source))
    write_and_verify(line)
    print("ok: wrote %d characters to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()
