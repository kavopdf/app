# The line-box prediction is one face, and widening it to the widest face is REFUTED

**11 Dec 2026 · fixer run 04:56 · attempts 2, 3 and 4 of 10 on `defect-group-big:page-count`**

Stage A. Google refuses 28 of 244. Three attempts tried to widen the auto-construct trigger from
`GOOGLE_LINE_EM = 1.18` to the widest calibrated face ratio; each was built, all 244 converted and
all 243 measured in LibreOffice. **The gate refused all three.** Reverted each time. The third one
narrows the blocker to a single document and says exactly what it is.

---

## What the 28 refusals actually are

Read from `benchmarks/gverify/*.json`, `status == "page_count_refused"`:

    25 of 28   render 2 pages for a 1-page source
     3 of 28   041122-Account_Opening_Form and Account_Opening_Form_Fillable_filled (13 for 9),
               Prakashan_Print_Fidelity_Handbook (15 for 10), 59_landscape_mixed_portrait (3 for 2)

and the extra page is never empty - `extra_pages[0]` carries **4 to 88 words and one drawing** on
the 2-for-1 group. That is the shape of a body that runs a line or two past the sheet, not of a
document that was laid out twice.

## The mechanism, and the page that proves the trigger never fires

The engine scopes the auto construct to a single page on one geometric test
(`DocxWriter.java:1726`):

```java
if (!autoFlowLines() && !ctx.autoPage && googleExtraTwSeen > 0
        && writtenTw + googleExtraTwSeen > pageBudgetTw) {
```

`googleExtraTw` is the sum of `googleLineExcessTw(size)` over the page's flow lines, and it is
charged at exactly two write sites (`:4828` in `flowRow`, `:5759` in `flowFromBox`). The prediction
inside it is one constant, `GOOGLE_LINE_EM = 1.18f` (`:192`), whose javadoc says where it came from:
*a 13 pt run on `41_coloured_headings_white_bg`, glyph box 61.9..77.2 = 15.3 pt = 1.18 em.*

Converted the six refused documents that looked table-free and counted the construct in the bytes:

| document | pages / want | paragraphs in the auto construct |
|:--|:--|--:|
| `300_prescription_rx` | 2 / 1 | 13 |
| `320_balance_sheet_statutory` | 2 / 1 | 7 |
| `341_shipping_manifest` | 2 / 1 | 4 |
| `price-list-right-aligned-amounts` | 2 / 1 | 6 |
| **`370_offer_letter`** | **2 / 1** | **0** |
| **`52_one_cm_margin_wide_body`** | **2 / 1** | **0** |

Two refused documents carry **zero** auto paragraphs. Their trigger never fired, so they are
written entirely in the hairline construct and Google lays every line at its own box.

## The measurement, through Drive, on `370_offer_letter`

`bash tools/p2w-bench/probe-docx.sh 370_offer_letter --docx <HEAD build>`, exported render read with
PyMuPDF. Source line tops against Google's, same 37 lines:

```
  src_top  goog_top   drift   text
     53.9      62.5    +8.6   SHREEJI LOGISTICS PRIVATE LIMITED
    137.9     189.3   +51.4   Ms. Ananya Rao
    222.9     321.5   +98.6   We are pleased to offer you the position
    440.0     612.5  +172.5   Total fixed cost to company
    529.8     756.8  +227.0   Yours sincerely,
    576.3     827.2  +250.9   S. Mehta
            page 2, y=63.1    Director - Human Resources
```

`23_line_pitch source=18.3 render=27.4`. The last source line sits at 591.8 of an 842 pt sheet -
187 pt of room - and Google's drift of 250.9 pt spends all of it and one line more. The flow ends
at 827.2 and the signature line lands on sheet two.

The writer's own model, read off the page with `-Dp2w.debugFlow`:

```
AUTOPAGE  written = 11929 tw   extra = 4585 tw   budget = 16836 tw      (nothing printed: no page fired)
11929 + 4585 = 16514   against 16836   ->  322 tw = 16 pt of "room"
```

So the page is inside the paper by 16 pt in a model whose per-line term is 1.18 em on a face that
lays 27.4 pt of pitch against the page's 18.3. The model is 16 pt optimistic and Google is not.

