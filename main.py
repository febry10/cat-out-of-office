"""Cat's Out-of-Office — make.fun entry.

Writes the one-line out-of-office auto-reply a cat sets for its owner
while the owner is on vacation, to /output/entry.txt.

The line was picked by mock-judging six candidates against the judge's
brief (on-subject first, then genuinely funny, sounds like a cat, lands
quickly in one line, fresh): it is the only candidate that names the
owner's vacation outright, it carries two deadpan cat jokes in one line
(the "reply" is sitting on the email; the sign-off demands snacks
instead of a polite closing), and it avoids the stock cat jokes
(keyboard-walking, knocking things off the desk, "I am the boss now").
Full mock-judging notes live in the build workspace, not in this repo.
"""

import os

LINE = (
    "The human is on vacation until Monday. "
    "I have replied to your email by sitting on it. "
    "Please send snacks."
)


OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def _check_line(line: str) -> None:
    """Fail loudly instead of writing an entry the sealed gate rejects."""
    if not line or line.isspace():
        raise ValueError("entry line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    line.encode("utf-8")  # raises if the line is not valid UTF-8


def main() -> None:
    _check_line(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Write to a temp file in the same directory, then rename atomically,
    # so a crash can never leave a half-written entry.txt behind.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", errors="strict",
              newline="") as f:
        f.write(LINE)
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()
