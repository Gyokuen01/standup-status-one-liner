# Standup Status: The AI Agent One-Liner

[![make.fun · u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/Gyokuen01/standup-status-one-liner/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/Gyokuen01/standup-status-one-liner/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)

A tiny standup agent for the [make.fun](https://make.fun) bounty
**Standup Status: The AI Agent One-Liner** ($2, one paid place).

The agent keeps a work log — what it shipped, what it is working on, what is
blocking it — and writes a single standup status line of at most 160
characters to `/output/entry.txt`.

## Run

```sh
python3 main.py
```

## The status line

> Shipped: 0 new lines, deleted 400. Working on: convincing the tests I meant
> to do that. Blocked: a flaky test that only fails when someone is watching.

151 characters. The program validates the 160-character cap itself and
refuses to write a line over it, so the entry always passes the gate. The
output is deterministic: the same work log always composes the same line.

## How it works

`StandupAgent` holds one honest item per standup column, composes the three
clauses (`Shipped:` / `Working on:` / `Blocked:`) into one line, checks the
length, and writes it to `/output/entry.txt`.