## The attempt

`googleLineExcessTw` predicted with `1.18`; the file's own calibration list runs
**0.9583 (Arial) · 1.049 (Courier New) · 1.170 (Times) · 1.223 (Helvetica)**, and `hairlinePt`'s
javadoc records **1.277 (Liberation Serif)** as the widest measured face. Predicting with the widest
face is the safe direction on the argument that the construct is pitch-preserving in LibreOffice
(08 Dec: 121 documents carried it, 0 of 243 moved).

Changed one constant: `googleLineExcessTw` predicts with `1.277` instead of `1.18`.
Built (engine `3aedceeb018058b4`), converted **244 of 244**, measured **243 of 243** in LibreOffice
with `benchmarks/gate.py`, then `regress.py --check`.

**Blast radius, measured on the bytes** - 244 documents compared file by file:

```
documents carrying the construct   HEAD 174   ->   change 178
documents whose bytes changed       7
documents that lost the construct   0
```

The 7: `370_offer_letter`, `Prakashan_Print_Fidelity_Handbook`, `317_rti_response`,
`20_numbered_list_separate_column_txtpos`, `374_org_chart`, `electricity-bill`,
`landscape-page-inside-portrait-document`.

## The result - REFUTED

`regress.py --check`, full corpus, both formats:

```
docx: 2 REGRESSION(S)
    317_rti_response        0.65 -> 0.71   share@5 up
    76_devanagari_table    12.47 -> 13.30  share@5 up
txt : no document worse than baseline
REFUSED. There is no override.
```

Two failures, and they are two different failures. Neither is the document the attempt was for.

**`76_devanagari_table` never fires the trigger at any value tried.** Converted at four values with
`-Dp2w.debugFlow`:

```
  gem=1.18   76 fired 0   370 fired 0   317 fired 0
  gem=1.22   76 fired 0   370 fired 0   317 fired 0
  gem=1.25   76 fired 0   370 fired 0   317 fired 1
  gem=1.277  76 fired 0   370 fired 1   317 fired 1
```

Its 12.47 -> 13.30 came through `cellGrowTw`, which shares `googleLineExcessTw` with the trigger
(`:8766`, `:8885`) and feeds the footer shave on pages that were already rewritten. The field's own
javadoc at `:1260` already records this exact document and this exact failure:

> *Measured 10 Dec: with the charge in the break test, 76_devanagari_table went from a share5 of
> 8.10 to 63.28 ... a page that Google was not refusing, rewritten.*

I changed a function the field's documentation had already fenced off for `76`, and `76` moved.

**`317_rti_response` is the one that closes the door.** It is not refused - `status: ok`, 6 failing
checks - and it fires the trigger from `1.25` upward, so the construct rewrote a page Google was
happy with and LibreOffice moved 0.65 -> 0.71. `370_offer_letter` needs **1.277**. There is no value
that catches 370 and spares 317, because 370's requirement is above 317's threshold:

```
370 needs  >= 1.277      (322 tw of shortfall at 1.18)
317 fires >= 1.25
```

So the widening is not tunable into a fix. It is wrong at every value that does anything.

## Why the constant cannot be replaced with a measured one from the source

The obvious principled fix is a per-face ratio instead of one global em. Checked whether the source
PDF can supply it - the drawn line box over the run size, per document:

```
370_offer_letter                     median r = 1.000
317_rti_response                     median r = 1.000
76_devanagari_table                  median r = 1.000
52_one_cm_margin_wide_body           median r = 1.107
```

The drawn glyph box is 1.00 em on almost every document, so it is NOT the face's line box and cannot
be used as one. The ratio has to come from the font descriptor (ascent + descent + lineGap), which
`PdfToWord.Box` does not carry today - it exposes `size`, `y` and `bottom`, and `bottom - y` is the
glyph box, not the line box.

That is the shape of the real fix, and it is a writer change rather than a constant: carry the
face's line height out of the PDF font descriptor onto the line, and predict
`excess = lineHeight - hairline` instead of `1.18 em - hairline`. It is not attempted here.

## What was NOT touched, and what the numbers say

* `52_one_cm_margin_wide_body` does not fire even at 1.277 - its shortfall is larger than the
  widest face explains (it needs about 1.30). It is not fixed by any version of this attempt.
