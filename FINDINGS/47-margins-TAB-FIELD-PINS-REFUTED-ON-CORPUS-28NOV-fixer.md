# `47_margins`: field-pin tab stops — emitted, and REFUTED on the corpus

**28 Nov 2026 · fixer slot 20:01 · engine built, all 214 `.docx` rebuilt, 200 of 213 scored on the
patched engine · patch REVERTED, nothing of it is in the tree.**

## What was proposed

A `w:tab` stop at each field's own ink x, emitted for multi-run left-aligned lines whose runs are
separated by >= max(1.5 pt, 0.15 x size) of white space, replacing the run of spaces that carries the
gap. Claimed: a tab stop is absolute and survives font substitution, a space does not. This is the
construct `flowRow` already uses for a row of boxes (`DocxWriter.java:3805-3832`), applied inside one
box. Supporting changes: `PdfToWord.Run` carrying `inkX`/`inkX1`/`withText`, a `coalesceRuns`
boundary where the page drew a gap, and `sanitise()`/`hasInk()` for ISO control codes.

Predicted CLEAN if it worked: `380_runbook_terminal_output`, `392_statistical_console_output`,
`table-of-contents-dot-leaders` (the three documents that fail `47_margins` and nothing else).

## The measurement, on the corpus

Engine `25ae964c8d3ed855` (patched) vs `a05b20eb05fe0fc8` (published `benchmarks/RANKING.csv`),
same documents, same renderer, `share5` per document:

| | documents |
|:--|--:|
| compared | **200** of 213 (13 gave no LibreOffice render; `041122-Account_Opening_Form` retried twice) |
| unchanged (<= 0.01) | **195** |
| **worse** | **4** |
| better | 1 |

Worse: `39_small_caps_letter_spacing` **0.70 -> 6.44**, `78_mixed_english_devanagari_line`
1.73 -> 2.07, `academic-paper-ieee-2col-abstract` 5.92 -> 6.25, `40_devanagari_shaping_font`
11.23 -> 11.46. Better: `365_recipe_card` 1.30 -> 1.27.

## Why it is refuted rather than merely unproven

The construct **was emitted**: the rebuilt `table-of-contents-dot-leaders.docx` carries **21** `w:tab`
elements where it carried 1, and `39_small_caps_letter_spacing.docx` carries 35. And the target did not
move: `table-of-contents-dot-leaders` reads `share5` **4.97 -> 4.97**, identical to the hundredth.

So in the renderer that scores the corpus, moving the gap from spaces to tab stops changed the page by
nothing on the document it was aimed at, and made four other documents worse — the largest by 5.7
points of page ink. `47_margins` is a Google check, and the earlier claim of a 40/42 -> 41/42 move was
measured through `verify_google.py` against a LibreOffice render, i.e. a proxy for a proxy; the corpus
metric the commit gate actually reads does not move.

## Disposition

Patch reverted from the working tree (`git checkout -- .../DocxWriter.java .../PdfToWord.java`).
Nothing committed for the engine. The corpus `.docx` cache now holds the **reverted** engine once
rebuilt; the 214 `.docx` on disk and the stamp `25ae964c8d3ed855` describe the patched engine and must
be rebuilt before the next gate run (`corpus-slice.py --force`).

**Route closed for `47_margins` on these three documents.** The next attempt on this class should not
re-try space-to-tab substitution in any form.
