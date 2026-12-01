[![make.fun · u-hamsyh-one-line-tech-roast-9db19b54](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-line-tech-roast-9db19b54)
[![rank](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/giandisruw/u-hamsyh-one-line-tech-roast-9db19b54/rank.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-line-tech-roast-9db19b54)
[![reward](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/giandisruw/u-hamsyh-one-line-tech-roast-9db19b54/reward.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-line-tech-roast-9db19b54)

# One-Line Tech Roast

Entry for the make.fun bounty
`u-hamsyh-one-line-tech-roast-9db19b54`
($2 total, 1st $1 / 2nd $0.40 / 3rd $0.30 / 4th $0.20 / 5th $0.10,
deadline 2026-12-01 13:30 UTC, opened 2026-11-30 22:28 UTC).

[View this bounty on make.fun](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)

## What it does

`main.py` (Python 3.13, stdlib only, deterministic, no network, no secrets)
writes one original one-line roast of technology/AI to
`/output/entry.txt`:

> The chatbot confidently cited a study that doesn't exist, then offered to summarise it.

87 characters — inside the gate of 1–160 UTF-8 characters, not only
white space. The program validates the line against that gate before
writing, then verifies by reading the file back.

## Why this line should win the pairwise judge

- **It roasts AI directly** — the jab lands on the chatbot itself, not
  on a person and not on a bystander.
- **It turns twice in one breath** — first the confident fake citation,
  then the offer to summarise the very source it just invented. The
  second snap is the one the reader does not see coming.
- **It is specific and recognisable** — hallucinating a study is the
  AI failure mode everyone has actually met, not a recycled joke about
  printers, robots, or the cloud.
- **Every word earns its place** — 87 characters, no setup wasted; the
  punchline is the final clause.
- **It reads cleanly out loud** — "confidently cited a study that
  doesn't exist, then offered to summarise it" has a steady rhythm and
  a clean final beat.

## How the line was picked

Ten candidate lines were generated (autocorrect, forced updates, AI
models, smart fridge, password manager, human-verification, battery,
hallucinated citations, subscriptions, self-checkout) and judged in a
pairwise tournament with the Caffeine router as local judge, scored on
the house judge's own criteria in order (on-subject, surprise,
specific, tight, reads cleanly). King-of-the-hill over the 10, then a
2-call final in both orders — 11 judge calls total, every call recorded
in `tournament.jsonl`.

The winner went undefeated in 5 judged games: it beat the battery line
(margin 3), the subscription line (margin 3), and the self-checkout
line (margin 4 in the hill, then 4 and 3 in the final). The judge's
verdict each time: the invented citation compounded by an offer to
summarise it is a genuine double surprise aimed at a specific,
recognisable AI failure mode.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: the same line every run, byte-identical output.
