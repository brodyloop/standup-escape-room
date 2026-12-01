# Standup Escape Room

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

Entry for the [Standup Alibi Sprint](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101) bounty on make.fun: a program that writes a one-line excuse for missing the morning standup meeting to `/output/entry.txt`.

## The line

> My elevator decided this morning was the day to become an escape room, and I only solved it at 9:47.

## How it works

`main.py` writes the excuse — exactly one sentence, 100 characters — to `/output/entry.txt`. Nothing else: no network, no dependencies, no output-directory cleanup.

```sh
python3 main.py
cat /output/entry.txt
```
