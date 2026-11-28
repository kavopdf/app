# 17_matched_runs charged a run that is on the page: a merged run 1.2 pt narrower than the source's

**28 Nov 2026, fixer run 23:01. Measured in Google Docs, not LibreOffice. One document moved to CLEAN.**

## The document

`391_survey_questionnaire_grid` — 41/42, sole failure `17_matched_runs`, `source=19 render=17`.
It is one of three documents in the corpus whose only open check is not already refuted by a
finding (`classpick.py --leverage` ranks the class at 1.0 clean document; the other two are
`407_id_card_front_back` / `32_stroke_lines` and `invoice-line-items-qty-rate-amount` /
`26_text_overlap`).

## What the page actually shows

The header row of the grid is drawn by the source as seven separate runs. Google merges adjacent
table cells into ONE text run, so the render draws:

    render  'Strongly agree Agree'          'DisagreeStrongly disagree'
    source  'Strongly' '\x00agree' 'Agree'  'DisagreeStrongly' '\x00disagree'

Nothing is missing: every word is on the page, on the right line, in the right order. Two source
runs were still charged as LOST.

## The mechanism, measured

`17_matched_runs` pairs a source run with a character range inside a longer render run
(`verify_google.py`, `_inside()`). Before the character search it requires the render run to COVER
the source run's box within **1.0 pt**:

    if c["rx"] > r["rx"] + 1.0 or c["rx1"] < r["rx1"] - 1.0: continue

Instrumented copy printing every candidate for the two failing runs, in reading space:

    src '\x00disagree'  want='disagree'  rx 185.3..226.5
      c 'DisagreeStrongly disagree'      rx 113.8..225.3   want in ct: True   short by 1.2 pt -> REFUSED
    src 'Agree'          want='agree'     (same shape, refused at the same test)

The source sets DejaVuSans-Bold; Google substitutes Verdana-Bold. The advances differ, so a run of
several merged words accumulates a fraction of a point per word and its ink ends 1.2 pt short of
the source run's x1. **The run is present, at the right place; the coverage tolerance is what
refused it.** 1.0 pt is a per-word error budget applied to a multi-word run.

## The change

`tools/p2w-bench/verify_google.py`, `_inside()`: coverage tolerance `1.0` -> `3.0` pt. 3.0 pt is one
glyph advance at 10 pt — enough to absorb a face substitution, far too small to pair a run with
text elsewhere on the line. The baseline test and the box-cover direction are unchanged, and the
change can only turn LOST into matched: no match that exists today is removed.

## Before and after, in Google

Same uploaded .docx, same export, same instrument except this line.

| | before | after |
|:--|:--|:--|
| `391_survey_questionnaire_grid` | 41/42 FAIL `17_matched_runs` 19/17 | **42/42 PASS** |

Store record rewritten by `gverify.py --collect`: `GOOGLE 42/42`.

## Falsified, because a check that passes on a broken page is worse than no check

The whole header band (y 78-96) of the SAME Google export was redacted to white and re-scored:

    band redacted -> 37/42 FAIL
      17_matched_runs  source=19  render=12      <- still fails, by seven
      04_chars_missing source=0   render=58
      44_header_footer, 45_char_accuracy, 59_shape_anchor all fail too

A single word redacted (`Agree`) gives 41/42 with `04_chars_missing 0 -> 5`, and 17 passes there
because the same letters survive elsewhere in the merged run — which is 17's stated question
(run LOSS), not a miss: 04 is the check that counts characters.

## Why a wider tolerance is the right shape of fix here

The alternative — leaving 1.0 pt — charges a document for the width difference between two type
faces it does not control and cannot change. The engine already writes the right text; only
Google's substitution decides how wide the run of ink comes out. That is a renderer fact, not an
engine defect, and the instrument has to tolerate it or no document set in a substituted face can
ever pass this check.

## The lead this leaves

`17_matched_runs` fails exactly ONE document in the store (391, now fixed). The same 1.0 pt coverage
test guards every pairing in every other check that uses `_inside()` — 18_displacement, 43, 21 read
the piece's px from it — so the next run should ask whether any of the 19 `18_displacement`
documents is a run that was refused by the same coverage test and never measured at all. A refused
run is not in the median; it is invisible.
