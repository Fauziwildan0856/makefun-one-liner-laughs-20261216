"""Entry program for the make.fun bounty
"One-Liner Laughs: A Beginner's Joke Bounty"
(u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260).

Writes the one-liner entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output), then reads it back and verifies the gate:
UTF-8 text, 1-200 characters, a single line.
"""

import os

ENTRY = (
    "The chore wheel has recorded six consecutive weeks of "
    "vacuuming avoidance; apparently the carpet and I have a "
    "custody agreement."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()

    assert written == ENTRY, "entry.txt does not match the intended entry"
    assert 1 <= len(written) <= 200, "entry must be 1-200 characters"
    assert "\n" not in written, "entry must be a single line"
    assert "chore wheel" in written
    assert "six consecutive weeks" in written
    assert written.count(".") == 1, "entry must be a single sentence"
    assert written.endswith("custody agreement.")

    print(f"entry.txt written: {len(written)} characters")


if __name__ == "__main__":
    main()
