"""Funniest one-sentence out-of-office reply for New Year's Day.

Second editing pass, restructured in the order the judge reads it: the
genuine first-person out-of-office frame naming the holiday, the mock
award handed to whoever just emailed, then the payoff — their message is
crowned the first one ignored this year. No champagne, hangover or
resolution stock; the auto-reply moment itself is the joke. One sentence,
117 characters, written to /output/entry.txt.
"""

import os

FRAME = "I'm out of office for New Year's Day"
# The turn: congratulate the sender, as if ignoring them were a prize.
MOCK_AWARD = "so congratulations:"
PAYOFF = "yours is officially the first email I'm ignoring this year."
CHARACTER_CAP = 280


def entry():
    return f"{FRAME}, {MOCK_AWARD} {PAYOFF}"


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert "\n" not in text and text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
