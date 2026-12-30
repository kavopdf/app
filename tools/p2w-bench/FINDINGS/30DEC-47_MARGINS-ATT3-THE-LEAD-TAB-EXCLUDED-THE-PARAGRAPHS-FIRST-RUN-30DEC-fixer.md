# 30 DEC (fixer) — `47_margins` attempt 3 KEPT: the lead-tab mechanism excluded the paragraph's FIRST run

Stage C. Google clean **38 -> 39** of 244, LibreOffice **76** of 244, refused 0 / 0 both gates.
Engine `748d29186d4dd1ee` -> `6766bc0114fdab3b`. Row `47_margins` (attempt 2 -> 3, KEPT).

## What the document was

`392_statistical_console_output` was the ONLY document on the whole board that was one
non-`18_displacement` check from clean (41/42 Google, 42/42 LibreOffice, failing only
`47_margins`). `18_displacement` is parked at 68 attempts; this was the cheapest real clean
available, and the classpick rotation suggestion (`51_field_values`, one document that is
19 checks from clean) was not taken for that reason.

`47_margins` detail: page 1, **2 unregistered runs, worst 34.1 pt** (budget 2, so the count
alone passes and the corroboration clause `len(out) >= 2 and worst > 24.0` fails it).

## The mechanism, measured on the Google export

`gcheck.py --tag p2w-392-30dec --suffix m392a --stems 392_statistical_console_output` gave
the export; comparing ink x per line (`rawdict`, first non-space glyph):

| source line | source ink x | Google ink x | d |
|---|---:|---:|---:|
| `     Min       1Q   Median ...` (5 leading spaces) | 47.87 | 39.16 | **-8.71** |
| `                    Estimate Std. Error ...` (20 leading spaces) | 107.46 | 73.40 | **-34.06** |
| the other 19 lines (no leading space) | 28.00 | 27.75 | -0.25 |

Every other run is registered. The cause: Google substitutes `DejaVuSansMono` with **Verdana**
(a proportional face: space 2.28 pt against the page's 3.97 pt monospace advance), so a line
that is placed by the advance of its leading spaces slides left by (3.97 - 2.28) pt a space.

`DocxWriter.flowFromBox` already has the construct that fixes exactly this - a `w:tab` stop at
the run's ink x (`runXmlTabbed`, measured in Google on `365_recipe_card` where a stop at
216.0 pt delivers the text at 216.00). It could not fire here for two reasons:

    if (!ctx.inColumn && p.align == 0 && tickStopTw < 0 && b.runs.size() > 1)   // 1 run here
        ...
        if (i > 0 && lead > 0 && lead < r.text.length() && r.x > 0f ...)         // i == 0 here

Both indented rows are ONE run each, and it is the paragraph's first run.

## The change (DocxWriter.java, this commit)

1. `b.runs.size() > 1` -> `!b.runs.isEmpty()`.
2. A second arm in the same loop for `i == 0`: same tests, floor `max(1f, r.sizePt)` because
   `maxSize` is still 0 at i == 0.
3. `runXmlTabbed` writes the tab run with the SAME rPr as the text it precedes - but only for
   the `leadTabRun == 0` form (`withRPr`). `rPr(...)` was factored out of `runXml` so both
   paths build the run properties in one place.

## The measurement (7 of 244 docxml moved; all 7 measured in BOTH renderers)

| document | Google HEAD | Google arm | LibreOffice |
|---|---:|---:|---|
| **392_statistical_console_output** | 41/42 (`47_margins`) | **42/42 CLEAN** | 42/42 -> 42/42 |
| 380_runbook_terminal_output | 38/42 | 39/42 (`47_margins` cleared) | 42/42 -> 42/42 |
| 383_api_docs_page | 42/47 | 43/47 (`47_margins` cleared) | 46/47 -> 46/47 |
| 041122-Account_Opening_Form | 26/47 | 26/47 | 29/47 -> 29/47 |
| Account_Opening_Form_Fillable_filled | 24/47 | 24/47 | 28/47 -> 28/47 |
| legal-pleading-us-01 | 41/42 | 41/42 | 41/42 -> 41/42 |
| legal-pleading-us-02 | 39/42 | 39/42 | 40/42 -> 40/42 |

Google clean **38 -> 39**, LO clean 76 (unchanged), refused 0/0 both gates.
`regress.py --check` PASS, txt gate PASS (and 2 improved: `legal-pleading-us-02` t08 fail -> pass,
`400_comic_page_speech_bubbles` rows 14 -> 15), `selfcheck.py --save` clean.

## Two narrowings, each forced by a measurement

**A. the tab run's bare rPr cost the target its `18_displacement`.** With the tab written as
`<w:r><w:t> </w:t><w:tab/></w:r>` (no rPr -> document default 11 pt) on the two 6.6 pt rows,
392 went 41/42 -> 41/42 the wrong way: `47_margins` cleared and `18_displacement` appeared
(n_out 14, med_dy 8.8, worst_dy 9.4; runs below the tab grew 2.7 and 5.4 pt). Fix: the tab run
carries the same rPr as the run it precedes.

**B. that rPr on EVERY lead-tab run cost `365_recipe_card` a LibreOffice check.**
`365_recipe_card` 41 -> 40 in LO, `60_text_column_right_edge` lost, while gaining nothing in
Google. Fix: the rPr is written only for the `leadTabRun == 0` form (`withRPr`), so the
existing i > 0 documents are byte-identical to HEAD again (the changed set went 18 -> 7).

Both narrowings were verified by re-measuring: 365_recipe_card is back to 41/42 LO.

## Blast radius

7 documents. 18 further documents had a first-run-with-spaces paragraph but were excluded by
the existing guards (`!ctx.inColumn`, `p.align == 0`, `tickStopTw < 0`, `r.x >= pen + floor`).

## What this leaves

`18_displacement` is still the wall: 51 of the 52 documents that are one check from clean fail
it and nothing else. A sub-agent re-read all 68 attempts and found exactly one construct family
never built - the horizontal rule carried by a zero-height paragraph BETWEEN rows (or a line
shape) rather than `w:tblBorders/insideH` - with a cheap single-document discriminator on
`303_discharge_summary` (expected n_out 37 -> ~33, still failing: the construct's ceiling is
2.80 pt against a 15 pt median).
