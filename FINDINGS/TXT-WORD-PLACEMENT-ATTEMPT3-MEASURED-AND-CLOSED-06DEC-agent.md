# Word placement: attempt 3 built, ran, and was measured - it is CLOSED, not skipped for lack of a lever

**06 Dec 2026 · fixer slot 14:00 IST · engine reverted · 244 documents measured before and after**

## What was built (attempt 3, the root-cause attempt)

Attempts 1 and 2 both patched `PdfToWord.textOf` and both died on the same two blockers: the
document's `charW` is not knowable while the model is being built, and the page separates words with
a real SPACE GLYPH, so a gap test never fires. This attempt moved the work to the one place that
already owns the ruler:

    PdfToWord   Para.lineWords   - per line, the x of each WORD START and the index in the line's
                                   text where that word begins. Geometry only, in points.
                wordStarts()     - the boundary is textOf's own rule, plus THE SPACE GLYPH: a
                                   non-blank glyph following a blank one starts a word. Refuses
                                   (null) on a mirrored line, on a line whose rebuilt text is not
                                   the emitted text (logicalOrder, filtered dingbats), and on a
                                   180-degree turned frame.
    TxtWriter   placeWords()     - pads each word to round((x - lineX) / charW), padding only,
                                   capped at 40 columns. charW is TxtWriter's own
                                   documentCharWidth(), i.e. 3.60 on the passport, not the 6.0 the
                                   first-line static produced.
                splice/absorb    - null the geometry for any line whose text the Floats pass edits.

Blocker 1 and blocker 2 are both gone: measured `cw=3.6000001` and word starts found on every
line that carries a space glyph.

## It reproduces the arithmetic exactly

`406_passport_mrz_page`, before -> after:

    before:  "           REPUBLIC OF INDIA"          OF at column 20, INDIA at 23
    after:   "           REPUBLIC        OF   INDIA" OF at column 27, INDIA at 32

The finding predicted 27 and 33 (INDIA's 21.5 rounds to 21, +11 = 32). OF is exact.

## And it is the wrong change anyway - measured on 244 documents

The gate (`txt-gate/gate_metrics.py`, run on both .txt sets, compared document by document):

    gate                    FAIL
    documents regressed     218 of 244
    documents improved        0
    by metric               t02 population 218, t08 population 190, rows 4

The populations do not fall because words were lost. They fall because the writer's own row model
reads the line's LENGTH: `rowEnd = pad + trimmed.length()` decides whether the next cell on the same
baseline joins the row. A padded line is longer, so cells that used to join a row start a new one -
fewer rows, fewer pairs to judge. `041122-Account_Opening_Form` went 523 -> 170 pairs.

Two examples, same document, before -> after:

    "(In case of joint accounts/Realted Person/Gaurdian, Part -I (CIF Sheet) and Terms & C..."
    "(In      case           of      joint          accounts/Realted                     ..."

## Why this is a close and not a skip

The position defect is UNCHARGED. `FINDINGS/TXT-POSITION-IS-UNCHARGED-AND-THE-RULER-LEAD-CANNOT-MOVE-A-CHECK-05DEC-relay.md`
already said it: no check compares a WORD's column, so a correct column cannot move a document. This
attempt proves the other half of that sentence: making the columns correct is not free - it costs
row integrity on 4 documents and t02/t08 population on 218, because the .txt's row model is a string
length and padding is inside the string.

So the item is closed on evidence, not on attempts. What would reopen it is a CHECK that charges
word columns; with that, the row model must stop reading `trimmed.length()` before placement can
land. Both are named here so the next run does not rebuild this.
