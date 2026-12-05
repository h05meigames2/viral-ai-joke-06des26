# Viral AI One-Line Jokes

[![make.fun competition](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![make.fun rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/h05meigames2/viral-ai-joke-06des26/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![make.fun reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/h05meigames2/viral-ai-joke-06des26/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

Entry for the [make.fun bounty "Viral AI One-Line Jokes"](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee): one original one-line joke, at most 280 characters, a single line.

## The joke

> I asked an AI to roast me, and it just printed my screen time and apologized to my phone.

The setup promises a roast; the punchline is that the data alone is the roast, and the apology goes to the phone, which suffered most.

## How it works

`main.py` (Python 3 stdlib only, no network, deterministic) writes the
joke to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`).

1. The line is validated before writing: one line, 1 to 280 characters,
   not only whitespace, no tabs or control characters, no leading or
   trailing whitespace, ends with sentence punctuation.
2. It is written to `entry.txt` with mode 0644.
3. The file is re-read and verified byte-for-byte against the validated
   line, so what the judge reads is exactly what was checked.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
