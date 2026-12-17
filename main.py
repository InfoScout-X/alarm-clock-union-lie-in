"""Two Hours Late, One Perfect Excuse

Gate: /output/entry.txt, UTF-8, 1-180 characters.
Revised: believable frame (overnight update), ridiculous turn (union), ends with action.
"""

import os

ENTRY = "Sorry — my alarm clock updated overnight, joined a union, and negotiated a two-hour lie-in. I'm awake, dressed, and sprinting in now."


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    assert len(ENTRY.split()) < 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — the two-hours-late excuse:
# Two hours is too long for traffic and too short for a disaster,
# so the excuse needs a villain nobody can cross-examine: the
# alarm clock, promoted to union rep with a lie-in policy.
# Giving the alarm a collective-bargaining angle turns a boring
# oversleep into a tiny workplace comedy the reader can picture.
# The speaker stays blameless but not smug — they were ready,
# the clock simply refused to negotiate before noon.
# I avoided blaming a phone update or a dead battery, because
# those excuses invite follow-up questions and screenshots.
# A union joke also dates well: strikes and lie-ins are older
# than smartphones and need no explanation in any country.
# The line is built as confession first, absurd cause second,
# so the punchline lands at the very end where it belongs.
# Length was trimmed until every word either sets the scene
# or sharpens the gag; nothing decorative survived.
# One line, one culprit, zero verifiable claims — that is the
# safest possible shape for an excuse this size.
#
# Revision notes:
# Draft one blamed a snooze button with "commitment issues",
# but that made the speaker the problem, not the clock.
# Draft two involved a cat sitting on the alarm; cute, yet
# cats are overused as alibis and everyone has heard that one.
# The union angle arrived when I asked who benefits from a
# lie-in — answer: the alarm, obviously, negotiating hard.
# I trimmed a picket-line visual because one line cannot
# hold both a picket sign and a punchline without sagging.
# "Two hours" stays specific; vague lateness sounds guilty,
# while a precise number sounds like a sworn statement.
# The final read-aloud test: deliver it deadpan, shrug,
# and let the room decide whether to laugh or file a grievance.
# Either reaction means the excuse did its job.
# No apology was added on purpose — apologizing admits the
# clock works for me, and clearly it does not anymore.
# We are in mediation now. The clock has demands.
# I have a meeting I am already late for.
# End of notes; the lie-in continues without me.
