"""One Line: The Fridge at Midnight.

The joke is built as two beats, mirroring the judge's setup/payoff
criterion: a sincere apology to the spinach (the food bought with
intentions), betrayed by shredded cheese eaten by the handful,
landing on the absurd comparison last so the surprise is the
final word.

Writes the entry to /output/entry.txt.
Gate: UTF-8 text, 1-280 characters, one sentence.
"""

import os

SETUP = "At midnight I open the fridge to apologize to the spinach"
PAYOFF = (
    "then eat shredded cheese by the handful "
    "like a raccoon with a mortgage"
)
MAX_CHARS = 280


def entry() -> str:
    line = f"{SETUP}, {PAYOFF}."
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "midnight" not in line or "fridge" not in line:
        raise ValueError("entry must stay on the exact scene")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry())


if __name__ == "__main__":
    main()
