"""One Line: The Fridge at Midnight, v2.

Copywriter pass: 25 new candidates, winners hide in 15-25; clarity
over cleverness. V1 read expiry dates like obituaries and dropped
from 247th to 766th, so v2 makes the body do the joke: only
ingredients in the fridge, eaten one by one in the order a
sandwich would have used them. No stock move: no sad light, no
snack raid, no diet vow. One sentence, at most 280 characters,
written to /output/entry.txt.
"""

import os

# The joke in three beats: exact scene, the problem, the absurd
# rule kept anyway. Keeping the beats separate makes the economy
# auditable: every beat earns its place, and the counterfactual
# sandwich stays in the final phrase where the payoff lands.
BEATS = (
    "At midnight I open the fridge",
    "find only ingredients",
    "and eat them one by one in the order a sandwich would have used them.",
)
CHARACTER_CAP = 280


def entry():
    return ", ".join(BEATS)


def main():
    text = entry()
    # Gate: one sentence, UTF-8, 1-280 characters, not only space.
    assert text.count(".") == 1 and text.endswith("."), text
    assert "\n" not in text and text.strip() == text
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
