"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Revised after mock-judging the draft: the bullying microwave
alone was the stock excuse. The final line keeps the router's own
voice but reframes the drop as fainting, stacks the concrete
router details -- microwave interference, 23 devices demanding
updates -- and turns on the orange light as a white flag.
"""

import os

ENTRY = (
    "I didn't drop your call — I fainted: the neighbour's "
    "microwave screamed over me, 23 devices demanded updates, and "
    "my orange light is my white flag."
)

MIN_CHARS = 1
MAX_CHARS = 200


def write_entry():
    """Validate the entry against the gate and write it to /output/entry.txt."""
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(ENTRY)} chars, outside gate {MIN_CHARS}-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
