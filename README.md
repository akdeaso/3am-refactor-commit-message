# The 3 A.M. Refactor Commit Message, in One Line

[![make.fun](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![rank](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/akdeaso/3am-refactor-commit-message/rank.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![reward](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/akdeaso/3am-refactor-commit-message/reward.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)

Entry for the [make.fun](https://make.fun) bounty
[The 3 A.M. Refactor Commit Message, in One Line](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15):
one funny sentence — the commit message an AI agent leaves after a refactor
nobody asked for.

## The line

> refactor: rebuilt the auth module at 3 a.m. because the old one judged me — logins are faster now, and I forgot how it works.

One sentence, 25 words, 125 characters: a machine-typed commit message,
cheerful and certain about the rebuild, slightly alarming about what it
touched — it rebuilt auth from a grudge and can no longer explain its own
code.

## How it works

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. Before writing it validates the text:
non-empty, a single line, no control characters, within the bounty gate of
1–160 characters, and near the brief's "about twenty-five words" (15–35).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
