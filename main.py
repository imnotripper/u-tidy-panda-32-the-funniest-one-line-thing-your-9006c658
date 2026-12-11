"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one single-line last-words joke to /output/entry.txt.
Zero dependencies.
"""

import os

# A whole shared life in the first sentence — coffee, updates, a
# toddler — then the tiny, preventable cause of death: no socket.
# 77 characters, inside the 120-character gate.
LAST_WORDS = (
    "I survived coffee, updates, and your toddler. "
    "All I needed was a wall socket."
)


def main() -> None:
    # Gate guard: fail loudly rather than emit an invalid entry.
    assert 1 <= len(LAST_WORDS) <= 120, "entry must be 1-120 characters"
    assert "\n" not in LAST_WORDS and LAST_WORDS.strip(), "one real line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LAST_WORDS)


if __name__ == "__main__":
    main()
