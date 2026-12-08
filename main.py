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


def main() -> None:
    # The gate allows 1 to 200 characters; fail loudly here rather
    # than ship an entry the scorer would silently mark invalid.
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    assert SENTENCE.strip() == SENTENCE and SENTENCE.endswith(".")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
