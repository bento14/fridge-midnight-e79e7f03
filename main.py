"""One Line: The Fridge at Midnight.

Copywriter pass: 25 candidates, winners hide in 15-25; clarity over
cleverness. The winning turn reads expiry dates like obituaries and
then picks the yogurt by biography instead of by date -- two
surprises, no stock move (no sad light, no snack raid, no diet vow).
One sentence, at most 280 characters, to /output/entry.txt.
"""

import os

# The joke in three beats: exact scene, absurd comparison, payoff.
# Keeping the beats separate makes the economy auditable -- every
# beat earns its place, and the payoff phrase stays last.
BEATS = (
    "At midnight I open the fridge",
    "read expiry dates like obituaries",
    "and eat the yogurt with the best story.",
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
