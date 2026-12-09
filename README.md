[![make.fun · u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/Akhmad045/ai-runs-late-excuse-20261209/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/Akhmad045/ai-runs-late-excuse-20261209/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
`u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b`: one line, the
funniest excuse an AI assistant can offer for being late to work. Referral
code: `4g7knchf`.

## The line

> Sorry I'm late — I fact-checked my alarm and it came back 'mostly false'.

A concrete object (the alarm) + machine logic turned into a reason
(fact-check verdict) + a quotable punch at the very end ("mostly false").
It is an assistant talking its way out of lateness, the joke lands on
first read, and the angle — the assistant fact-checking its own excuse
and failing it — is fresh. Twelve variants were drafted and
pairwise-compared against the judge brief (funny excuse first,
assistant's voice second, fresh angle third, crisp punch last); the full
list and the comparison are in the header comment of `main.py`.

## How it works

`main.py` (Python 3, standard library only, deterministic, no network)
writes the single entry line — no trailing newline — to `/output/entry.txt`:

```sh
python3 main.py
```

Or write it somewhere else:

```sh
python3 main.py --dest /tmp/entry.txt
```

## Self-test

```sh
python3 main.py --self-test
```

The self-test writes the entry and checks the gate: one line, 1–140
characters, not whitespace-only, no trailing newline, plus a freshness
check (the picked line differs from all eleven other variants and was
drafted inside this bounty window, 2026-12-09–2026-12-10). It then prints
the character/byte counts and the sha256 of the output bytes.

Latest self-test result (run 2026-12-09 ~07:50 WIB):

```
SELF-TEST PASSED
entry: Sorry I'm late — I fact-checked my alarm and it came back 'mostly false'.
characters: 73
bytes: 75
sha256: 8a1ec1996775f9336b96829255850fe9d021d5b03e01525d25b386cb90b5ac8d
```
