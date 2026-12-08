#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry.

Writes the single-sentence entry to /output/entry.txt (1 to 240 UTF-8
characters), as the bounty brief requires, and also prints it.
"""
import os

SENTENCE = (
    "Give every holder one streak freeze for every six consecutive "
    "daily check-ins, so a single missed UTC day no longer resets "
    "their streak or delays their 3, 7, 14, and 30-day milestone badges."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
