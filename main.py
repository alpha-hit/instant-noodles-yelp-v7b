#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Round 7 polish. Round 6 (bought-48 meal-prep era, proof he'd quit)
ranked 876 of 3614, score ~36.4%. The best round so far was round 3
(375 of 2875, ~54.7%): a small, concrete, almost petty grievance with
named days and a clock time, ending in a plain identity twist.
Metaphor and plan-gimmick scenes (rounds 4-6) kept landing near 35%,
so round 7 returns to the round-3 shape with a completely fresh scene
and tighter wording.

WIN METHOD — three original candidates drafted in-session:

A. CHOSEN — expiry-date eulogy, eaten anyway. A petty, specific
   grievance (clock time, a date read aloud, then boiled regardless)
   with the plain identity twist last: not food, a dare.
B. REJECTED — posed with chopsticks at 8:02 for a chef-era post, left
   to go cold while he answered comments, microwaved in the packet;
   "I wasn't dinner, I was content." The content/influencer twist is
   the most over-used angle in this field; judges have seen it.
C. REJECTED — reheated three times during one call with his landlord,
   blamed at 7:53 for being soggy; "I wasn't dinner, I was the pause
   button." Pause-button is a metaphor gimmick of the kind that sank
   rounds 4-6, and the grievance (sogginess) is softer than A's.

No round 1-6 material is reused: no flavour packet, eggs, pantry,
bland, Tuesday/Friday, Maya, behind the rice, emergency/backup plan,
bank app, pot over sink, furniture, doorstop, Marcus, moving day,
tasting menu, apologised course, Nadia/Tom, 48-pack, meal-prep, or
proof he'd quit.
"""

import hashlib
import os
import stat
import sys
from pathlib import Path

# The review is assembled from five beats so the grievance always
# builds in order and the identity twist always lands last.
BEATS = (
    "One star: at 6:15 he read my expiry date aloud like a eulogy",
    "\u2014 'gone March 2024' \u2014",
    "then boiled me anyway;",
    "I wasn't food,",
    "I was a dare.",
)

ENTRY = " ".join(BEATS)

# Pinned shape of the chosen line, checked on every run. The two em
# dashes are separate whitespace tokens, so the count is 29, not 27.
PINNED_WORDS = 29
PINNED_CHARS = 134
PINNED_SHA256 = "51e30a441bb3873276b7fb5cbc0a07b8f5835428167ae4c25a2678ff9b1bd034"

# Wording burned by rounds 1-6; none of it may come back.
BANNED = (
    "flavour packet", "eggs", "pantry", "bland", "Tuesday", "Friday",
    "Maya", "behind the rice", "emergency", "backup plan", "bank app",
    "pot over", "sink", "furniture", "doorstop", "Marcus", "moving day",
    "tasting menu", "apologised", "Nadia", "Tom", "48", "meal-prep",
    "proof he'd quit", "content", "pause button", "soggy", "landlord",
)


def check(entry):
    """Fail loudly if the line drifts from its pinned, gated shape."""
    assert "\n" not in entry, "entry must be one line"
    assert entry.count(".") == 1 and entry.endswith("."), "one sentence"
    words = entry.split()
    assert len(words) == PINNED_WORDS, f"words {len(words)} != {PINNED_WORDS}"
    assert len(entry) == PINNED_CHARS, f"chars {len(entry)} != {PINNED_CHARS}"
    assert len(words) <= 32, "round 7 aims at 32 words or fewer"
    # Beats appear in order, twist last.
    pos = -1
    for beat in BEATS:
        found = entry.find(beat, pos + 1)
        assert found > pos, f"beat out of order: {beat!r}"
        pos = found
    assert entry.endswith("I was a dare."), "identity twist must be last"
    # The concrete details that carry the grievance, each exactly once.
    for detail in ("One star", "6:15", "expiry date", "eulogy",
                   "March 2024", "boiled me anyway"):
        assert entry.count(detail) == 1, f"detail {detail!r} not unique"
    digest = hashlib.sha256((entry + "\n").encode("utf-8")).hexdigest()
    assert digest == PINNED_SHA256, f"sha256 {digest} != pinned"
    lowered = entry.lower()
    for banned in BANNED:
        assert banned.lower() not in lowered, f"banned trope: {banned!r}"
    return entry


def output_path():
    """$MAKEFUN_OUTPUT_DIR/entry.txt when set, else beside main.py."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main():
    entry = check(ENTRY)
    payload = (entry + "\n").encode("utf-8")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)
    os.chmod(path, 0o644)
    # Read back byte-exact: what is on disk is what was printed.
    assert path.read_bytes() == payload, "read-back mismatch"
    assert stat.S_IMODE(path.stat().st_mode) == 0o644, "mode must be 0644"
    sys.stdout.write(entry + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
