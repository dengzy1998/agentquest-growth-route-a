#!/usr/bin/env python3
"""Entry for make.fun competition
u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750
("One Sentence to Grow AgentQuest").

Writes one sentence (1-240 chars) proposing a streak/retention mechanic
that ties the daily check-in loop to badge minting, to /output/entry.txt.
"""

import os

SENTENCE = (
    "Let each daily check-in light one segment of a 7-day ring around the "
    "next badge on the profile, so users return daily to complete the ring "
    "and mint the badge before a missed day resets their streak."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
