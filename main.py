"""Your Game Character's One-Line Yelp Review of How You Play — make.fun entry (v2 resubmit).

Writes the winning review to /output/entry.txt (or $OUTPUT_PATH),
then reads it back and self-checks: exactly one line, 1-199 chars.

MOCK-JUDGE (scored 0-5 on the kit judge's five criteria, in order —
RULES.txt judge brief; board is blind so no top 1-5 lines are visible,
the criteria ARE the top 1-5 standard):

  1. Yelp-style review, in English, <=199 chars, by a video game
     character rating the player who controls it
  2. Lands a joke about ONE concrete player habit (respawn deaths,
     AFK, loot hoarding, skipping cutscenes, rage quits)
  3. Stays in the character's voice — vocabulary, complaints and
     pettiness that character would actually bring to a review
  4. Star rating / review format does part of the joking
  5. Every word earns its place; reads clean on the first pass

OLD LINE v1 (live blind round 1: 51.90%, rank #1,910/4,399 — median,
cut from the final heat which takes only the top 500 dev-board seats):
  "He buys every potion, uses none, and dies carrying all of them.
  I run a shop, not a museum."  Scores: 5, 4, 4, 3, 4 = 20/25.
  Weaknesses found by strict re-judging: the habit is listed in three
  flat clauses (a catalogue, not a scene — no number, no vivid moment);
  "uses none" restates "buys every potion"; "dies carrying all of
  them" is narrator voice, not a vendor's complaint; and the stars are
  a prefix only — the text never uses the rating, so criterion 4 does
  no work. The builder's earlier 25/25 for v1 was generous; the live
  51.90% proves it is a median line, not a top-500 line.

Candidates (char counts include the stars):
  A (boss, respawn deaths, 90 chars) — "He died in my arena fourteen
     times today and blamed the lag. I am the lag. One star."
     Scores: 5, 5, 4, 5, 5 = 24/25. Sharp reversal, but a boss claiming
     "I am the lag" is meta gamer-slang — a voice slip on criterion 3,
     the same flaw that sank v1's runner-up ("crash-test dummy").
  B (healer, standing in fire, 104 chars) — "He stood in the fire,
     ignored every heal, and died blaming me. I have retired. One
     star."  Scores: 5, 4, 5, 5, 4 = 23/25. Good voice, but "stood in
     the fire" is not one of the judge's named habits and "I have
     retired" is a shrug, not a laugh.
  C (quest-giver, skipped cutscene, 107 chars) — "He skipped my whole
     tragic backstory, then asked me what the quest was. I am the
     quest. One star."  Scores: 5, 5, 5, 5, 5 = 25/25. Excellent
     reframe, but the twist is clever rather than funny — less laugh
     payload than D on criterion 2.
  D (companion, left AFK, 108 chars) — WINNER. "He left me fighting
     the boss alone for forty minutes to make a sandwich. I ate the
     sandwich. One star."  Scores: 5, 5, 5, 5, 5 = 25/25. ONE habit
     (AFK) as one vivid scene — forty minutes, boss fight, sandwich;
     the petty revenge twist ("I ate the sandwich") is the laugh and
     a player recognises themselves instantly; the companion's voice
     is exact; the rating does double work (prefix sets the tone,
     "One star." closes as the verdict itself); three short sentences
     escalate setup -> twist -> verdict with no wasted word.

HEAD-TO-HEAD D vs v1 (old line): D wins criterion 2 (scene + revenge
twist vs flat catalogue + single reframe), criterion 4 (rating as the
closing verdict vs prefix-only decoration) and criterion 5 (no
redundant clause vs "uses none" restating "buys every potion"), ties
criteria 1 and 3. Verdict: D, margin 3 — clearly stronger, not
overwhelming. D is also clearly different text from v1 (companion /
boss fight / sandwich vs shopkeeper / potions / museum) and from every
v1 candidate A-F, so no duplicate-submission risk.
"""

import argparse
import os

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 He left me fighting the boss alone for "
    "forty minutes to make a sandwich. I ate the sandwich. One star."
)

TERMINAL_PUNCTUATION = (".", "!", "?")


def check_entry(text: str) -> None:
    """Self-check the review line; raises AssertionError on any failure."""
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert "  " not in text, "entry must contain no double spaces"
    assert text.endswith(TERMINAL_PUNCTUATION), (
        "entry must end with terminal punctuation"
    )
    assert text.count("\n") == 0, "entry must be exactly one line"
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text.startswith("\u2605"), "entry must start with one star"
    assert text.count("\u2605") == 1, "entry must carry exactly one filled star"
    assert text.count("\u2606") == 4, "entry must carry exactly four empty stars"


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the winning one-line Yelp review.")
    parser.add_argument("--quiet", action="store_true", help="suppress the confirmation print")
    args = parser.parse_args()

    check_entry(ENTRY)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader reads /output as another user: leave the file readable
    # by everyone (a private mode fails the run with "not readable").
    os.chmod(out_path, 0o644)
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    check_entry(written)
    assert written == ENTRY, "round-trip mismatch"
    if not args.quiet:
        print(f"Wrote {len(written)}-char review to {out_path}")


if __name__ == "__main__":
    main()
