# The 5 remaining .txt failures — mechanism, smallest fix, measured effect

**29 Nov 2026 · `kavopdf/app` at `93612ee` (shallow clone) · engine built from source, corpus fetched
(214 PDFs), 5 documents converted and re-verified · nothing committed, nothing pushed, tree reverted
to HEAD (`git status` clean)**

---

## 0. What was actually measured, and how

This is a **measurement run, not a reading run**. Everything below that says *measured* came from the
engine compiled out of this clone:

    corpus-fetch.sh          -> /scratch/work/p2w/corpus, 214 PDFs, 0 missing
    jdk-fetch.sh             -> JDK 17
    build-engine.sh          -> ConvertAll built (34 s)
    ConvertAll (5 docs)      -> .docx + .txt, 43 s, 0 failed
    verify_txt.py (5 docs)   -> per-check source/txt numbers

**The reproduction is exact.** The five documents and their check ids came back identical to
`tools/p2w-bench/txt/RANKING-TXT.csv` and `STATE-TXT.json` (214 scored, 209 clean, 5 failing):

| document | applic. | passed | failing check(s) as measured at HEAD |
|:--|--:|--:|:--|
| `041122-Account_Opening_Form` | 10 | 7 | `t06` (47477 / 127), `t09` (29 / 125), `t12` (48845 / 14) |
| `Account_Opening_Form_Fillable_filled` | 10 | 7 | `t06` (47562 / 127), `t09` (29 / 125), `t12` (48944 / 14) |
| `600_reviewed_invoice_with_annotations` | 8 | 7 | `t12` (785 / 83) |
| `601_fillable_admission_form` | 7 | 6 | `t01` (100 / 97.6) |
| `Prakashan_Print_Fidelity_Handbook` | 11 | 7 | `t01` (98.5), `t03` (421 / 390), `t07` (1171 / 1120), `t12` (23240 / 88) |

Three kinds of evidence appear below, and they are labelled every time:

* **measured (engine)** — the compiled engine was changed, rebuilt, the document re-converted and
  `verify_txt.py` re-run. Only the table-cell carry guard reached this level; it was then reverted.
* **measured (output)** — the real `.txt` was edited to remove exactly the characters a proposed fix
  would remove, and `verify_txt.py` re-run on it. This measures the check's response to the text, not
  the engine's ability to produce it. It is what most of the "after" numbers are.
* **inferred** — reasoned from a measured input but not run end-to-end.

The ranking file named in the brief (`tools/p2w-bench/RANKING-TXT.csv`) is stale and says so in its own
`.README`; the live store is `tools/p2w-bench/txt/RANKING-TXT.csv` (214 rows, 5 failing). Both were read.

---

## 1. `041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled`

Both are the same 9-page bank form; the second is the filled copy. They carry the same three failures
with the same numbers, and every mechanism below is identical on both. They are treated as one finding
with two rows.

### 1a. `t12_word_invention` — 14 characters (both documents)

**Which text.** The surplus multiset, measured:

    extra   ( ) u s×2 o×2 i h r×2 Y g y      = 14
    missing a n p×2 l c : 2                  = 8   ("2nd Applicant", "payable#", "Date:")

The 22 characters of `(Authorised signatory)` minus the 8 the reference lost elsewhere = 14. The
string is not merely regrouped — **it is in the .txt twice**.

**Mechanism, from the model dump** (`PdfToWord.convert` + `ReadingOrder.apply`, page 4, printed by a
probe built against the same engine):

    block 53  TABLE top=705.0 rows=1
              row 0 [D, D, M, M, Y, Y, Y, (Authorised signatory)Y]
              cellX  [47.28, 60.24, 73.20, 86.62, 100.04, 112.28, 124.52, 136.76]
    block 54  PARA  top=713.19 lines=3
              line[1] x=133.05  (Authorised signatory)

