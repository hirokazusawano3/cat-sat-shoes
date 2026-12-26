#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Build notes (English comments):
# Bounty: The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes
# Slug: u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb
# Gate for THIS bounty only: /output/entry.txt is UTF-8, 1 line, 1-159 characters.
#
# Candidates (5, all <=159 chars, mechanically counted):
#  C1 (150): Miso, 6:47, unblinking stare, begging, slow-blink reframe, hostages stay.
#  C2 (140): warm shoes, cat looks like narrator would leave instead, before 9.
#  C3 (145): staring contest with feet, lost at 8:03, winner kept shoes as trophy.
#  C4 (145): 9 a.m. standup, quoted 'take me instead', cat took narrator instead.
#  C5 (149): Biscuit, warm and unblinking, quoted 'please, my meeting', meeting as intruder.
#
# Pairwise selection (criteria in priority order):
#  - Topic fidelity first: all five keep cat / shoes / late, so none is disqualified.
#  - C1 beats C2: C2's ending is a vague threat; C1 lands a quoted-negotiation
#    hostage payoff and a concrete 6:47 timestamp.
#  - C1 beats C3: C3 is a funny narration but less plausible as a text actually
#    sent to a boss/teacher/friend; C1 opens with the natural excuse 'Sorry I'm late'.
#  - C1 beats C4: C4's 'take me instead' twist is strong, but C1 stacks more
#    hostage-specific detail (unblinking stare + begging + slow-blink reply).
#  - C1 beats C5: C5 has warm shoes and a meeting, but 'sat harder' is physical
#    slapstick; C1's slow-blink-as-answer reframes a real cat behaviour, which
#    is more specific, relatable, and funnier as a hostage scene.
#  Winner: C1.
#
# Hinge audit:
#  Hinge word: 'blink' (in 'without blinking' / 'slow-blinked').
#  First half: not blinking = a standoff, the cat refusing to move.
#  Final clause: the slow-blink flips 'blink' from absence/refusal into the
#  cat's actual reply in the negotiation -- and the reframe at the end
#  ('the hostages stay') re-reads the whole warm, staring sit-in as a hostage
#  negotiation the narrator has already lost. Conclusion is not explained;
#  the reader completes it.
#
# Format re-audit of the final line:
#  - Exactly 1 line, no newline inside ENTRY: PASS
#  - Length 150 characters, within 1-159 for this bounty: PASS
#  - Contains all three required elements: cat, shoes, late: PASS
#  - Natural excuse voice opening ('Sorry I'm late'): PASS
#  - Specific detail: proper name Miso, time 6:47, unblinking stare: PASS

import os

ENTRY = "Sorry I'm late \u2014 Miso sat on my shoes at 6:47, stared without blinking, and when I begged, he slow-blinked back, which in cat means the hostages stay."


def _self_check(text: str) -> None:
    # This bounty only: hard upper limit is 159 characters (not the usual 160).
    assert isinstance(text, str)
    assert 1 <= len(text) <= 159, f"length {len(text)} out of 1..159"
    assert "\n" not in text and "\r" not in text, "must be exactly one line"
    assert text == text.strip(), "no leading/trailing whitespace"
    low = text.lower()
    # All three required topic elements must be present.
    assert "cat" in low, "missing required element: cat"
    assert "shoes" in low, "missing required element: shoes"
    assert "late" in low, "missing required element: late"
    # Hostage-scene specifics that won the pairwise selection.
    assert "miso" in low
    assert "6:47" in text
    assert "hostages" in low
    # Hinge audit, enforced: 'blink' must appear in both its standoff form
    # ('without blinking') and its flipped reply form ('slow-blinked'),
    # otherwise the final reframe has nothing to turn on.
    assert "without blinking" in low, "hinge setup missing: without blinking"
    assert "slow-blinked" in low, "hinge flip missing: slow-blinked"
    assert low.count("blink") >= 2, "hinge word 'blink' must recur"
    # Strengthened checks (batch21 finishing pass): pin the bounty's exact
    # premise and the excuse's surface form, not just its keywords, so a
    # future edit cannot silently drift away from the winning line's shape.
    assert text.startswith("Sorry I'm late"), "must open as a natural excuse"
    assert "sat on my shoes" in low, "bounty premise missing: cat sat on shoes"
    assert "begged" in low, "negotiation beat missing: begged"
    assert text.endswith("."), "must end with a full stop"
    assert "  " not in text, "no double spaces"
    assert text.count(".") == 1, "exactly one sentence-ending full stop"


def main() -> None:
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
