"""Trigger + Pain + Proof + Reply 1/2/3: cold email formula entry.

Draft reasoning: an internal jury (two model families, both presentation
orders) ranked this formula first of eight finalists on aggregate. It won
on trigger-anchored relevance in line 1, one pain with an exact cost, one
peer proof number, a single 15-minute CTA with two fixed times, and a
follow-up that costs the reader one digit (reply 1/2/3) instead of a
paragraph. A day-9 closer gives the thread a real exit. Five blanks make
it copy-paste ready for any product; the rules line stops senders from
faking personalization or inventing numbers.

Writes the formula (987 characters, inside the 1-1000 gate) to
/output/entry.txt.
"""

import os

FORMULA = """ONE FORMULA: Trigger + Pain + Proof + Reply 1/2/3
SUBJECTS: [Company] + [trigger, 3 words] / Saw [trigger], [Name] / [Result] for [Company]?
FILL 5 BLANKS: [trigger]=hiring, funding, new site, tool switch (<30 days). [pain]=its cost. [peer]=similar firm. [result]=their number. [days]=time to result.
EMAIL (under 75 words):
[Name], saw [Company] [trigger] on [date].
Teams at that stage usually lose [pain: e.g. 6 hrs/week to manual follow-up].
[Peer] cut that to [result] in [days] days with [product].
Worth a 15-minute look? Tue 10:00 or Thu 14:00?
- [You]
WHY: line 1 proves relevance. One pain, one number, one ask.
FOLLOW-UP 1 (day 4, same thread):
[Name], reply 1 = I send the 2-minute breakdown. Reply 2 = wrong person, point me right. Reply 3 = not now, I close the loop.
FOLLOW-UP 2 (day 9, last):
[Name], closing this Friday unless a 1, 2, or 3 says otherwise.
RULES: no trigger, no send. Personalization is the trigger, not their name. Numbers checkable. Honor a 3 same day."""


def main() -> None:
    # Gate: UTF-8 text, 1-1000 characters, not only whitespace.
    assert 1 <= len(FORMULA) <= 1000, f"entry is {len(FORMULA)} chars, gate is 1-1000"
    assert FORMULA.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n")


if __name__ == "__main__":
    main()
