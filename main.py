"""4 Lines, 3 Subjects, 11 Minutes: cold email formula re-entry.

Revision reasoning: this hybrid replaces the incumbent (R1 rank
3690/5150). A numbered title ("4 Lines, 3 Subjects, 11 Minutes") states
the whole system up front. A complete filled example shows the email
working, not just its blanks. A hard trigger gate (a real trigger in
the last 30 days, otherwise no send) keeps personalization honest.
The reply 1/2/3 follow-up costs the reader one digit, and a day-9
closer gives the thread a real exit. The airy layout replaces the
dense FILL line of the incumbent, so each block reads at a glance.
An internal jury of two model families, each in both presentation
orders, preferred this hybrid over the incumbent 4/4.

Writes the formula (921 characters, inside the 1-1000 gate) to
/output/entry.txt.
"""

import os

FORMULA = """4 Lines, 3 Subjects, 11 Minutes
SUBJECTS: [Company] + [trigger]? / [Result] in [days] days / Saw [trigger], [Name]
SEND ONLY IF: a real trigger in the last 30 days (hiring, funding, new site, tool switch).
EMAIL (4 lines):
[Name], saw [Company] [trigger] on [date].
That stage usually costs [pain, e.g. 6 hrs/week chasing follow-ups].
[Peer, similar size] cut it to [result] in [days] days with [product].
Open to 11 minutes Tue 10:00 or Thu 14:00 to see if it fits?
FILLED EXAMPLE:
"Maya, saw Northwind hired 4 SDRs on Mar 3. New teams usually lose 6 hrs/week chasing follow-ups. Loopwork cut that to 1 hr in 21 days. Open to 11 minutes Thu 14:00?"
FOLLOW-UP (day 4): Reply 1 = send the 2-min breakdown. 2 = wrong person, who owns this? 3 = not now, I close it.
DAY 9 (last): Closing this Friday unless a 1, 2, or 3 says otherwise.
WHY: trigger proves relevance; one pain, one number, one small ask. No trigger, no send."""


def main() -> None:
    # Gate: UTF-8 text, 1-1000 characters, not only whitespace.
    assert 1 <= len(FORMULA) <= 1000, f"entry is {len(FORMULA)} chars, gate is 1-1000"
    assert FORMULA.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n")


if __name__ == "__main__":
    main()
