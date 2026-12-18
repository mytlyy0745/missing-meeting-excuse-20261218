# The Funniest Excuse for Missing a Meeting

A make.fun judged-artifact entry: one English sentence (at most 20 words)
that an employee could actually say to their boss after completely
forgetting an important meeting.

## The line

> Sorry, I rehearsed my update in the shower, the shampoo bottles demanded an encore, and walking out mid-ovation felt rude.

## What it does

`main.py` (Python standard library only, no network) writes the line plus
a trailing newline to `/output/entry.txt`, falling back to `./entry.txt`
if `/output` is not writable. It asserts the entry is a single sentence,
at most 20 words, and at most 150 characters including the newline, then
prints the line with its character and word counts.

## How to run

```sh
python3 main.py
cat /output/entry.txt   # or ./entry.txt on fallback
```
