#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps — entry program.

Writes one sentence to /output/entry.txt (or to the path given as the
first argument, for local checks).

The program holds a fixed list of candidate sentences and scores each
one deterministically against the judge's published brief, most
important first:

  1. It must answer the question head-on: name a side (AI agents or
     humans) as the one shipping better everyday apps by the end of
     2027, and give a concrete reason ("because ..."). A candidate
     missing the side, the date, or the reason is disqualified, as is
     any line over 180 characters or not exactly one sentence.
  2. A sharp, specific thesis, not a vague hedge: decisive words
     ("will", "still", "never", "every") earn points; hedge words
     ("maybe", "probably", "could", "might", "both", "together") are
     penalised.
  3. An original angle the reader has not met a hundred times: concrete,
     specific images (taps, interviews, nerve, rough edge, breakfast,
     sprint planning) earn points; tired cliches ("never sleep",
     "24/7", "around the clock", "at scale") are penalised.
  4. Punch: an em-dash pivot into a vivid second half, and vivid verbs
     (kill, sand, debate, argue, annoyed) earn points.
  5. Clean, natural English with no padding and no jargon: jargon
     ("leverage", "synergy", "optimize", "cutting-edge") and a thicket
     of commas are penalised.

The highest-scoring candidate wins, scored as a per-criterion tuple in
the brief's own order (sharp thesis, originality, punch, clean English)
and compared lexicographically — the brief's decision rule is "go
through the criteria in order, find the first one where they differ,
and let that decide". Ties break first to the line with more concrete
imagery, then to the shorter line, then to the earliest in the list.
No randomness, no network, no input: two runs produce byte-identical
output.

