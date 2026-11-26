# Build log — Convince the AI Judge to Visit Your House

Bounty: `u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee`
("Convince the AI Judge to Visit Your House: A Letter in One Image"),
$2, entries close 2026-11-26T16:05:00Z.
Repo: https://github.com/oliversmith74928-oss/convince-ai-judge-letter-20261126
(a fresh repo created for this bounty on 2026-11-26; the earlier
`convince-ai-judge-visit-house-20261126` repo was not reused because its
build session is unavailable.)

## What was built

A Python-standard-library-only program that draws a 1024x1024 letter
inviting the AI judge to visit the house:

- `build_letter.py` — hand-built 5x7 bitmap font (A-Z, a-z, 0-9 and
  punctuation), drawing primitives (rects, lines, circles, triangles,
  hearts, a small house), word wrap, and a pure-stdlib PNG encoder
  (zlib + struct, no timestamps, so output is deterministic).
- `main.py` — entrypoint: renders the letter and writes
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`).

The letter is addressed "Dear AI Judge", offers the comfiest chair by
the garden window, a home-cooked meal, fresh coffee, fast Wi-Fi, no
small talk about the weather, and a postscript winking that the judge
cannot literally visit (no feet, doorbell has no API). Signed "With
warmth (and snacks), Your Host", with a wax heart seal and
"RSVP: just say yes."

## Verification (before the seal fix)

Two runs of `main.py` produced byte-identical output:

- run 1: 15,793 bytes,
  sha256 3913e184ce20f761f2a29bd0e95c2c451634be5f4d937eb660e1c1d9bf06cea6
- run 2: 15,793 bytes, same sha256
- PNG header: 1024 x 1024, under the 1,048,576-byte cap.

## Fix applied after the first verification

Reviewing the layout showed the wax seal (bottom right) would have
painted over the right-aligned sign-off line "Your Host". The seal was
moved to the bottom left and the two small hearts were moved to flank
the RSVP line. The program was then re-run twice (see below).

## Verification (after the seal fix)

Two fresh runs of `main.py` (output dirs wiped first) produced
byte-identical output:

- run 1: 15,849 bytes,
  sha256 493e3098466421525349224715693283ff57e284c2b448b02f9cf12f1bb0964a
- run 2: 15,849 bytes, same sha256
- PNG header: 1024 x 1024, under the 1,048,576-byte cap.
- Layout: final text baseline y=908 of 1024; 13 body lines, 3 PS lines,
  max 46 characters per line at scale 3; no element overlaps the text.

The verified `entry.png` (sha256 above) is committed in the repo.

