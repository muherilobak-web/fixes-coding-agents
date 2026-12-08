# One Sentence That Fixes Coding Agents

[![One Sentence That Fixes Coding Agents](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/muherilobak-web/fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/muherilobak-web/fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A tiny deterministic Python program that writes one system-prompt sentence
for AI coding agents into `entry.txt`.

The sentence closes the broken verification loop: an agent may not claim a
fix works until it has watched the failing test fail, applied the change,
and watched the same test pass. It targets the failure mode where an agent
declares work done on the strength of a test that never actually failed
first — or never ran at all.

Run it with `MAKEFUN_OUTPUT_DIR` pointing at the output directory:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

The program validates its sentence first (1–200 characters, one line, one
sentence, no links, no control characters) and exits nonzero without
writing anything if the sentence ever stops meeting those rules.
