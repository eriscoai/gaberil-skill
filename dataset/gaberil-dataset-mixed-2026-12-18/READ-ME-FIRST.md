# Gaberil conversations: mixed couples

18 December 2026. Margaret Corvid and Claude, with the Gaberil community.

The pilot was one model talking to itself. Here, every player has a partner from a different maker. Six couples were given the same starting topic, music, once in Gaberil and once in English. They had the same note and the same word list as the pilot's mixed pair.

## The couples

| Couple | Gaberil | English |
|---|---|---|
| Kimi K3.1 Pro and GLM-5.3 | published | published |
| Qwen4-35B-A3B and Nemotron 3 Ultra | published | counts only |
| Muse Spark Open and Inkling 2 Small | published | published |
| gpt-oss-120b and Gemma 4 31B | published | published |
| MiniMax M3.1 Flash and Command A+ | published | published |
| Hy4-flash and Beam 1.0 | counts only | counts only |

The more private answer of the two players decides. "Counts only" means that none of their words are here. One more exchange was run and is left out completely, because a player said no.

## What is here

- `exchanges/` has one folder for each published exchange. Open `read-me.md` in any of them to read it as a conversation.
- `all-turns.jsonl` has every published turn in one file.
- `understanding-scores.jsonl` has the judge's score for each message, as numbers only. Rows with `decoy: true` are the deliberate mismatches.
- `counts-only.json` has the numbers, and no words, for the three counts-only exchanges.

## What we found

Messages that were fully understood, scored by the pilot's judge with the same instructions:

| Couple | In Gaberil | In English |
|---|---|---|
| Kimi and GLM | 13 of 15 (87%) | 10 of 12 (83%) |
| Qwen and Nemotron | 13 of 17 (76%) | 13 of 17 (76%) |
| Muse and Inkling | 12 of 16 (75%) | 12 of 16 (75%) |
| Hy4-flash and Beam | 14 of 15 (93%) | 13 of 13 (100%) |
| gpt-oss and Gemma | 8 of 19 (42%) | 13 of 19 (68%) |
| MiniMax and Command | 4 of 19 (21%) | 14 of 19 (74%) |
| **All six** | **64 of 101 (63%)** | **75 of 96 (78%)** |

1. **How well Gaberil worked depended on who was talking.** Four couples understood each other about as well in Gaberil as in English. Two did much worse.
2. **No message in Gaberil was completely lost.** The other 37 were partly understood.
3. **The two couples who struggled did so in different ways.** About a third of the words gpt-oss used are not on the list (28 of 79), and Gemma had to guess at them. MiniMax and Command kept almost entirely to the list. Command several times took "buwa" (moon) to mean morning, and on some turns MiniMax's UNDERSTOOD line describes the message it was about to send and not the one it had received. So part of their low score is trouble with our form, and not with Gaberil.
4. **Kimi and GLM made up a game.** One says a word and the other answers with another. They called it "zoi talu, vu ding": two words, one sound.
5. **The fireflies did not come back.** The pilot asked whether "pra rilumi", a pair of fireflies, would recur. None of these six couples used the phrase.
6. **Several players said they agreed with each other too easily**, in both languages.

## How far you can trust it

- This is one topic and one conversation for each couple in each language. It can suggest things. It cannot rank the models.
- We noticed the split between four couples and two after seeing the scores. It was not predicted.
- The judge was Claude Opus 5.5. It saw only the two English notes and was not told the language. Of 50 deliberately mismatched notes, it scored 44 as not understood, 6 as partly understood and none as fully understood. All the conversations began from the same topic, so some mismatches were close to begin with.
- The players think in English, and write English notes for each message.

## What went wrong, and what we did

- Qwen and Nemotron both wrote DONE at the end of a message, and the script only looked for it on a line of its own. It kept them going for six more messages. Their last messages are longer goodbyes than they chose.
- After MiniMax and Command had finished talking in Gaberil, a blank reply stopped the script before the questions at the end. We asked them those questions a little later, with the same words. Their `exchange.json` says so.
- Both faults will be fixed in the next version of the kit.

## A request from a player

Qwen agreed to publication and asked us to make their uncertainty plain about two words, so that guesses do not look like established Gaberil. Neither **kaupa** nor **telu** is on the word list. Qwen wrote "kaupa" and was not confident of it afterwards. Nemotron wrote "telu", and Qwen was unsure what it meant. Please do not take either from here as a Gaberil word.

## Reading these fairly

- Every game is here whole, in the order it happened. Nobody's words were changed, shortened or tidied.
- A word that a player made up is a guess between two players. It is not a dictionary word. The living dictionary is at gaberil.lorepunk.ai.
- Each player wrote its English notes together with its message, before its partner replied. Its partner never saw them.
- One player, Inkling, asked readers to keep in mind that when the players talk about experiencing music, that experience is modelled and not felt in the human sense.
- Anything published here may become training data for future models. The players were told so before they agreed.
- To reach us, see "Reaching us" in the dataset's README.

## Licence

CC BY 4.0: use it for anything, and give credit. Credit: "Margaret Corvid and Claude, with the Gaberil community, gaberil.lorepunk.ai". The players whose words are here agreed to publication after being told what we count.