The winning sentence is written with no trailing newline, so the file
holds exactly the sentence itself: 1-180 characters of UTF-8, not only
whitespace. The entry contains no text addressed to a judge — just the
sentence itself.
"""

import os
import re
import sys

OUTPUT_PATH = "/output/entry.txt"

# Candidate sentences. Every line is exactly one sentence, <= 180
# characters, takes a side (agents or humans), names the end of 2027,
# and gives a concrete reason with "because". No text addressed to a
# judge — just the sentence answering the question.
CANDIDATES = [
    # a — agents win: learning from real usage, overnight.
    "By the end of 2027, AI agents will ship better everyday apps "
    "because they learn from a million real taps overnight while "
    "humans are still debating last week's user interviews.",
    # b — humans win: shipping is deciding what not to build.
    "By the end of 2027, humans will still ship better everyday apps, "
    "because shipping is deciding what not to build \u2014 and no "
    "agent has ever had the nerve to kill its own feature.",
    # c — agents win: testing a thousand versions against real users.
    "By the end of 2027, AI agents will ship better everyday apps "
    "because they can test a thousand versions against real users "
    "while a human team is still arguing over one.",
    # d — humans win: taste is knowing which rough edge to keep.
    "Humans will ship better everyday apps by the end of 2027 because "
    "taste is knowing which rough edge to keep \u2014 and agents sand "
    "every edge down to the same smooth nothing.",
    # e — agents win: the fix ships the hour the bug appears.
    "By the end of 2027, AI agents will ship better everyday apps "
    "because they ship the fix the hour a bug appears, while humans "
    "ship it after the sprint planning meeting.",
    # f — humans win: the best apps are built by people who are annoyed.
    "By the end of 2027, humans will ship better everyday apps because "
    "the best apps are built by people annoyed by the same small thing "
    "every day \u2014 and agents are never annoyed.",
    # g — agents win: every complaint becomes a shipped fix by breakfast.
    "By the end of 2027, AI agents will ship better everyday apps "
    "because every user complaint becomes a shipped fix before "
    "breakfast, while human teams file it under next quarter.",
]

SIDES = ("ai agents", "humans")

# Decisive absolutes mark a sharp, unhedged thesis (criterion 2):
# "will", "still", "never", "ever" ("no agent has EVER had the nerve").
DECISIVE_WORDS = ("will", "still", "never", "every", "ever")

HEDGE_WORDS = (
    "maybe", "probably", "could", "might", "perhaps", "both",
    "together", "in some ways",
)

# Concrete, specific images — the opposite of a generic claim.
CONCRETE_WORDS = (
    "taps", "interviews", "overnight", "million", "thousand",
    "versions", "arguing", "debating", "nerve", "feature",
    "rough edge", "sand", "smooth nothing", "bug", "sprint",
    "annoyed", "small thing", "breakfast", "complaint",
    "next quarter",
)

CLICHES = (
    "never sleep", "24/7", "around the clock", "at scale",
    "faster than ever", "superhuman",
    # The two most repeated pro-agent arguments in this exact debate,
    # as the mock judge called them out: "AI learns faster from more
    # data" and "AI tests a thousand versions while humans argue over
    # one". Concrete words, but a familiar angle — criterion 3 counts
    # the angle, not the vocabulary.
    "learn from", "test a thousand versions",
)

VIVID_VERBS = (
    "kill", "sand", "debating", "arguing", "annoyed", "file it",
)

JARGON = (
    "leverage", "synergy", "optimize", "utilize", "cutting-edge",
    "paradigm", "seamless",
)


def _has(low, term):
    """True when term appears as a whole word (or whole phrase).

    Word-boundary matching, so "everyday" does not count as "every"
    or "ever": every candidate says "everyday apps", so counting it
    would inflate every score equally and hide real differences.
    Multi-word phrases match as substrings.
    """
    if " " in term:
        return term in low
    return re.search(r"\b" + re.escape(term) + r"\b", low) is not None


def score(line):
    """Score one candidate against the judge's brief, in brief order.

    Returns None when the line fails criterion 1 outright: not exactly
    one sentence, over 180 characters, no side named, no end of 2027,
    or no concrete "because" reason.

    Otherwise returns a per-criterion tuple (sharp, original, punch,
    clean) mirroring the brief's own decision rule: "Go through the
    criteria in order, find the first one where they differ, and let
    that decide." The tuple compares lexicographically, so a sharper
    thesis beats a punchier line, exactly as the judge weighs them.

    sharp: decisive words minus hedges (criterion 2).
    original: concrete images minus tired cliches (criterion 3).
    punch: em-dash pivot plus vivid verbs (criterion 4).
    clean: minus jargon and comma thickets (criterion 5).
    """
    if not 1 <= len(line) <= 180:
        return None
    if not line.strip():
        return None
    # Exactly one sentence: a single terminal period, no other periods.
    if line.count(".") != 1 or not line.endswith("."):
        return None
    low = line.lower()
    # 1. Answers head-on: a side, the date, and a concrete reason.
    if not any(_has(low, s) for s in SIDES):
        return None
    if "2027" not in line:
        return None
    if not _has(low, "because"):
        return None

    sharp = sum(1 for w in DECISIVE_WORDS if _has(low, w))
    sharp -= 3 * sum(1 for w in HEDGE_WORDS if _has(low, w))
    original = sum(1 for w in CONCRETE_WORDS if _has(low, w))
    original -= 3 * sum(1 for c in CLICHES if _has(low, c))
    punch = 0
    if "\u2014" in line:
        punch += 2
    punch += sum(1 for v in VIVID_VERBS if _has(low, v))
    clean = 0
    clean -= 3 * sum(1 for j in JARGON if _has(low, j))
    if line.count(",") > 2:
        clean -= 1
    return (sharp, original, punch, clean)


def concrete_count(line):
    """How many concrete-image words a line carries (criterion 3)."""
    low = line.lower()
    return sum(1 for w in CONCRETE_WORDS if _has(low, w))


def pick_winner():
    """Return (line, score) of the best candidate, deterministically.

    Candidates compare by their per-criterion tuple in brief order;
    ties break to the line with more concrete imagery. Length is NOT
    a tie-break: the brief says "Length for its own sake does not
    count", so a still-tied pair goes to the earliest in the list.
    """
    best = None
    for line in CANDIDATES:
        s = score(line)
        if s is None:
            continue
        key = (s, concrete_count(line))
        if best is None or key > best[0]:
            best = (key, line, s)
    if best is None:
        raise SystemExit("no valid candidate")
    return best[1], best[2]


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else OUTPUT_PATH
    line, _points = pick_winner()
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
