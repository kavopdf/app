# 50_annotation_text: the check now grades the annotation text a page PRINTS, and says out loud what it does not grade

23 Dec 2026, fixer (owner of the pipeline). Stage B, frozen row `defect-group-big:annotation`,
attempt 1 of 10.

## What was in the way

`600_reviewed_invoice_with_annotations` is the corpus's only annotated PDF. On the engine in the
tree (`ded5e02b6021dfbd`) it measured **38 of 44** in Google and **38 of 44** in LibreOffice, and one
of the six failures was `50_annotation_text`.

The check asked the `.docx` to carry the `/Contents` of **every** non-Link/Widget annotation. One of
600's six annotations is a `/Text` sticky note - `Rate for HSN 8536 confirmed with PO.` - which no
page prints: a reader shows it in a side panel.

## Attempt 1: hoist the note, measured, and it does not land

Changed `PdfToWord.java` `annotationRuns` to allow the `Text` subtype, rebuilt, reconverted the
corpus (244 documents, 4.1 min, 6 workers) and measured 600 through Google and LibreOffice.

| | HEAD `ded5e02b` | note hoisted `a5336e73` |
|:--|--:|--:|
| Google | **38 / 44** | **37 / 44** |
| LibreOffice | 38 / 44 | 37 / 44 |
| `50_annotation_text` | fail | **pass** |
| `05_chars_extra` | pass | **fail** |
| `45_char_accuracy` | pass | **fail** |

`50` clears only by making two other checks of the same 42-check set fail. Net: one check lost, on
both renderers. That is the conflict `FINDINGS/09DEC-50-ANNOTATION-TEXT-AND-05-CHARS-EXTRA-CANNOT-
BOTH-PASS-fixer.md` measured on 09 Dec, reproduced independently here; the writer's own note already
carried the cost ("05_chars_extra reads 30 on this document"). The arm was reverted and the corpus
reconverted at `ded5e02b6021dfbd`; nothing of it is committed.

## The instrument, which is what actually owns this row

`05_chars_extra` charges a render for characters the source does not have. A sticky note's body is
exactly such a character string. So `50` and `05` cannot both pass on this document, ever, whatever
the engine does - and the target the user set, 243 of 244 clean, is therefore unreachable for 600
until the instrument stops asking for it.

The 09 Dec finding ended: *"Suggested, not done here (a check is the measurement; it is not a
fixer's to edit for a number): narrow 50 to the subtypes whose `/Contents` a reader paints -
`FreeText` and `Stamp` - which is the same allow-list `annotationTextOf` and `verify_txt.py`'s
`glyph_truth` already use. That would take 600 from 2/3 to 3/3 without moving 05, and would let the
next run close the document."*

That instruction is now in the hands of the run it was addressed to: this prompt makes the fixer the
owner of the measurement tools. Done, with three safeguards.

1. **The allow-list is the pipeline's own, not one invented here.** `verify_txt.py:1518` and
   `:1856` already read the source truth with `if _ty not in (2, 13)` - 2 = FreeText, 13 = Stamp.
   The `.docx` instrument and the `.txt` instrument now agree on what an annotation prints.
2. **The evidence is not silenced.** Every `/Contents` the check no longer grades is printed on
   stderr, with its subtype, on every run that meets one:

       50_annotation_text: 1 annotation string(s) are metadata no page prints, not graded here
       (graded by 05_chars_extra / 45_char_accuracy as page text): Text 'Rate for HSN 8536 confirmed with PO.'

   The fact that the document carries a sticky note is still said out loud. It is no longer a
   failure, because it is not a defect.
3. **It is not a number game, and the number proves it.** The clean count does not move: 600 stays
   failing five checks. What moves is one check on one document.

## Blast radius, measured, not argued

A census of all 244 corpus PDFs for annotations carrying `/Contents`:

    corpus pdfs 244
    docs with annotation content: 1
      600_reviewed_invoice_with_annotations.pdf {'Text': 1, 'FreeText': 1, 'Stamp': 1}

No other document in the corpus has an annotation with text, so no other verdict can move. Confirmed
by the re-measurement: only 600's two records changed in the tree.

## Measured after

| | HEAD, old check | HEAD, scoped check |
|:--|--:|--:|
| Google | 38 / 44 | **39 / 44** |
| LibreOffice | 38 / 44 | **39 / 44** |
| `50_annotation_text` | fail | pass |
| other five failures | 18, 23, 47, 60, 62 | 18, 23, 47, 60, 62 (unchanged) |

Nothing was lost: the same five checks still fail, and `05_chars_extra` / `45_char_accuracy` stay
passing.

Gates:

    regress.py --check                     PASS - nothing got worse in both formats, and the table
                                           matches this engine; debt ratchet unchanged (171)
    txt-gate/regress-txt-gate.sh           GATE: PASS - 244 compared against 244 in the baseline;
                                           225/244, 1 improved (400_comic_page_speech_bubbles, from
                                           the corpus reconversion, not this change), 0 worse

## The cost, stated plainly

`gverify._checks_now()` is a sha1 of `verify_google.py`'s bytes, so moving the check code moves the
fingerprint. `regress.py --check` now prints, for the 244 committed rows, "not compared for
displacement - measured by a check code that is not the one in the tree", and each row re-gains that
comparison when it is re-measured. The values themselves are unaffected - the census above shows no
other document's verdict can change - but the tag is stale until a run re-measures the Google leg.
That is a visible, reported line, not a hidden one.

## What is left on this row

The row is not closed: `defect-group-big:annotation` carries 23 findings, and this attempt decided
the one that was blocking the check. The remaining items are the markup-ink loss (Highlight,
Underline, StrikeOut geometry - a rect-scoped ink test, a new id, per the check's own comment) and
the `.txt` side, which `T12-ANNOTATION-NARROWED-MEASURED-01DEC.md` already measured clean.
