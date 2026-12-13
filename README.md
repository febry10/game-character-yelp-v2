# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/febry10/game-character-yelp-v2/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/febry10/game-character-yelp-v2/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A make.fun entry (v2 resubmit): one short, funny Yelp review written by a video game character — the companion left holding the boss fight — rating the player who controls them. One concrete habit (going AFK mid-boss to make a sandwich), one star, deadpan, no wasted word: the companion ate the sandwich.

> ★☆☆☆☆ He left me fighting the boss alone for forty minutes to make a sandwich. I ate the sandwich. One star.

## Run

```bash
python3 main.py            # prints a confirmation line
python3 main.py --quiet    # same write + self-check, no output
```

Writes the review to `OUTPUT_PATH` (default `/output/entry.txt`), then reads it back and self-checks it: exactly one line, 1–199 characters, valid UTF-8. The output file is left world-readable (mode 0644) so the grader can read it.

Referral code: `xttqesbf`