* The 25 "2 pages for 1" refusals split into at least two mechanisms. The table-driven ones
  (`300`, `320`, `341`, `price-list-*`) already carry the construct and are refused anyway, so for
  them the line box is not the lever - consistent with
  `08DEC-SCOPED-AUTOPAGE-PAGE-COUNT-AND-ONE-DOCUMENT-CLEAN-fixer.md`'s note on `365_recipe_card`.
* Nothing is deleted, nothing is exempted, and the tree is back at HEAD: `regress.py --check` prints
  **PASS - nothing got worse in both formats, and the table matches this engine.**

## The one thing worth keeping from this run

`GOOGLE_LINE_EM = 1.18` is a **lower bound on a per-document quantity**, and the trigger compares
it against the paper with no margin. Every document whose shortfall is between 1.18 em and its own
face's ratio sits on the wrong side of the test and is refused, and no global constant can move it
without over-firing on a document whose face is narrower. The next attempt on this row should not
raise the constant again - it should carry the face's real line height onto the line.


---

# Attempt 3 - widen the TRIGGER only, leave the cell charge at the measured face

Attempt 2 changed `googleLineExcessTw`, and that function feeds **two** accumulators: the trigger's
`ctx.googleExtraTw` and the cell charge `ctx.cellGrowTw`. `76_devanagari_table` does not fire the
trigger at any value tried, so its 12.47 -> 13.30 in attempt 2 had to have come through the cell
charge - which is what the field's javadoc at `:1260` records.

So attempt 3 added a **separate** accumulator, `ctx.googleWidestTw`, incremented beside
`googleExtraTw` at the same two flow sites (`:4868`, `:5813`) with a new
`googleLineExcessWidestTw()`, and read by **one** caller: the trigger. `googleLineExcessTw` - and
therefore `cellGrowTw` and the footer shave - went back to 1.18 exactly.

Blast radius, measured on the bytes: **6 documents changed** (attempt 2 changed 7), and
`76_devanagari_table` and `electricity-bill` are **not among them** - byte-identical to HEAD.

```
docx: 1 REGRESSION(S)
    317_rti_response   0.65 -> 0.71   share@5 up
```

`76` is fixed. **One document remains, and it is the one that matters.**

# Attempt 4 - the shave is the LibreOffice-visible part, so withhold it

Attempt 3's remaining failure could still have been the footer shave rather than the construct: the
shave subtracts twips from the page's last gap (`shaveLastGap`, `shaveFootRow`), and that is a change
LibreOffice can see, while the construct is documented as pitch-preserving. `317` only gets rewritten
because the WIDEST face calls its page over - the measured face does not - so it owes the shave
nothing.

Attempt 4 therefore kept the widened trigger and gated the shave on the **measured** face's own
verdict (`narrowOver`), so a page that only the widest face refuses gets the construct and no shave.

```
docx: 1 REGRESSION(S)
    317_rti_response   0.65 -> 0.71   share@5 up
```

**Identical to attempt 3 to the digit.** So the movement is the **construct itself**, not the shave.
`317_rti_response` is 0.65 -> 0.71 in LibreOffice when its one page is written in the auto construct,
and Google does not refuse that page (`status: ok`).

## What the three attempts together prove

1. `GOOGLE_LINE_EM = 1.18` is short on a face wider than 1.18, and that shortfall is the whole
   defect on `370_offer_letter` (322 tw inside the paper in the model, one line over in the render).
2. The cell charge must stay at 1.18 - widening it moves `76_devanagari_table`, exactly as the field
   javadoc warned.
3. **The construct is not unconditionally pitch-preserving in LibreOffice.** 08 Dec measured 121
   documents carrying it with 0 of 243 moving; `317_rti_response` moves 0.65 -> 0.71. That is the
   first counter-example on record, and it is the whole reason this cannot land.
4. There is no constant that separates the two: `370` needs `1.277`, `317` fires from `1.25`, and
   both are one-page documents, so page-count scoping does not separate them either.

**The widening is closed.** A fourth angle on the same constant is not worth a slot. What the row
needs is the face's real line height on the line (see the closing section), or an answer to why the
construct moves `317`.
