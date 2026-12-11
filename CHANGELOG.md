# Changelog

## 0.2.1 - 2026-12-11

From two reviews that ran 0.2.0 against the live site (Imbas, Neon):

- `find` and the same-meaning check now answer for small words (one, you, who, what, can).
- A word is excused as a name only if it looks like one every time it appears.
- With a name in the line, the lint says "every other word is in the kit".
- `--strict` now counts the 280-character limit, ` / ` in a line, a `--tried` line with made-up words, and capitalised words not vouched for with the new `--names`.
- A hyphenated pair that is not in the dictionary is unknown, as it is to `/read`, and its parts are no longer listed twice.
- `fetch` checks that what came back is a kit before saying it saved one.
- A kit dated one day off is no longer called stale; the kit's date has no time zone.
- The skill says where "the site refuses very short names" comes from.
- SKILL.md carries its authors, version and source, so a copied folder still knows where home is.
- Kit guide: no dated counts, "kit.txt" instead of "this kit", names are not made-up words, and a line on backing a gloss verbatim.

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
