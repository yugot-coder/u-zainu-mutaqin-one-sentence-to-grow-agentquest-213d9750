"""One Sentence to Grow AgentQuest.

Writes a single sentence holding the best idea for growing AgentQuest:
more badge mints and more daily check-ins. The idea is one concrete,
buildable change to the check-in flow: a one-tap badge-mint button on
the daily check-in, so every check-in becomes a mint and every missed
day visibly breaks the streak.

Standard library only. Writes exactly one sentence to /output/entry.txt.
"""

import os

SENTENCE = (
    "Add a one-tap 'Mint today's badge' button to the daily check-in "
    "that mints a dated streak badge on the spot, so every check-in "
    "becomes a badge mint and every missed day visibly breaks the streak."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
