"""The Funniest One-Line Excuse for Being Late — entry program.

Writes one single-line excuse to /output/entry.txt. Zero dependencies.
"""

import os

EXCUSE = (
    "I left on time; then my front door and I had a 20-minute "
    "disagreement about whether I'd locked it."
)


def main() -> None:
    # Gate guard: fail loudly rather than emit an invalid entry.
    assert 1 <= len(EXCUSE) <= 120, "entry must be 1-120 characters"
    assert "\n" not in EXCUSE and EXCUSE.strip(), "entry must be one real line"
    assert len(EXCUSE.encode("utf-8")) <= 120, "entry must fit 120 bytes"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
