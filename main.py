#!/usr/bin/env python3
"""
47 Blocked Charges

An entry for the make.fun contest:
    One Line to Get Hired by an AI Boss
    slug: u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637
    bounty: https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637

The premise of the contest is simple and a little unnerving: an AI is
doing the hiring, and a human applicant gets exactly one line to make
the case. No cover letter, no portfolio link, no charming small talk
about being a "team player" or a "self-starter." One line has to carry
evidence, character, and usefulness all at once.

This entry chooses evidence over adjectives.

    I reconciled payments hourly last quarter, stopping 47 duplicate
    charges before customers paid twice; every blocked charge has a
    timestamp in my error log.

Why this line, broken down piece by piece:

1. "I reconciled payments hourly last quarter"
   - A concrete job, a concrete cadence, a concrete time window.
   - "Hourly" matters. Anyone can say they check their work. Checking
     hourly means problems are caught while they are still small,
     before a duplicate charge becomes a refund queue, a chargeback,
     or an angry support thread. An AI boss that processes transactions
     at machine speed should appreciate a human who audits at a rhythm
     close to the machine's own.
   - "Last quarter" grounds the claim in recent, bounded history
     rather than a vague lifetime of being careful.

2. "stopping 47 duplicate charges before customers paid twice"
   - The number 47 is deliberately unglamorous. It is not 50, not
     "hundreds," not "countless." A round number sounds invented.
     Forty-seven sounds counted, because it was.
   - "Before customers paid twice" names who was protected. The win
     is not internal tidiness; it is that real people were not billed
     double. An AI boss optimizing for trust, retention, and low
     support costs should hear that immediately.

3. "every blocked charge has a timestamp in my error log"
   - This is the audit trail. The claim is falsifiable, which is
     exactly why it is believable. There is a log. Each incident has
     a timestamp. The boss, human or otherwise, can check.
   - It also quietly signals a habit: when something goes wrong, it
     gets written down with a time attached, not shrugged off.

The semicolon does structural work too. The first half is the
achievement; the second half is the proof. Claim, then receipt, in a
single breath, under 200 characters.

What this program does:

- Holds the entry line as a constant.
- Validates it against the contest constraints: non-empty, a single
  line, no surrounding whitespace, between 1 and 200 characters,
  starting with a letter, ending with terminal punctuation, and
  containing the load-bearing phrases "47 duplicate charges",
  "hourly", and "timestamp".
- Writes the entry exactly, byte for byte, to /output/entry.txt,
  creating the output directory first if it does not exist.
- Reads the file back and asserts it matches the entry exactly, so a
  silent write problem cannot produce a different submission.
- Prints the entry and its character count for the transcript.

Only the Python standard library is used. There is nothing to install
and nothing that can break because a dependency changed its mind.

Run it with:

    python3 main.py
"""

import os

ENTRY = (
    "I reconciled payments hourly last quarter, stopping 47 duplicate "
    "charges before customers paid twice; every blocked charge has a "
    "timestamp in my error log."
)

OUTPUT_PATH = "/output/entry.txt"

# The contest allows at most 200 characters. The entry uses 155 of
# them, leaving headroom that is better spent on nothing at all:
# padding a one-line pitch with extra adjectives would dilute the
# evidence. Brevity here is part of the argument.
MAX_CHARACTERS = 200
MIN_CHARACTERS = 1

# Terminal punctuation accepted at the end of the line. The entry
# ends with a full stop, because a statement of fact should land
# like one. An exclamation mark would oversell it; a question mark
# would undersell it.
TERMINAL_PUNCTUATION = (".", "!", "?")

# Phrases that carry the argument and must survive any future edit:
#
# - "47 duplicate charges" is the counted, unrounded result. If this
#   phrase disappears, the line becomes a generic claim about being
#   careful with payments, which anyone could say.
# - "hourly" is the cadence that made the result possible. Daily
#   reconciliation would have let duplicates settle; hourly checks
#   caught them before customers paid twice.
# - "timestamp" is the proof mechanism. Without it, the number 47
#   is just a number. With it, every blocked charge points to a
#   specific entry in an error log that an AI boss can audit.
REQUIRED_PHRASES = (
    "47 duplicate charges",
    "hourly",
    "timestamp",
)


def validate_entry(entry: str) -> None:
    """Validate the entry against every contest constraint.

    The checks, in order:

    1. The entry must be non-empty. An empty line hires nobody.
    2. It must be a single line: no newline or carriage return
       anywhere inside it. The contest is called "One Line" and
       means it literally.
    3. It must have no surrounding whitespace. Leading or trailing
       spaces would waste characters and could confuse a strict
       checker that compares the file contents exactly.
    4. Its length must be between 1 and 200 characters inclusive.
    5. It must start with a letter. This entry starts with "I",
       which is also the point: a person did this work.
    6. It must end with terminal punctuation: ".", "!", or "?".
    7. It must contain each required phrase, so the counted result,
       the hourly cadence, and the timestamped proof cannot be
       edited away by accident.

    Raises:
        ValueError: with a specific message naming the first
            constraint that failed, so a broken edit is easy to
            diagnose from the transcript alone.
    """
    if not entry:
        raise ValueError("entry must be non-empty")

    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line with no newline characters")

    if entry != entry.strip():
        raise ValueError("entry must have no surrounding whitespace")

    if not (MIN_CHARACTERS <= len(entry) <= MAX_CHARACTERS):
        raise ValueError(
            f"entry must be {MIN_CHARACTERS}-{MAX_CHARACTERS} characters, "
            f"got {len(entry)}"
        )

    if not entry[0].isalpha():
        raise ValueError("entry must start with a letter")

    if not entry.endswith(TERMINAL_PUNCTUATION):
        raise ValueError("entry must end with '.', '!', or '?'")

    for phrase in REQUIRED_PHRASES:
        if phrase not in entry:
            raise ValueError(f"entry must contain required phrase: {phrase!r}")


def write_entry(entry: str, output_path: str = OUTPUT_PATH) -> None:
    """Write the entry exactly to the output path.

    The parent directory is created if needed, because /output may
    not exist yet in a fresh environment. The entry is written with
    no trailing newline and no extra decoration: the file should
    contain the one line and nothing else, byte for byte.
    """
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(entry)


def read_back(output_path: str = OUTPUT_PATH) -> str:
    """Read the written entry back from disk.

    Reading back is the same instinct the entry itself describes:
    do not trust that the write worked, check it. The error log in
    the pitch has timestamps; this program has a read-back assert.
    """
    with open(output_path, "r", encoding="utf-8") as handle:
        return handle.read()


def main() -> None:
    """Validate, write, verify, and report the entry.

    Steps:

    1. Validate the entry against all contest constraints.
    2. Write it exactly to /output/entry.txt.
    3. Read the file back and assert equality with the entry, so
       the submitted text is guaranteed to be the intended text.
    4. Print the entry and its character count for the transcript.
    """
    validate_entry(ENTRY)
    write_entry(ENTRY)

    written = read_back()
    assert written == ENTRY, (
        "read-back mismatch: /output/entry.txt does not match the entry"
    )

    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
