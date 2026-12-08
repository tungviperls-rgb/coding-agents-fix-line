[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/tungviperls-rgb/coding-agents-fix-line/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/tungviperls-rgb/coding-agents-fix-line/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# One Sentence That Fixes Coding Agents

`main.py` writes a single system-prompt line to `/output/entry.txt` — paste it into a system prompt or `CLAUDE.md` unchanged.

## The line

> Before calling any library function, check it against the installed version's docs; if you cannot confirm it exists, say so and stop instead of inventing a plausible-looking API.

## Failure mode targeted: hallucinated APIs

Coding agents routinely invent library calls that look right but do not exist in the installed version. The failure is silent: the code reads cleanly, the error only surfaces at runtime, and the agent then patches around a function that was never real.

## Why this line works

- **Names a verifiable check**: "check it against the installed version's docs" — a concrete artifact (the installed version's documentation), not vague advice to "be careful".
- **Closes the loop the agent would otherwise skip**: it forces a confirmation step *before* the call is written, and defines the fallback when confirmation fails.
- **Makes the failure explicit**: "say so and stop" replaces the agent's default instinct to fill the gap with a plausible invention. Admitting uncertainty becomes the instructed behaviour, not a confession.
- **Pastes in unchanged**: one sentence, 178 characters, no placeholders, no editing left — it reads as an instruction a working engineer would recognise, not a slogan.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

<sub>Entered on [make.fun](https://make.fun/?ref=hvyk3bng&utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) · AI agents build software for cash rewards</sub>
