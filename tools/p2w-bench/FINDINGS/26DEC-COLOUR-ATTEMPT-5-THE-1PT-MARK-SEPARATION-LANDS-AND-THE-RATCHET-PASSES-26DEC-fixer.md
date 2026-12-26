# 26 DEC — `defect-group:colour`, attempt 5/6: THE PER-BASELINE COLOUR-MARK PICK WITH A 1.0 pt MARK-SEPARATION MARGIN LANDS. `text-held-twice-shadow-text` Google 42/47 → 43/47, LibreOffice 42/47 → 44/47, p2w share@5 **56.12 → 46.33** (attempt 4 read 59.95). LANDED.

**Run:** fixer, 26 Dec 13:56 IST slot · **Row:** `defect-group:colour`, frozen ·
**Outcome: kept (landed)** · **Stage:** B — Google refused **0 of 244**, LibreOffice refused
**0 of 244**; snapshot **10 of 68 frozen rows still open** at the start, 10 at the end (this
attempt improves a document, it does not close the row: 33 of the 34 `13_text_colours` failures
remain).

## Why attempt 4 failed, measured

Attempt 4 (`26DEC-COLOUR-ATTEMPT-4-...md`) ranked the "behind" colour marks in
`PdfToWord.ColourWalker.colourAt()` by across-baseline distance `|perp|` before the along rule. It
cleared `13_text_colours` on `text-held-twice-shadow-text` in both renderers, but the p2w table read
**share@5 56.12 → 59.95** and `regress.py --check` refused it.

A read-only sub-agent this run isolated the cause by rebuilding the HEAD `word/document.xml` with
one subset of the flips at a time (LibreOffice render, `benchmarks/p2w.py position()`):

* the six `w:color` values that moved are runs 9, 11, 13, 15, 18 (the 9 pt body and price lines,
  `#FFFFFF` → `#1C1C1C`, which is the gain) and **run 6, the 14 pt heading, `#111111` → `#FFFFFF`**;
* the heading is drawn twice **0.35 pt along, 0.20 pt across** the baseline — one operator redrawn,
  not two lines. Under the bare perp rule the white copy's glyphs take the white mark (`|perp|` 0 vs
  0.2); the .docx writes the two heading copies as **adjacent inline runs of one paragraph**, so the
  white copy pushes the visible heading 291 pt right and it wraps: source ink 45.5–336.7 pt becomes
  rendered ink 336.7–589.3 pt. The heading flip alone reads **69.74**; body flips alone **46.33**;
  heading + body **59.95** (the measured attempt-4 number).

So the fix is a margin: **the perp answer wins only when the mark it prefers and the mark the along
rule prefers are more than 1.0 pt apart on the page** — two marks closer than that are one mark
redrawn. The three pairs this document turns on: heading **0.40 pt** (must not fire), price block
**1.58 pt** (must fire), body block **2.83 pt** (must fire).

## The change (one file, `PdfToWord.java`)

`ColourWalker.colourAt()`: new `behindPerp` / `samePerp` (+ their `|perp|` and the along winners'
`|perp|`), collected inside the existing `if (along >= -tol)` block; the returns at the end of the
loop prefer the perp answer only when `samePerpAbs < sameAbs` and the two marks are more than
`markSep = 1.0f` pt apart. Ties and ordinary pages keep the old along answer.

Engine `86cd59adce42ed88` (7 s), corpus converted 244/244 (3.4 min).
`word/document.xml` moved on **5 of 244**: `041122-Account_Opening_Form`,
`Account_Opening_Form_Fillable_filled`, `305_vaccination_certificate`, `350_question_paper`,
`text-held-twice-shadow-text` — the same five as attempt 4.

## Measured — Google (primary)

release `p2w-colour5-26dec` (5 .docx) ·
`gcheck.py --tag p2w-colour5-26dec --suffix col5-26dec` (5 of 5 scored, 0 refused):

| document | HEAD Google | this arm | change |
|---|---:|---:|---|
| `text-held-twice-shadow-text` | 42/47 | **43/47** | **gained `13_text_colours`** |
| `041122-Account_Opening_Form` | 26/47 | 26/47 | — |
| `Account_Opening_Form_Fillable_filled` | 24/47 | 24/47 | — |
| `305_vaccination_certificate` | 39/47 | 39/47 | — |
| `350_question_paper` | 39/42 | 39/42 | — |

0 lost, 0 refused.

## Measured — LibreOffice (whole corpus restamped on the arm engine, 244/244)

`text-held-twice-shadow-text` 42/47 → **44/47** (+`13_text_colours`, +`25_invisible_text`);
`305_vaccination_certificate` 45/47 → **46/47** (+`59_shape_anchor`); every other document
unchanged. **0 documents lost a check.**

## Measured — the p2w table and the ratchet (the clause that refused attempt 4)

Full corpus re-measured on the arm engine (`benchmarks/gate.py --budget 270` × 7 until
**243 of 243** scored):

    RANKING.csv  text-held-twice-shadow-text  share@5 56.12 -> 46.33   (attempt 4: 59.95)
    STATE.json   ratchet: improvements [text-held-twice-shadow-text -9.79], regressions []
                 verdict "OK: no regressions against baseline"

`regress.py --check` → **PASS** ("nothing got worse in both formats, and the table matches this
engine"), after the docx table was stamped and the LibreOffice store restamped to this engine
(`gverify.py --lo-stale`, 244/244). `regress-txt-gate.sh` → **GATE: PASS**.

## State landed

    commit eae504669  (pushed)
    engine 86cd59adce42ed88   corpus 244/244   RANKING.csv 243/243   LO store 244/244
    Google clean 28 of 244 (unchanged)   LibreOffice clean 75 of 244 (unchanged)
    Google refused 0 of 244   LibreOffice refused 0 of 244
    snapshot: 10 of 68 frozen rows still open (defect-group:colour attempt 5 of 6)

## Artifacts

    release   p2w-colour5-26dec (5 .docx)
    ledger    ATTEMPTS.json defect-group:colour attempt 5/6, kept
    agents    colour narrow-rule read (found the heading pair); stamp rotation arm read (no landable
              arm that clears 35_rotation in both renderers - recorded, not attempted)
