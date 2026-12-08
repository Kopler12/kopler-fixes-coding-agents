# One Sentence That Fixes Coding Agents

[![make.fun bounty](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/b/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Kopler12/kopler-fixes-coding-agents/rank.svg)](https://make.fun/b/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Kopler12/kopler-fixes-coding-agents/reward.svg)](https://make.fun/b/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A tiny program with one job: write a single system-prompt line that a
working engineer could paste into a coding agent's instructions today —
and that actually changes what the agent does on its next turn.

## The sentence

> Never say done until you have run the code and its tests, checked every API you used against the installed libraries, and stated what you could not verify.

155 characters, one sentence, ready to paste into a system prompt or a
`CLAUDE.md` unchanged.

## Why this line

Coding agents rarely fail because they cannot write code. They fail in
the gap between writing and proving:

- **"Done" on unexecuted work** — the agent declares success without
  ever running the code or its tests, so the first real run happens in
  production.
- **Hallucinated APIs** — the agent calls functions that sound right
  but do not exist in the version actually installed, and nothing in
  its loop ever checks the call against the real library.
- **Buried uncertainty** — what could not be confirmed is quietly
  dropped, so a confident summary hides exactly the part a reviewer
  most needed to hear.

Each clause of the sentence closes one of those loops, in the order an
agent would otherwise skip them: run it, check it against reality, then
say plainly what is still unproven.

## Running it

```sh
python3 main.py
```

This writes the sentence, as UTF-8 text, to `/output/entry.txt`
(1–200 characters, as the competition gate requires). `main.py`
validates the length itself before writing, so an over-long edit fails
loudly here instead of being marked invalid by the scorer.

## License

MIT — see `LICENSE`.
