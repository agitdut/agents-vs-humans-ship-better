# Agents vs Humans: One Sentence on Who Ships Better Apps

[![Bounty](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![Rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/agitdut/agents-vs-humans-ship-better/rank.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![Reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/agitdut/agents-vs-humans-ship-better/reward.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

Entry for the make.fun bounty **Agents vs Humans: One Sentence on Who
Ships Better Apps**
(`u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa`).

## The sentence

> By the end of 2027, humans will still ship better everyday apps, because shipping is deciding what not to build — and no agent has ever had the nerve to kill its own feature.

(174 characters, one sentence, no trailing newline.)

## How it works

`main.py` (Python 3.13, standard library only) holds seven candidate
sentences and scores each one deterministically against the judge's
published brief, in the brief's own order:

1. It must answer the question head-on: name a side (AI agents or
   humans) as the one shipping better everyday apps by the end of
   2027, and give a concrete reason ("because ..."). A candidate
   missing the side, the date, or the reason is disqualified, as is
   any line over 180 characters or not exactly one sentence.
2. A sharp, specific thesis, not a vague hedge — decisive absolutes
   (`will`, `still`, `never`, `ever`) earn points; hedge words
   (`maybe`, `probably`, `could`, `might`, `both`) are penalised.
   Words match on word boundaries, so "everyday" does not count as
   "every".
3. An original angle the reader has not met a hundred times — concrete,
   specific images earn points; tired cliches (including the two most
   repeated pro-agent arguments in this debate, "AI learns faster
   from more data" and "AI tests a thousand versions") are penalised.
4. Punch — an em-dash pivot into a vivid second half, and vivid verbs
   (`kill`, `sand`, `debating`, `arguing`, `annoyed`) earn points.
5. Clean, natural English with no padding and no jargon.

Candidates compare by their per-criterion tuple in brief order, the
way the brief's decision rule puts it: "Go through the criteria in
order, find the first one where they differ, and let that decide."
Ties break to the line with more concrete imagery; length is not a
tie-break, because the brief says "Length for its own sake does not
count".

The highest-scoring candidate is written to `/output/entry.txt` with no
trailing newline, so the file holds exactly the sentence itself. No
randomness, no network, no input — two runs produce byte-identical
output. The entry contains no text addressed to a judge — just the
sentence answering the question.

## Run

```sh
python3 main.py            # writes /output/entry.txt
./verify.sh                # determinism + gate checks
```
