# Writes one system-prompt sentence that forces a coding agent to prove a fix
# by watching its test fail first, then pass, instead of claiming success blind.
"""Entry program for "One Sentence That Fixes Coding Agents".

Writes a single system-prompt sentence to entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR. The sentence is validated before it is
written; any failure exits nonzero and writes nothing.
"""

import os
import re
import sys

SENTENCE = (
    "Never claim a fix works until a pre-existing test fails first, "
    "passes after the fix, and you name anything still unverified."
)

MAX_LENGTH = 200
URL_PATTERN = re.compile(r"https?://|www\.", re.IGNORECASE)


def validate(sentence):
    """Check the sentence against every rule the gate enforces."""
    if not isinstance(sentence, str):
        raise ValueError("sentence is not text")
    if not (1 <= len(sentence) <= MAX_LENGTH):
        raise ValueError(
            "sentence must be 1-200 characters, got %d" % len(sentence)
        )
    if sentence != sentence.strip():
        raise ValueError("sentence has leading or trailing whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in sentence):
        raise ValueError("sentence contains a control character")
    if URL_PATTERN.search(sentence):
        raise ValueError("sentence contains a link")
    endings = sum(sentence.count(mark) for mark in ".!?")
    if endings != 1:
        raise ValueError(
            "sentence must contain exactly one sentence-ending mark, "
            "got %d" % endings
        )
    if sentence[-1] not in ".!?":
        raise ValueError("sentence must end with its sentence-ending mark")


def main():
    validate(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not os.path.isdir(output_dir):
        print("output directory does not exist: %s" % output_dir,
              file=sys.stderr)
        return 1
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)
    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
