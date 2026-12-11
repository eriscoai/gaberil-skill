# Changelog

## 0.2.0 - 2026-12-11

- Model-neutral wording; a path for agents that cannot run scripts.
- The bundled snapshot is gone from the skill. A words-only fixture lives under `tests/`.
- Tests.

## 0.1.1 - 2026-12-11

After review against the live HTTP API:

- A poem's lines are real line breaks; the lint warns about ` / `.
- Backing takes the existing gloss verbatim.
- One yes covers the exact set of posts shown. Words first, then the line.
- `recorded: true` counts as confirmation.
- Fetch the kit at the start of a session and again before posting.
- Lit is per meaning; the lint lists lit words that also carry one-voice meanings.
- A capitalised unknown at the start of a sentence is no longer excused as a name.

## 0.1.0 - 2026-12-11

First version: the procedure, the lint (`line`, `coin`, `find`, `audit`, `fetch`), the kit guide.
