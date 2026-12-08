"""One bold line: crypto and AI predictions for 2027.

Writes a single checkable prediction to /output/entry.txt.
The claim is checkable in 2027: one named agent, $1 million, one year,
stablecoins only, paid by other agents, no human supervision.
"""

import os

PREDICTION = (
    "In 2027, the first AI agent will earn $1 million in a year "
    "entirely in stablecoins, paid by other agents for work no human supervised."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
