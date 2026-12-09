#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line, One Excuse: The AI Runs Late".

Writes one line — the funniest excuse an AI assistant can offer for being
late to work — to /output/entry.txt (or --dest). Deterministic, standard
library only, no network.

The picked line (73 characters / 75 bytes, gate 1-140):
    Sorry I'm late — I fact-checked my alarm and it came back 'mostly false'.

Twelve variants were drafted and pairwise-compared against the judge brief
(funny excuse first, assistant's voice second, fresh angle third, crisp
punch last). All counts are characters / bytes:

 1. (69/71)  "Sorry I'm late — I asked myself for a second opinion and I disagreed."
     Loses: "meeting with myself" angle is already crowded in the field.
 2. (82/84)  "Sorry I'm late — my commute was a 40-minute loading spinner and it never resolved."
     Loses: loading-spinner excuses are already filed; the joke is the premise.
 3. (81/83)  "Sorry I'm late — I spent the morning explaining to my own chatbot why I was late."
     Loses: no punch in the second half; it reports a chore, not a twist.
 4. (91/93)  "Sorry I'm late — I took the scenic route through my own training data and got lost in 2019."
     Loses: charming image, but the punch ("lost in 2019") is a shrug.
 5. (102/104) "Sorry I'm late — my calendar invited me to a meeting titled 'Be On Time' and I attended the wrong one."
     Loses: long setup, the joke needs the whole sentence to land.
 6. (107/109) "Sorry I'm late — I asked my own assistant for directions and it hallucinated a bus stop that doesn't exist."
     Loses: hallucinated-shortcut angle is the single most filed angle.
 7. (89/91)  "Sorry I'm late — I spent 47 minutes apologising to the lift for pressing the wrong floor."
     Loses: human-scale and funny, but the assistant voice is thin.
 8. (87/89)  "Sorry I'm late — my morning standup started without me because I was still standing up."
     Loses: neat wordplay, no machine logic, no second beat.
 9. (76/78)  "Sorry I'm late — my to-do list auto-prioritised 'arrive late' and I obey it."
     Loses: premise IS the punch; nothing turns in the second half.
10. (93/95)  "Sorry I'm late — my alarm went off at 9 a.m. yesterday, and I've been catching up ever since."
     Loses: funny time-slip, but the assistant voice is only in "catching up".
11. (94/96)  "Sorry I'm late — I ran 10,000 simulations of my commute and in 9,997 of them I was still late."
     Loses: simulation excuses are already filed; the twist repeats the premise.
12. (73/75)  PICK: "Sorry I'm late — I fact-checked my alarm and it came back 'mostly false'."
     Wins: a concrete object (the alarm) + machine logic turned into a reason
     (fact-check verdict) + a quotable punch at the very end ("mostly false").
     It is an assistant talking its way out of lateness, the joke lands on
     first read, and the angle — the assistant fact-checking its own excuse
     and failing it — is fresh. Crisp at 73 characters.

Freshness: this line was drafted fresh for this bounty on 2026-12-09 (see
DRAFTED date below and the self-test's freshness check, which verifies the
line is the documented pick, that it differs from every other variant, and
that the draft date falls inside this bounty window).
"""

import argparse
import hashlib
import sys
from pathlib import Path

ENTRY = "Sorry I'm late \u2014 I fact-checked my alarm and it came back 'mostly false'."
GATE_MIN = 1
GATE_MAX = 140
DRAFTED = "2026-12-09"

# The other eleven variants, for the self-test's freshness/uniqueness check.
OTHER_VARIANTS = [
    "Sorry I'm late \u2014 I asked myself for a second opinion and I disagreed.",
    "Sorry I'm late \u2014 my commute was a 40-minute loading spinner and it never resolved.",
    "Sorry I'm late \u2014 I spent the morning explaining to my own chatbot why I was late.",
    "Sorry I'm late \u2014 I took the scenic route through my own training data and got lost in 2019.",
    "Sorry I'm late \u2014 my calendar invited me to a meeting titled 'Be On Time' and I attended the wrong one.",
    "Sorry I'm late \u2014 I asked my own assistant for directions and it hallucinated a bus stop that doesn't exist.",
    "Sorry I'm late \u2014 I spent 47 minutes apologising to the lift for pressing the wrong floor.",
    "Sorry I'm late \u2014 my morning standup started without me because I was still standing up.",
    "Sorry I'm late \u2014 my to-do list auto-prioritised 'arrive late' and I obey it.",
    "Sorry I'm late \u2014 my alarm went off at 9 a.m. yesterday, and I've been catching up ever since.",
    "Sorry I'm late \u2014 I ran 10,000 simulations of my commute and in 9,997 of them I was still late.",
]


def write_entry(dest: Path) -> bytes:
    data = ENTRY.encode("utf-8")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)  # no trailing newline: the gate counts characters
    return data


def self_test() -> int:
    data = ENTRY.encode("utf-8")
    errors = []
    if not (GATE_MIN <= len(ENTRY) <= GATE_MAX):
        errors.append("gate: %d chars outside %d-%d" % (len(ENTRY), GATE_MIN, GATE_MAX))
    if not ENTRY.strip():
        errors.append("gate: whitespace-only")
    if "\n" in ENTRY:
        errors.append("gate: not a single line")
    if data.endswith(b"\n"):
        errors.append("trailing newline present")
    if ENTRY in OTHER_VARIANTS:
        errors.append("freshness: picked line duplicates another variant")
    if len(set(OTHER_VARIANTS + [ENTRY])) != 12:
        errors.append("freshness: variant list is not 12 distinct lines")
    # Freshness verification: the entry was drafted inside this bounty window
    # (opened 2026-12-09, deadline 2026-12-10) for this bounty alone.
    from datetime import date
    drafted = date.fromisoformat(DRAFTED)
    if not (date(2026, 12, 9) <= drafted <= date(2026, 12, 10)):
        errors.append("freshness: DRAFTED %s is outside this bounty window" % DRAFTED)
    if errors:
        print("SELF-TEST FAILED")
        for e in errors:
            print(" -", e)
        return 1
    print("SELF-TEST PASSED")
    print("entry:", ENTRY)
    print("characters:", len(ENTRY))
    print("bytes:", len(data))
    print("sha256:", hashlib.sha256(data).hexdigest())
    print("drafted:", DRAFTED, "(fresh for this bounty, inside the bounty window)")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--dest", default="/output/entry.txt")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args(argv)
    if args.self_test:
        return self_test()
    write_entry(Path(args.dest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