The page draws one `(Authorised signatory)` (PyMuPDF: one occurrence on page 4, at x=133.05, y=705.85,
6 pt Effra-Regular) and one date mask `D D M M Y Y Y Y` at y=706.28, x 47.28→136.76. The mask's last
`Y` and the phrase land in the **same 1-row 8-cell table**, and the phrase is *also* emitted as a
paragraph line. The table's last cell absorbs the phrase because the carry rule

    PdfToWord.java:7902-7906  (tableFromCells)
        if (hit < 0 && prevCell >= 0 && Math.abs(g.y - prevY) <= 0.5f
                && g.x >= prevRight - 1f
                && g.x - prevRight <= Math.max(9f, Math.max(g.size, prevSize) * 1.1f)) { hit = prevCell; }

has **no test that the glyph is still inside the table**, and the 9 pt floor is wide enough to walk a
span that begins with 21 leading spaces (y differs by 0.43 pt, so the 0.5 pt same-line test passes).
The phrase therefore exists twice: once in the cell, once in the paragraph. The `.docx` has it twice
too (measured: 1 paragraph + 1 table cell = 2), so this is a model defect, not a writer defect.

A **second instance of the same construct** is on page 2: the mask row is split as a table cell
`[D D, M, M, Y Y Y Y]` (4 Y's) plus a paragraph line `Y` at x=365.58 — the 4th Y is in both. Measured
proof that the surplus is in the model and not in `TxtWriter`: the model holds **149** `Y` characters
against **148** the page draws (glyph truth), and 22 on page 2 against 21 drawn.

**Smallest change.** Two candidates, both one place:

* **A — cell-edge guard** (the 25 Nov patch, re-measured today): add `g.x <= group.get(prevCell)[2] + 2f`
  and tighten the 9 pt floor to 2.5 pt.
* **B — duplicate suppression** (not built): drop a table cell whose text is already carried by a
  paragraph line on the same baseline, i.e. extend `TxtWriter`'s existing `LastLine` de-duplication
  (text + x + y) to cover cells. This keeps the phrase exactly once and leaves the carry rule alone.

**Measured effect.**

| change | t12 on both forms | other documents |
|:--|:--|:--|
| none (HEAD) | 14 → FAIL | — |
| 2.5 pt floor alone (built, converted, verified) | 14 → **13** — not enough; it removes only page 2's extra `Y` | not measured |
| A = cell-edge guard + 2.5 pt floor (built, converted, verified) | 14 → **0 — PASS** on both forms; both go 7/10 → **8/10** | `itr-computation-with-slab-table` **missing 2 chars**, `mutual-fund-statement` **missing 3** (measured on the patched output; HEAD's .txt for those two was not built this run, so the before-side is the 25 Nov measurement of `chars_missing` 0→2 / 0→3, and my after-side matches it exactly) |
| B (duplicate suppression) | 0 — **measured at output level**: removing the cell's copy (or the paragraph's) from the real `.txt` gives t12 = 0 | **not measured** — needs a full-corpus convert |

**The cost of A, root-caused.** The 2 and 3 characters A loses are not stray: `itr` loses `1` and `f`
from `Chartered Accountants · ICAI Reg. no. 004412S · 14 Residency Road…` and
`Assessment year 2027-28 · Section 115BAC(1A)`, and `mutual-fund` loses `a h k` from
`KAVERI ASSET MANAGEMENT COMPANY PVT. LTD.`. They are header lines above a table whose glyphs the carry
rule was pulling into the first cell — and `tableFromCells` **drops** any glyph it does not place
(`if (hit < 0) { prevCell = -1; continue; }`). So blocking the carry does not re-route the glyph to the
text flow, it loses it. **A is therefore not landable under rule 3 as it stands** (the same verdict as
25 Nov, now re-measured on today's engine), and the honest fix is *A or B paired with a spill path*:
a rejected glyph must go back to the page's paragraphs instead of being discarded.

**Confidence.** High on the mechanism (model dump + model-vs-glyph `Y` counts agree, and the `.docx` carries
the same duplication). High on the measured effect of A. **Medium** on B: the safety argument is sound
and its t12 effect is measured at output level, but no corpus-wide conversion was run to prove it moves
no other document.

### 1b. `t09_page_furniture` — owed 29, present 125 (both documents)

**Mechanism.** Not the writer. Reproduced the check's own arithmetic:

    elements (>=3 pages, has a letter): 'Y' (12 owed / 41 present)
                                        'D' ( 8 / 33)   'M' (6 / 45)   'Date' (3 / 6)
    owed = 29 (counted only inside the top/bottom 12 % band of each page)
    present = 125 (Counter over EVERY line of the whole file, verify_txt.py:1429)

The four "furniture elements" are the date-field mask glyphs `D D M M Y Y Y Y` and the word `Date`.
They live in the bottom band, so they are owed; and `D`, `M`, `Y` and `Date` occur all over the body,
so `present` can never equal `owed`. This is the defect the 24 Nov file describes, confirmed
character-for-character on today's output.

**Smallest change** (instrument, `verify_txt.py:1421-1423`): a key that also occurs **outside** the
band on any page is body text, not a running head — exclude it from `elements`:

    body = {_furniture_key(ln["text"]) for pg in pages for ln in pg["lines"]
            if not (band condition)}
    elements = {k: v for k, v in element_pages.items()
                if len(v) >= FURNITURE_MIN_PAGES and any(ch.isalpha() for ch in k)
                and k not in body}

**Measured effect** (recomputed with the check's own constants over all four relevant documents):

| document | now | with the body-exclusion rule |
|:--|:--|:--|
| `041122-Account_Opening_Form` | 29 / 125 FAIL | 0 / 0 → **abstains** (drops `D`,`M`,`Y`,`Date`) |
| `Account_Opening_Form_Fillable_filled` | 29 / 125 FAIL | 0 / 0 → **abstains** |
| `Prakashan_Print_Fidelity_Handbook` | 26 / 26 PASS | 26 / 26 **PASS, unchanged** |
| `600_reviewed_invoice_with_annotations` | 0 / 0 | 0 / 0, unchanged |

An abstain is not a pass, but it is not a failure either: the document's `applicable` drops from 10 to 9
and the ranking's clean rule (`failed == 0`) is satisfied. Confidence: **high** — the numbers are the
check's own, recomputed.

### 1c. `t06_encoding` — source 47477 glyphs, txt 127 (both documents)

**Mechanism.** The `.txt` carries 127 `U+FFFD`, and so does the reference — the two agree exactly
(measured: 127 in the source string, 127 in the file). The PDF's Effra subset declares four CIDs
(0x123, 0x124, 0x126, 0x127) as `U+FFFD` in its `/ToUnicode`, and the page draws them 127 times; the
glyphs are the `ff fi ffi ffl` ligatures, which `FINDINGS/ligature-identity-UNRECOVERABLE-2340.md`
already established cannot be recovered from the file. `verify_txt.py:357-400` emits `U+FFFD` for them
deliberately, so that one fault is not counted as four. `t06` then fails the writer for being faithful.

Corpus census (measured, all 214 PDFs): **exactly 2 documents** have a font whose `/ToUnicode` maps a
code to `U+FFFD` — these two forms, 3 fonts and 7 codes each. Nothing else in the corpus can move.

**Smallest change.** It has to be a **pair**, and neither half works alone (measured):

* engine: emit nothing for a glyph whose `/ToUnicode` is `U+FFFD` (or whose WinAnsi code is unassigned),
  instead of `U+FFFD`;
* reference (`verify_txt.py:_unnameable_codes` path): likewise contribute no character for those codes.

| measured variant | result |
|:--|:--|
| `.txt` drops `U+FFFD` only (output-level edit) | t06 passes but t01 98.2, t03 8→7, t07 723→596, **four checks fail** — worse |
| both sides drop it | t01 **99.9** (7448 words, 4 lost), missing 8, extra 14, t06 **0** → passes |

With 1a and 1b also in, both forms would be **clean**. Confidence: **high** on the mechanism and on the
census; **medium** on the final clean verdict, because the "both sides" row is an output-level
measurement of the two halves, not a single built patch.

---

## 2. `600_reviewed_invoice_with_annotations` — `t12` (83 characters)

**Which text.** The whole 83 is at the head of the file and is two annotation strings:

    line 1  Rate for HSN 8536 confirmed with PO.                                  30 chars, invented
    line 2  Checked against PO 4471. Quantity on line 3 raised from 20 to 25.      53 chars, duplicated
    line 73 Checked against PO 4471. Quantity on line 3 raised from 20 to 25.      the drawn copy

`30 + 53 = 83` exactly. The source's own text carries the FreeText sentence once (from its `/AP`), and
never carries the sticky note's sentence.

**Mechanism.** The PDF has three annotations with `/Contents`: a `/Text` sticky note
("Rate for HSN 8536 confirmed with PO.", which draws only an icon — no text at all), a `/FreeText` box
whose `/AP /N` already draws its sentence on the page, and a `/Stamp` ("Approved", whose appearance
draws `APPROVED`). `PdfToWord.pageText()` hoists every non-widget `/Contents` as a body paragraph:

    PdfToWord.java:956-965
        for (Run ar : annotationRuns(pdPage)) {
            if (flat.contains(ar.text.toLowerCase())) continue;   // <- only guard
            ... page.blocks.add(p);                               //    top = 0
        }

`flat` is the page's **content-stream** text, so it can never match a sentence drawn by an appearance
stream. The sibling loop 9 lines above (`:939-953`, the form-value path) already has the second guard
this one is missing:

    if (drawnByAppearance(apDrawn, v)) continue;      // :947

`annotationRuns` (`:2456-2468`) takes `/Contents` from every non-widget annotation with **no subtype
filter**, which is where the sticky note enters.

**Smallest change** — two clauses, both in the same function:

1. `PdfToWord.java:956-965`: add `if (drawnByAppearance(apDrawn, ar.text)) continue;` — kills the 53.
2. the sticky note: a `/Text` (and markup) annotation draws no text, so its body is a comment, not page
   content. **It must not be filtered out of `annotationRuns` itself** — that would remove the string
   from the `.docx`, where `50_annotation_text` (`verify_google.py:1747-1756`) requires every
   annotation `/Contents` to appear. The minimal safe form is a flag on `Para` set where the block is
   appended, read by `TxtWriter` only, so the `.docx` keeps the string and the `.txt` drops the body.

**Measured effect** (output-level, on the real `.txt`; three variants, one line removed each):

| variant | t12 | verdict |
|:--|--:|:--|
| drop the FreeText hoist only | 83 → 53 | FAIL |
| drop the sticky note only | 83 → 30 | FAIL |
| **drop both** | 83 → **0** | **8/8 applicable pass, t01 stays 100.0 — document CLEAN** |

Blast radius, measured over all 214 PDFs: **600 is the only corpus document with any annotation that
carries a `/Contents`** (1 `/Text`, 1 `/FreeText`, 1 `/Stamp`). No other document can move, in either
output.

**Confidence.** **High.** The mechanism is read off the code at the exact lines, the arithmetic is exact
(30 + 53 = 83), the variants were measured, and the population is 1 document.

---

## 3. `601_fillable_admission_form` — `t01_word_accuracy` (97.6 %)

**Which text.** 83 source words, 2 lost. The character deficit is exactly **two `3`** — nothing else
missing, nothing extra (measured: `missing {'3': 2}`, `extra {}`).

**Mechanism.** The page draws two ZapfDingbats ticks at (48.9, 326.5) and (48.9, 346.5), against
`Class X marksheet` and `Class XII marksheet`. They are the document's **only** `3` characters. The
`/BaseFont` is a ZapfDingbats face with no `/ToUnicode`, so `verify_txt.py` falls back to the
declaration (WinAnsi) and code `0x33` becomes the digit `3`. Its own comment says this is deliberate:

> ZapfDingbats is absent on purpose: its glyph names are a1..a191 … A ZapfDingbats span therefore falls
> back to its declaration and is counted as an undeclared face rather than decoded through a table
> guessed at from memory. — `verify_txt.py:103-108`

The `.txt` writes nothing for the tick, so the reference charges two lost words. **No correct `.txt` can
pass:** a file carrying `✓` (U+2713) would still be missing the reference's `3`.

The same file also asserts "no document uses a Symbol or ZapfDingbats face" (`verify_txt.py:326-330`).
That is **measurably false at HEAD**: 2 corpus documents draw an Annex-D ZapfDingbats face
(601, 2 characters; the filled bank form, 5 characters). (A wider scan also hits
`Prakashan_Print_Fidelity_Handbook`, but those are `Noto-Sans-Symbols` — a Unicode face, not Annex D.)

**Smallest change.** Instrument, in `glyph_truth`: a span whose face is ZapfDingbats (or, generally, a
code with no Annex-D entry) contributes **no character**, rather than falling back to `chr(code)`.

**Measured effect** (output-level: the two `3` removed from the reference, everything else untouched):

    words 80, lost 0, accuracy 100.0, missing {} extra {}
    -> 601 becomes 7/7 applicable PASS — document CLEAN

**Confidence.** **High** on the mechanism and on the effect: the document's entire character multiset
then matches, which is the strongest form of this measurement. **Medium** on generality — the rule must
be written as "no Annex-D entry ⇒ no character" rather than "ZapfDingbats ⇒ skip", or a future Symbol
face would be silently dropped from the reference.

---

## 4. `Prakashan_Print_Fidelity_Handbook` — `t01` 98.5, `t03` 421/390, `t07` 1171/1120, `t12` 88

Two unrelated defects. One is the writer's, one is the reference's.

### 4a. `t12` (88 characters) — a table emitted twice on page 10

**Which text.** All 88 are on page 10, and they are the `RECORD OF ISSUE` block written twice:

    lines 14-32   RECORD OF ISSUE / DOCUMENT TITLE / DATE OF ISSUE / Print Fidelity Handbook /
                  27 November 2026 / … / REVIEW DUE / 26 November 2027
    lines 33-40   DATE OF ISSUE / 27 November 2026 / TIME, IST / 11:42 / CLASSIFICATION /
                  Confidential — specimen / REVIEW DUE / 26 November 2027      <- the duplicate

Measured: the extra multiset (88 chars) is a strict subset of that block's 96 characters; the 8 that
cancel are characters the reference itself lost (4a is separate). Model dump, page 10:

    block 6  TABLE top=168.82 colX=[39.69, 306.14, 380.84]  rows=4   <- correct 2-column grid
    block 7  TABLE top=225.01 colX=[39.69, 306.14, 406.05]  rows=4   <- correct 2-column grid
    block 8  TABLE top=158.00 colX=[307.0, 336.0, 425.0, 555.0] rows=6
             row 0 [DATE OF ISSUE\n27 November 2026, , ]
             row 1 [TIME, IST\n11:42, , ] …

Block 8 is a **second detection of the same grid** — a 4-column table starting at x=307 whose cells
hold `label\nvalue`. The `.docx` carries the block 4 times over (measured: each of `DATE OF ISSUE`,
`CLASSIFICATION`, `Confidential`, `REVIEW DUE` appears 4 times), i.e. blocks 6 and 7 once each and
block 8 twice (its cells hold two lines each). This is a model-level duplication and the `.docx` side
is paying for it too.

**Smallest change.** Do not emit a table whose rectangle is already covered by a table on the same page
— the cheapest form is: when a second table on a page shares ≥80 % of its rows' baselines with an
already-emitted table and its left edge lies inside that table's span, drop it. (Designing the exact
predicate needs the table builder's own numbers; what is *measured* is that block 8 is the whole 88.)

**Measured effect** (output-level: the 8 duplicated lines removed from page 10):

    t12 88 -> 0 PASS; t01 98.5 unchanged, t03 390 unchanged, t07 1120 -> 1119 unchanged
    -> 8/11, still failing the three below

**Confidence.** **High** that block 8 is the 88 and that removing it clears `t12`. **Medium** on the
"smallest change": the duplicate-suppression predicate is proposed, not built.

### 4b. `t01` 98.5, `t03` 390/421, `t07` 1120/1171 — one reference defect

**Which text.** 64 characters missing, all of them junk the **reference** invented. The biggest:
`ό`×13, `<`×4, `4`×3, `¬`×2, `è`×2, `ɛ`×2, `ə`×2, `ɵ`×2, `Ƀ`×2, `Ŭ`×2, `Ę`×2, plus a tail of
`H . > ʂ Ķ Ǭ Ű ɝ`.

**Mechanism.** This document is a multiscript specimen (Malayalam, Gujarati, Punjabi, Odia, Urdu,
Arabic, Russian …). Its Nastaliq and Naskh subsets carry `/ToUnicode` entries whose destination is
**empty** — `<03cc> <>`, `<00e8> <>`, `<0243> <>`, `<0282> <>` … Measured: **43 such CIDs** across the
document's fonts. For those glyphs PyMuPDF substitutes `chr(CID)`, so the reference text becomes

    src : 'اآ داèب'      'όʂض طوط ĶόŴی ں واɃό ض ح Ȋہے۔'
    txt : 'اآ داب'       'تضیہ د اوی ئی ر م اض طوط یں وا ح ہے۔'

The `.txt` (PDFBox) is right; the reference is not. PyMuPDF agrees with the reference, so this is not a
disagreement between two extractors about the same table — both are falling back on the code number.

**Measured inputs.** Stripping the non-ASCII fallback characters from the reference:

| | now | with the fallback stripped |
|:--|:--|:--|
| `t01` | 98.5 | **98.8** (still under the bar only because 16 ASCII-coded junk glyphs remain) |
| `t03` | source 421, 31 missing | source 391, missing only `¬` `è` (2 more empty-mapping CIDs I truncated from my list) |
| `t07` | 1120 vs 1171, `short` on 20+ symbols | `short` on `¬`, `è` only |

All 64 missing characters are accounted for by the 43 empty-destination CIDs — there is no other cause.

**Smallest change.** In `glyph_truth`, a glyph whose `/ToUnicode` destination is **empty** contributes
no character (today it contributes `chr(code)`). This is the same rule that would fix the two forms'
`t06` (§1c) — one instrument rule, three documents.

**Inferred effect.** With this and 4a, `t01` reaches 100 (the character deficit becomes 0, so the
`t01` cap at `verify_txt.py:1138-1140` zeroes the boundary-difference words), `t03` and `t07` have
nothing `short`, `t12` is 0 → **Prakashan becomes clean**.

**Confidence.** **High** that the 64 missing characters are all the empty-mapping fallback (measured,
one-for-one). **Medium** on the final clean verdict: I could not run a glyph-level version of the fix,
so the "all four clear" step is inferred from the measured inputs rather than measured end-to-end.

---

## 5. What each proposed change cleans

"Cleans" = the document ends with zero failing checks. Measured effects are marked ✓M (engine-built or
output-level measured), inferred ones ✓I.

| # | change | file | documents whose **failures** it clears | documents it makes **clean** |
|--:|:--|:--|--:|--:|
| P1 | `drawnByAppearance` guard in the `annotationRuns` loop | `PdfToWord.java:956` | 1 (600) | **1** ✓M |
| P2 | comment `/Contents` kept in the model, skipped by `TxtWriter` (Para flag) | `PdfToWord.java` + `TxtWriter.java` | — | (completes P1) |
| P3 | cell carry guard **+ a spill path for rejected glyphs** | `PdfToWord.java:7902` | 2 (both forms) | 0 on its own ✓M |
| P4 | body-exclusion rule for `t09` furniture keys | `verify_txt.py:1421` | 2 (both forms) | 0 on its own ✓M |
| P5 | `U+FFFD` dropped on **both** sides | engine + `verify_txt.py:357` | 2 (both forms) | 0 on its own ✓M |
| P6 | ZapfDingbats / no-Annex-D ⇒ no character | `verify_txt.py:520` (`glyph_truth`) | 1 (601) | **1** ✓M |
| P7 | duplicate table suppressed | table builder | 1 (Prakashan) | 0 on its own ✓M |
| P8 | empty `/ToUnicode` destination ⇒ no character | `verify_txt.py` (`glyph_truth`) | 3 (Prakashan + both forms' `t06`) | (completes P7 and P5) |

**Net, if everything lands:**

    P1+P2                      -> 600_reviewed_invoice_with_annotations      CLEAN   (5 -> 4 failing)
    P6                         -> 601_fillable_admission_form                CLEAN   (4 -> 3)
    P3+P4+P5(or P8)            -> 041122 + Fillable_filled                   CLEAN   (3 -> 1)
    P7+P8                      -> Prakashan_Print_Fidelity_Handbook          CLEAN   (1 -> 0)

    => 5 failing of 214 becomes 0 failing of 214.

Three of the eight changes are one-clause edits that each clean a whole document on their own
(**P1+P2 → 600**, **P6 → 601**, **P7+P8 → Prakashan**); the two bank forms need three changes together
because they fail three different checks for three unrelated reasons.

---

## 6. Corrections to what the repo currently says

1. **`verify_txt.py:326-330`** — "no document uses a Symbol or ZapfDingbats face" is false at HEAD:
   601 (2 characters) and `Account_Opening_Form_Fillable_filled` (5) draw one.
2. **`FINDINGS/25NOV-CELL-CARRY-GUARD-t12-vs-content-2005.md`** — its verdict reproduces exactly
   (the guard clears `t12` on both forms and costs 2 and 3 characters on `itr` and `mutual-fund`), but
   it is **incomplete**: the guard alone no longer clears `t12` — a *second* instance of the same
   construct (the mask's 4th `Y` on page 2) survives it, and only the tightened gap floor removes that.
   Both must be in the patch, and the character cost must be paid by re-routing the rejected glyph.
3. **`FINDINGS/29NOV-RELAY-…`** — it says 600 "still fails `t12` by exactly the sticky note's 30
   characters". At HEAD it is **83**: 30 (the note) **+ 53** (the FreeText sentence hoisted while its
   own `/AP` draws it). The FreeText half is a separate, unambiguous duplicate and needs no decision
   about comments at all — only the 30 needs the `/Text` policy call.

---

## 7. What was not measured

* No full-corpus re-convert or `regress.py --check` under any patch; the blast-radius claims are
  per-document censuses over all 214 PDFs (annotations: 1 doc; `U+FFFD`-declaring fonts: 2 docs;
  Annex-D dingbat faces: 2 docs), not full regression runs.
* No Google measurement, and no `.docx` scoring. P1's second half is specified so that the `.docx`
  cannot move; P3 and P7 are model-level and *will* move the `.docx` (both currently carry the
  duplication, so both should improve, but that is unmeasured).
* `TxtWriter.java` is excluded from `corpus-convert.py`'s cache key
  (`DOCX_EXCLUDES = ("TxtWriter.java",)`), so any P2-style change needs `corpus-convert.py --force`.
* The engine patches tried here (2.5 pt floor; cell-edge guard) were reverted; `git status` is clean
  and nothing was committed or pushed.
