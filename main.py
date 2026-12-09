#!/usr/bin/env python3
"""Entry for "One Sentence to Grow AgentQuest" (make.fun).

Writes one sentence -- a single concrete, actionable growth idea for
AgentQuest, aimed at more badge mints and more daily check-ins -- to
/output/entry.txt. Deterministic, stdlib only, no network.
"""

SENTENCE = (
    "After every daily check-in, offer a one-tap free mint of that day's "
    "date-stamped badge, expiring at midnight, so each check-in ends in a "
    "mint and a missed day can never be recovered."
)


def main() -> None:
    import os

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
