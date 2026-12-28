#!/usr/bin/env python3
"""One Polite Rule for the Office Microwave — picks the best sign."""
import os

MAX_LEN = 160

CANDIDATES = [
    "Please be so kind as to cover your soup; the ceiling has already tasted everyone's lunch and has politely asked to retire.",
    "Kindly note: fish is welcome here, but whoever reheats it at 9 a.m. will be lovingly remembered in every performance review until retirement.",
    "With deepest gratitude, please wipe your splashes, as the next colleague did not order your curry as a surprise garnish.",
    "You are warmly invited to remove your lunch when it beeps, lest it complete a second, sadder career as office archaeology.",
    "Please, dear colleague, no metal forks: the microwave has seen enough fireworks to qualify as a national celebration.",
]

CONCRETE = ["soup", "ceiling", "fish", "9 a.m.", "curry", "forks", "beeps"]
TWIST = ["asked to retire", "until retirement", "surprise garnish", "office archaeology"]
FILLER = ["really", "very", "just", "deepest"]


def score(line):
    s = 0.0
    low = line.lower()
    s += 3 * sum(w in low for w in CONCRETE)
    s += 2 * sum(ch.isdigit() for ch in line)
    tail = low[len(low) * 2 // 3:]
    s += 6 * sum(w in tail for w in TWIST)
    s -= 2 * sum(w in low.split() for w in FILLER)
    if "," in line:
        s += 4
    s += min(len(line), MAX_LEN) / 20.0
    if len(line) > 140:
        s -= (len(line) - 140) / 2.0
    if len(line) > MAX_LEN:
        s -= 100
    return s


def main():
    best = max(CANDIDATES, key=score)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(best + "\n")
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
                  "w", encoding="utf-8") as f:
            f.write(best + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
