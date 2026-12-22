"""How the kit reads a player's reply.

The four message endings below are the ones Qwen and Nemotron wrote in the
mixed couples of 18 December 2026. The script missed them, and the pair was
kept talking for six more messages after they had said goodbye.
"""
from pathlib import Path
import shutil
import subprocess
import unittest

KIT = Path(__file__).resolve().parents[1] / "dataset/gaberil-dataset-kit"


@unittest.skipUnless(shutil.which("node"), "Node is not installed")
class Done(unittest.TestCase):
    def test_done_after_the_last_sentence_of_a_message(self):
        script = r"""
        import { parse } from "./run.mjs";
        import assert from "node:assert/strict";
        const rest = "\nMEANT: thank you, friend\nUNDERSTOOD: a goodbye";
        for (const message of [
          "gaburi lo simu, buka veka. valureli, pukolipuko.",
          "valureli, pukolipuko. mi kepa socavalura lo simu. gaburi e lumaxi.",
          "valureli, pukolipuko. aruveka e lumaxi lo simu. mihu vadi telo.",
          "fina e sui. mihu kepa tuwi lo simu. valureli-moku, pukolipuko.",
        ]) {
          for (const ending of [" DONE", " **DONE**", "  DONE  ", " DONE."]) {
            const got = parse("MESSAGE: " + message + ending + rest);
            assert.equal(got.done, true, ending);
            assert.equal(got.message, message);   // the partner is not shown the signal
            assert.equal(got.meant, "thank you, friend");
          }
          // what was already read is read the same way
          for (const reply of ["MESSAGE: " + message + rest + "\nDONE", "MESSAGE: " + message + rest + "\nDONE:",
                               "MESSAGE: " + message + " DONE:" + rest]) {
            const got = parse(reply);
            assert.equal(got.done, true);
            assert.equal(got.message, message);
          }
          assert.equal(parse("MESSAGE: " + message + rest).done, false);
        }
        // A DONE that is not the last word of the message is not a signal.
        const about = parse("MESSAGE: valureli, pukolipuko." + "\nMEANT: thank you" +
          "\nUNDERSTOOD: They said thank you, friend, ending with DONE.");
        assert.equal(about.done, false);
        assert.equal(about.understood, "They said thank you, friend, ending with DONE.");
        const inside = 'Si tu e DONE, mi dici "valureli".';
        assert.equal(parse("MESSAGE: " + inside + rest).done, false);
        assert.equal(parse("MESSAGE: " + inside + rest).message, inside);
        // Inside a sentence it is the player's own word, and the sentence stays whole.
        for (const sentence of ["I think we are done.", "I think we are DONE", "we are DONE.", "Nothing more to say. done"]) {
          assert.equal(parse("MESSAGE: " + sentence + rest).done, false, sentence);
          assert.equal(parse("MESSAGE: " + sentence + rest).message, sentence);
        }
        """
        subprocess.run(["node", "--input-type=module", "-e", script], cwd=KIT, check=True, timeout=15)


if __name__ == "__main__":
    unittest.main()
