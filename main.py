#!/usr/bin/env python3
"""Office microwave sign picker: politeness with a threat inside.

The ideal sign opens with a courtesy, names the offending food and
the hour it offends, then promises a consequence so gentle it hurts.
Candidates earn points for each of those moves; a bare prohibition
with no velvet glove scores poorly however sensible it sounds.
"""
import os
from pathlib import Path

SIGNS = [
    "Please be so kind as to cover your soup; the ceiling has already tasted everyone's lunch and has politely asked to retire.",
    "Kindly note: fish is welcome here, but whoever reheats it at 9 a.m. will be lovingly remembered in every performance review until retirement.",
    "With deepest gratitude, please wipe your splashes, as the next colleague did not order your curry as a surprise garnish.",
    "You are warmly invited to remove your lunch when it beeps, lest it complete a second, sadder career as office archaeology.",
    "Please, dear colleague, no metal forks: the microwave has seen enough fireworks to qualify as a national celebration.",
]

COURTESIES = ("please", "kindly", "warmly", "gratitude", "dear colleague")
OFFENDERS = ("fish", "soup", "curry", "forks", "splashes")
CONSEQUENCES = (
    "performance review", "until retirement", "asked to retire",
    "office archaeology", "national celebration", "surprise garnish",
)
MAXIMUM = 160


def appraise(sign):
    low = sign.lower()
    total = 3 * sum(word in low for word in COURTESIES)
    total += 4 * sum(food in low for food in OFFENDERS)
    total += 6 * sum(fate in low for fate in CONSEQUENCES)
    total += 5 if "welcome here, but" in low else 0   # permission, then knife
    total += 4 if "9 a.m." in low else 0              # the exact crime hour
    total += 3 if "lovingly" in low else 0            # menace, gift-wrapped
    total += 3 if "whoever" in low else 0         # culprit unnamed, all warned
    total -= 40 if len(sign) > MAXIMUM else 0
    return total


def post(best):
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(best + "\n", encoding="utf-8")
    local = Path(__file__).resolve().parent / "entry.txt"
    try:
        local.write_text(best + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    post(max(SIGNS, key=appraise))
