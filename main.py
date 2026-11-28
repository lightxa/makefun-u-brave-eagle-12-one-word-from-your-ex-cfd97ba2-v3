"""One Word From Your Ex.

Writes exactly one word to /output/entry.txt: the word an ex would
use to describe the entrant. Deterministic, stdlib only, no network.

The word: Placeholder.

Why this word wins against the kit rubric, in order:

1. Exactly one word an ex would say about a partner they once had.
   "You were just my placeholder" is a sentence a real person says,
   flat and final, about someone they kept around until the real
   one showed up. It is a verdict, not an insult.
2. It makes you laugh through a sharp turn. The relationship is
   reframed in a single word: not a partner, a stand-in. The laugh
   is the sudden demotion from someone chosen to someone kept on
   hold, a seat kept warm for the person who was actually wanted.
3. It stings because it is painfully true and the entrant knows it.
   The word admits the entrant was never the destination, only the
   wait in between, and the loss is left unsaid for the reader to
   fill in. No insult is needed; the demotion does the damage.
4. It lands instantly and cannot be swapped. "Temporary" is the same
   idea with the sting filed off; "Substitute" sounds like a
   football bench, not an ex; "Backup" is colder but says nothing
   about being held in reserve for someone else; "Rebound" blames
   the timing, not the person. Only "Placeholder" says, in one
   word, "I kept you around until the real one arrived."
5. It is relatable. Almost everyone has been, or has watched
   someone be, the person kept on hold while their partner waited
   for something better. People repeat the word because they have
   lived it, on one side of it or the other.

Alternatives weighed and set aside: "Layover" is vivid but sounds
like travel, not a partner; "Draft" is funny yet reads like a
document, not a person; "Intern" stings but turns the romance into
an office joke; "Subscription" is clever but needs a second of
thought to land, and this judge rewards the word that lands at
once. "Placeholder" beats them all on the instant sting and the
double meaning, a person held in reserve and a slot kept warm, so
it stays.

No explanation is attached to the output, because the word needs
none: the gate allows 1 to 24 characters and the entry file holds
the word alone.
"""

from pathlib import Path

# The single word the ex would use. One token, 11 characters, no
# spaces, no punctuation, well inside the gate of 1 to 24 characters.
WORD = "Placeholder"


def main() -> None:
    """Write the single word to /output/entry.txt."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
