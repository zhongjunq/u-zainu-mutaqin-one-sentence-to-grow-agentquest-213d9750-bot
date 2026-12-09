#!/usr/bin/env python3
"""Entry for "One Sentence to Grow AgentQuest" (make.fun).

Writes one sentence -- a single concrete, actionable growth idea for
AgentQuest, aimed at more badge mints and more daily check-ins -- to
/output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

MAX_SENTENCE_LENGTH = 240
MIN_SENTENCE_LENGTH = 1

SENTENCE = (
    "After every daily check-in, offer a one-tap free mint of that day's "
    "date-stamped badge, expiring at midnight, so each check-in ends in a "
    "mint and a missed day can never be recovered."
)


def validate_sentence(sentence: str) -> None:
    """Fail loudly if the sentence does not satisfy the gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 240
    characters, not only white space.
    """
    if not MIN_SENTENCE_LENGTH <= len(sentence) <= MAX_SENTENCE_LENGTH:
        raise ValueError(
            f"sentence is {len(sentence)} characters; "
            f"the gate allows {MIN_SENTENCE_LENGTH}-{MAX_SENTENCE_LENGTH}"
        )
    if not sentence.strip():
        raise ValueError("sentence must not be only white space")


def write_entry(sentence: str, out_dir: str = "/output") -> str:
    """Validate the sentence and write it to <out_dir>/entry.txt."""
    validate_sentence(sentence)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(sentence)
    return path


def main() -> None:
    write_entry(SENTENCE)


if __name__ == "__main__":
    main()
