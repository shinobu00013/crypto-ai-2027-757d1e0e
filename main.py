#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction about crypto and AI
in 2027 to /output/entry.txt: one line, 1-200 characters.

The prediction commits to a concrete, checkable outcome: by December 2027
autonomous AI agents hold over $10 billion in on-chain treasuries and pay
for their own GPU compute in stablecoins, with no human signing a single
transaction. No lists, no caveats, no hedged alternatives -- one sharp
statement about how crypto and AI compound over 2027.

Deterministic: stdlib only, no network, no randomness, no clock. The same
input always produces the same byte-identical output.
"""

import os

# Gate: /output/entry.txt must be UTF-8 text of 1-200 characters.
MAX_CHARS = 200

PREDICTION = (
    "By December 2027, autonomous AI agents will hold over $10 billion "
    "in on-chain treasuries and pay for their own GPU compute in "
    "stablecoins, with no human signing a single transaction."
)


def main() -> None:
    line = " ".join(PREDICTION.split())
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("prediction must be 1-200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("prediction must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
