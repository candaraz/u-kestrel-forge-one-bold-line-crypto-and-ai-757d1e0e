"""One bold line: crypto and AI predictions for 2027.

Writes a single checkable prediction to /output/entry.txt.
The claim is checkable by December 2027: one agent, $1 million, stablecoins
only, paid by other agents, no human approving a single payment.
"""

import os

PREDICTION = (
    "By December 2027, an AI agent will earn $1 million in stablecoins "
    "from other agents, with no human approving a single payment."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
