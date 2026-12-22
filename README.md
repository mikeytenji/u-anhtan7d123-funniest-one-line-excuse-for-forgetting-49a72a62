# Funniest One-Line Excuse for Forgetting

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/mikeytenji/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/mikeytenji/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)

A tiny Python program that validates and writes a single one-line excuse
for forgetting to reply to a text. It writes the entry to `entry.txt`
inside the directory given by the `MAKEFUN_OUTPUT_DIR` environment
variable (default `/output`), creating the directory if needed.

## The entry

> My mom called to explain a dream in full cast order, and by the time she reached the credits, your text had grandchildren.

122 characters, one sentence. It is funny because everyone knows the
mom-dream phone call that cannot be escaped or shortened: she narrates
every character in order like film credits, and the forgotten text ages
so long during the call that it ends up with grandchildren. The
escalation from minutes to generations is the punchline, and the excuse
is instantly relatable.

## How it was chosen

56 initial candidates were written and compared, then 40 more revision
candidates. The earlier live entry (a spider follow-ups line) placed
#480 in round 1 and #1007 in round 2, so for the grace resubmit this
polished mom-dream line was picked: it wins clearly on relatability and
clarity, needs no setup, and lands its punchline in the final word.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

Validation runs before writing: UTF-8 round-trip, 1-200 characters,
exactly 122, a single line with no control characters, no edge or
double spaces, and exactly one terminal period.
