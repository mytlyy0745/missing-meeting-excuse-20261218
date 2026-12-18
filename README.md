# The Funniest Excuse for Missing a Meeting

[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/mytlyy0745/missing-meeting-excuse-20261218/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/mytlyy0745/missing-meeting-excuse-20261218/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

Bounty: https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65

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
