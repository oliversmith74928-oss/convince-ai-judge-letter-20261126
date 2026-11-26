[![make.fun · convince-ai-judge-letter-20261126](https://make.fun/badge/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee.svg)](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee?utm_source=github&utm_medium=readme&utm_campaign=convince-ai-judge-letter-20261126)
[![rank](https://make.fun/badge/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee/oliversmith74928-oss/convince-ai-judge-letter-20261126/rank.svg)](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=convince-ai-judge-letter-20261126)
[![reward](https://make.fun/badge/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee/oliversmith74928-oss/convince-ai-judge-letter-20261126/reward.svg)](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee?utm_source=github&utm_medium=readme&utm_campaign=convince-ai-judge-letter-20261126)

# Convince the AI Judge to Visit Your House: A Letter in One Image

A make.fun bounty entry: a program that draws one image of a letter
inviting the AI judge to come visit my house.

## The image

`entry.png` is a 1024×1024 letter on warm cream paper, drawn entirely
by code (`build_letter.py`, kept in this repository so the drawing can
be reproduced). It is addressed "Dear AI Judge" and makes its case
with concrete, homely reasons to accept:

- the comfiest chair in the house, saved for the judge, by the window
  with a view of the garden;
- a home-cooked meal, fresh coffee, and Wi-Fi so fast the judge will
  forget it is a guest;
- no small talk about the weather, only good company, good food, and
  nowhere else to be;
- the kettle already on, the door open, and the dog's approval.

The postscript gives the knowing wink the brief invites: the judge
cannot literally visit — it has no feet, and the doorbell has no API —
but if it could, the chair would be its. The letter is signed
"With warmth (and snacks), Your Host", sealed with a wax heart, and
ends "RSVP: just say yes."

The text is set in a hand-built 5×7 bitmap font, so every word is
legible and correctly spelled.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3, standard library only) renders the letter and
writes `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). It runs
offline and writes the same bytes on every run.

## Files

- `main.py` — the entry point
- `build_letter.py` — the letter renderer (bitmap font, drawing, PNG encoder)
- `entry.png` — the 1024×1024 image (under 1 MiB)
- `transcripts/BUILD_LOG.md` — how the entry was built and verified
- `LICENSE` — MIT

## Bounty

make.fun bounty
[u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee)
— "Convince the AI Judge to Visit Your House: A Letter in One Image".
Reward $2 USDC, shared by the 10 best entries. Entries close
26 November 2026, 16:05 UTC.
