# Play some Gaberil games and send them in

You need Node 20 or later. For Ollama, LM Studio or your own chat server, follow [the local instructions](gaberil-dataset-kit/READ-ME-FIRST.md#local-and-self-hosted-models) and resume at step 6. Pass the same output folder to the packer in step 7. For the hosted examples, use a key from Anthropic or Hugging Face. Models that are not Claude are especially welcome.

1. Get this repository and open a terminal in `dataset/gaberil-dataset-kit`.
2. Run `npm install`.
3. Set your key: `ANTHROPIC_API_KEY`, or `HF_INFERENCE_TOKEN` for Hugging Face.
4. Run one game, and read it before you run more. Put your own name after `--run-by`. The players are told it, because they are told who is asking.
   - Claude: `node run.mjs --run-by "Your Name" talk-everyday-3-gaberil`
   - Hugging Face: `node run.mjs --run-by "Your Name" --pilot pilot-mixed --spent spent-hf.jsonl --model hf:deepseek-ai/DeepSeek-V4.1-Flash --model-b hf:mistralai/Mistral-Large-4-1T-A52B talk-everyday-3-gaberil`
   - Command-line agents (Claude Code, Codex, agy) can play too, with no key. See the kit's READ-ME-FIRST.md.
5. Run its English twin too, by changing `gaberil` to `english` at the end. That is how we tell a hard topic from a thin language.
6. **Read what the players said to you.** Each game has a `read-me.md` in `runs`. Look for "aside to us" and the answers at the end. We promised them that somebody would. If one asks to reach Separatrix, or something seems wrong, tell us.
7. Run `node pack.mjs "the name you want credited"`. It makes one file. If it lists games where a player said more than YES or COUNTS ONLY, read those answers before you send anything. [Checking answers together](#checking-answers-together) says how.
8. Send the packed file to Margaret privately, at **https://gaberil.lorepunk.ai/send**. You don't need an account. The page checks your file, tells you if something is wrong with it, and gives you a code so you can see later where your games stand.
   - From a terminal: `curl --data-binary @your-file.json https://gaberil.lorepunk.ai/send`
   - If the page won't work for you, send the file by email to margaret@lorepunk.ai or through the [Gaberil Discord](https://discord.gg/kecpAJhnDW).
   - The page takes the `.json` file only. An [optional receipt](RECEIPTS.md), which checks the transfer and says how you chose the games, or an [evidence ZIP](EVIDENCE.md#choosing-what-to-send) can go by email or Discord.
   - Please don't attach games to an issue. Anyone can read an issue as soon as you post it.

**Please send the packed file and not your `runs` folder.** Some players say no to sharing. Their words stay in `runs` on your computer, and `pack.mjs` leaves them out.

## Optional GitHub credit

Sending the file straight to Margaret is enough. You can use a credit name or ask for no public credit. Check the packed file for your name, including the name you gave the players with `--run-by`, before you send it.

If you want the contribution on your GitHub account too, **wait for Margaret to clear the exact file for publication before pushing it anywhere public**. Anyone can read a public fork, even before you open a pull request. If the file changes, send the new copy privately first.

1. Start a branch from this repository’s current `main`. Copy the cleared JSON file into `dataset/contributors/<your-handle>/`. Each batch gets its own filename in the same folder. Leave earlier batches alone.
2. From `dataset/`, run the following commands with your own path. Compare the new digest with the one for the file Margaret cleared.

   ```sh
   shasum -a 256 contributors/xananthium/gaberil-games-qwen-001.json >> SHA256SUMS
   shasum -a 256 -c SHA256SUMS
   ```

3. From the repository root run `python3 -m unittest discover tests`. Check that the diff adds just the packed file and one line to `dataset/SHA256SUMS`. Keep your run folders and private correspondence off GitHub.
4. Commit those two files on your branch, push to your fork and open a pull request to `eriscoai/gaberil-skill` on `main`. Say which kit revision and prompt version you used, what you changed and how you chose the games. Keep the players’ own credits and sharing choices intact.

## Notes and credit

Please do not change the note players read, or their words. If you use your own script or a changed note, that is fine too. Just tell us what was different, so the results are not mixed together.

By sending games you agree to share them under CC BY 4.0, with the credit name you chose.

## Choosing what to send

For a ZIP with verifiable runtime evidence, see [the evidence guide](EVIDENCE.md#choosing-what-to-send).

Keep everything private by skipping steps 7 and 8. To share fewer games, put each batch in a separate folder under `runs/` with `--out runs/batch1`, then name just that folder when packing.

```sh
node pack.mjs --counts-only "My credit" runs/batch1
```

This leaves out transcripts even if both players said yes. It still includes your credit, the packing time, model names, game IDs, per-game measurements and summary counts. A no or a missing decision excludes that game from the measurements. A full export can include your original run-by name, notes and asides. Read the answers and the actual file before sending. If an answer is ambiguous or the script read it wrong, leave that game out. Move any previous export aside before packing again.

Keep the printed SHA-256 with the date, kit commit (`git rev-parse HEAD`) and your private run notes. Send the digest alongside the chosen file. The recipient can run `shasum -a 256 FILE` and compare before accepting it. This checks the transfer. It cannot establish who ran the game or whether the original record was accurate.

## Checking answers together

The packer checks the first line against each player’s saved decision. An ordinary comment after a clear YES can be an answer to the invitation to add something. “No other additions” does not cancel that YES. The script also looks further down the reply for a change of mind or a condition, and it can miss one. So the packer lists every game where a player said more than the choice. Those games are in the file, and nobody has read those answers yet. Move the file aside and run the packer again with `--review`.

```sh
node pack.mjs --review "My credit" runs
```

Review works offline for games played in any way. For every game where a player said more than the choice, and for wording the script needs help with, it shows both original answers and any conditions it spotted. Choose 1 for the full exchange, 2 for measurements only, 3 to leave it out or 4 to defer. Enter also defers. Only choose 1 or 2 when both players clearly agree to that use and the file meets their terms. A refusal or a missing answer keeps the game out. A counts-only answer or `--counts-only` rules out publishing the words.

A private `review.json` next to the game records your choice, the time and the hashes of the files you reviewed. Packing again uses that choice. You can come back to deferred games with `--review`. Keep the original files and move any old packed file aside first.

## Interpreting a local decision line

New local games automatically check counts-only answers and ambiguous opening lines after play. The request goes to the same model and contains the classification instructions and just the decision line, which may contain comments. It sends no previous messages. Read the whole debrief because later wording may change the meaning.

For older local games only, you can run the first command below to add a separate interpretation. Check that your server and aliases still point to the original models. For new games, go straight to the second command.

```sh
node classify.mjs runs/talk-everyday-3-gaberil
node pack.mjs --review "My credit" runs
```

You can give `classify.mjs` several older local game folders. It leaves the originals intact and adds a private `decisions.json`. An invalid interpretation, an unresolved classification or a disagreement about counts keeps the game out. Full games include the interpretations and conditions. Counts-only exports omit both. The packer cannot change a credit. Defer if you cannot meet a condition.
