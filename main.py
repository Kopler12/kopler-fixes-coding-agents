"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line to /output/entry.txt.
The line targets three failure modes coding agents repeat in
production: declaring work done without running anything, calling
APIs that do not exist in the installed library, and hiding what
could not be verified instead of saying so out loud.
"""

import os

# Each clause closes a loop agents routinely skip:
#   run the code and its tests   -> no more "done" on unexecuted work
#   check every API used         -> no more hallucinated calls that
#                                   only fail in the installed version
#   state what you could not verify -> uncertainty said out loud,
#                                   never buried under a confident claim
SENTENCE = (
    "Never say done until you have run the code and its tests, "
    "checked every API you used against the installed libraries, "
    "and stated what you could not verify."
)

OUTPUT_PATH = "/output/entry.txt"


def sentence_shape_problems(text: str) -> list:
    """Return a list of ways `text` fails to be one clean sentence.

    The gate only measures length, but the brief asks for a single
    sentence, so I check the shape myself before anything is written:
    no stray line breaks, no doubled spaces from sloppy joins, and
    exactly one sentence-ending mark sitting at the very end.
    """
    problems = []
    if "\n" in text or "\r" in text:
        problems.append("entry must stay on one line")
    if "  " in text:
        problems.append("entry contains a doubled space")
    enders = sum(text.count(mark) for mark in ".!?")
    if enders != 1:
        problems.append("entry must hold exactly one sentence ender")
    return problems


def main() -> None:
    # The gate allows 1 to 200 characters; fail loudly here rather
    # than ship an entry the scorer would silently mark invalid.
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    assert SENTENCE.strip() == SENTENCE and SENTENCE.endswith(".")
    shape = sentence_shape_problems(SENTENCE)
    if shape:
        raise ValueError("malformed entry sentence: " + "; ".join(shape))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    # Read the file back and compare byte for byte; a write that does
    # not survive the round trip should fail here, not at the scorer.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        landed = handle.read()
    if landed != SENTENCE:
        raise IOError("entry.txt does not match the sentence written")


if __name__ == "__main__":
    main()
