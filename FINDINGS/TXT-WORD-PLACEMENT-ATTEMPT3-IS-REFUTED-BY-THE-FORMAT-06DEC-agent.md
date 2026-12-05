# Attempt 3 on .txt word placement: the predicate exists, and it cannot fire on the document it must fix

06 Dec, agent slot. Read-only: nothing built, nothing converted, nothing in the tree touched. Numbers are
quoted from the tree's records (*recorded*) or measured here on the one corpus document that ships in the
repository, `602_bookmarked_annual_report.pdf`, by replaying `textOf`'s rules over its glyphs (*measured*).

## Verdict

**The format cannot express it and the class should be closed with that number.**

The predicate the question asks for is writable, is safe, and fires **zero times on both documents it is
supposed to fix**. It is not a near miss: on `406_passport_mrz_page` the page's own gap is 3.5 pt where the
predicate needs 7.2 pt, and the pad the .txt needs there is 7 spaces. Those two numbers differ by a factor of
two for a structural reason (below), so no threshold, tolerance or variant of the same idea closes it.

## The predicate, as code

It has to be a word-gap emitter, because on these pages the space is often a **space glyph**, not a gap: the
existing `sb.append(' ')` branch never fires for `406` (its word boundaries are space glyphs with `gap=0.0`,
recorded as BLOCKER 2), so the predicate must own both the inserted space and the space glyph.

```java
/** Spaces to emit before glyph i (the first glyph of a word). One, or a pad to the page's column. */
private static int txtGapSpaces(List<Glyph> gl, int i, int cur, float firstX, float prevWordRight) {
    Glyph g = gl.get(i);
    if (TXT_CHARW <= 0f) return 1;
    float gap = g.x - prevWordRight;                  // the page's own gap, word to word
    int   tgt = Math.round((g.x - firstX) / TXT_CHARW);  // the column the page draws
    boolean pageDrewAColumn = gap >= 2f * TXT_CHARW;  // (A) the .txt would carry a column here anyway
    boolean rightEdgeIsColumn = isAmountToken(gl, i); // (B) this word's right edge is a column
    boolean lineEndsInAmount  = isAmountToken(gl, lastWordStart(gl)); // (B') anything moves its end
    if (pageDrewAColumn && !rightEdgeIsColumn && !lineEndsInAmount && tgt > cur) {
        return tgt - cur;                             // pad forward only, never back
    }
    return 1;                                         // unchanged: one space
}
```

Three properties are load-bearing and each was chosen against a measured failure:

- **(A) `gap >= 2 * TXT_CHARW`** is the question's condition read on the page side. Two cells is exactly
  `SEP` (`gate_metrics.py: SEP = re.compile(r"(?: {2,})")`), so the .txt is already carrying a column there
  and the pad only corrects where it sits — it cannot *create* a piece.
- **(B) / (B')** "never touch a word whose right edge is a column". On `602` the amount is **not a separate
  cell** — it is the tail of the same drawn line (`"Shareholders' funds            1,204.86"`, one span,
  one line, x=48). So the amount's end column is `prefix length + token length`, and padding any word
  *before* it moves the amount too. The guard therefore has to freeze the whole line, not just the amount.
- **pad forward only.** Attempt 2's break was caused by *consuming* the drawn space run and re-emitting
  `round((x-firstX)/cw)` spaces; a forward-only pad leaves a longer run alone.

## Where it goes

`PdfToWord.textOf` (`PdfToWord.java:4631`), at the two points that emit whitespace: the
`if (prevAdvances && (gap > gs * 0.18f || gap < -gs * 0.6f) && !endsWithSpace(sb))` branch (line ~4664),
and the `sb.append(g.text)` for a glyph whose text trims to empty. `cur` is `sb.length()` — `sb` is
per-line, so it is already the .txt column.

It cannot go anywhere else: `TxtWriter.appendPara` (`TxtWriter.java:1241`) sees only `para.lines`, which are
strings — the glyph x's are gone — and its row logic already places whole *cells* at `column(lx, charW)`,
which is why a cell's column is right today and a word's is not.

The plumbing cost is the loop the previous attempt died in: `TXT_CHARW` must be the **document's** weighted
width (`TxtWriter.documentCharWidth`, line 1773), which is computed from the finished model, i.e. after
`textOf` has run. A static hand-off or a two-pass conversion is required, and it is the whole reason this is
not a three-line change.

## The two documents it must fix

**`406_passport_mrz_page` — OF to 27, INDIA to 33.** Measured (recorded, `TXT-WORD-GAP-COLLAPSE...`):
`REPUBLIC x=40.0 x1=95.0` (8 chars, 6.88 pt/char), `OF x=98.5`, so the page's gap is **3.5 pt**. The
document's ruler is `0.6 x 6 pt = 3.60`, so `2 * TXT_CHARW = 7.2 pt`. `3.5 >= 7.2` is **false**: clause (A)
does not fire, and `OF` stays at 20. `INDIA x=117.3` sits 3.5 pt past `OF`'s right edge, same result. The
pad that would land the column is `target 16 - cur 9 = 7` spaces — 7 columns of padding authorised by a
0.97-column gap.

**`table-with-merged-cells`** (the letterhead that attempt 3 broke). No PDF in the repository — *not
measured here*. The recorded output `BLUE    HARBOUR       LOGISTICS      PVT.  LTD.` implies pads of 4, 7,
6 and 2 columns, so the page's gaps there are ≥ 4 cells and clause (A) **fires on all four boundaries**
(*inferred* from the recorded pads and an advance ≤ charW). This is the predicate's worst property: the
justified and letter-spaced lines that made 213 documents regress are precisely the lines whose gaps are
wide, so (A) selects them instead of sparing them.

## The two it must not break

**`602_bookmarked_annual_report` t13.** Measured here, all seven page-2 amount rows:

| HEAD .txt end col | page col | geometric end | drawn run |
|---|---|---|---|
| 39 | 20 | 28 | 12 spaces |
| 39 | 20 | 26 | 10 |
| 39 | 19 | 25 | 14 |
| 39 | 16 | 24 | 26 |
| 39 | 21 | 27 | 15 |
| 39 | 19 | 27 | 17 |
| 39 | 16 | 24 | 26 |

t13 passes today because every end is 39 — and 39 is **the drawn space run, not a column**: the page's own
x's put these amounts at seven different ends. Any rule that replaces the run with the page's column makes
`len(set(ends)) == 7` and t13 reports `source=1, txt=0`, exactly as attempt 2 measured. With clause (B')
and a forward-only pad the column is untouched — but the page's column is also *behind* the current one in
all seven rows (20 < 31, 16 < 31), so the rule is a no-op. **On `602` the predicate fires 7 times (the only
7 of 93 word boundaries with a gap ≥ 2 cells, all of them amount boundaries) and places 0 words.**

**The other 213.** *Recorded*: attempt 2 changed 228 of 244 .txt files, improved 0, regressed 213. Clause (A)
as written would make that breakage systematic rather than incidental, since it selects wide gaps.

## Why no variant of this idea works

Let `a` be the page's advance per character and `c = TXT_CHARW`. The column the page draws is
`(x - firstX)/c`; the column the .txt already reaches is `(x - firstX)/a` in characters, because the text
between them is the same characters. So

    target / cur  =  a / c

`406`: `a = 6.88`, `c = 3.60`, ratio **1.91** — the .txt must add 7 columns where the page has 1 gap, and the
padding needed exceeds the gap in columns by `n*(a/c - 1)` = `8 * 0.91` = 7.3, which is the 7 spaces
observed. A rule that fires only where the page's gap is already a column can never authorise a pad that is
seven times the gap. `602`: `a ≈ 4.4`, `c = 5.40`, ratio **0.81** — the .txt is *wider* than the page in
columns, so the target is behind `cur` and a forward-only pad does nothing while a backward pad breaks t13.

So the two requirements do not merely resist being satisfied together — they point in opposite directions on
the two documents. The passport's expectation is already off by one under this arithmetic (`INDIA` computes
to 32, expected 33): the same ratio appearing as rounding drift.

## The measurement that proves or refutes it

It does not need a corpus conversion. Instrument `txtGapSpaces` with a fire counter and run the two
documents:

    fire == 0 on 406_passport_mrz_page      -> the predicate cannot fix the defect: close the class
    fire  > 0 on 406                        -> (A) was read on the page side; then run 244 and the gate
                                               must show improved > 0 for the attempt to be worth making

Predicted, from the numbers above: **0 fires on 406, 0 placements on 602** (7 fires, 7 excluded by (B')).
I have already run the `602` half of this by replaying `textOf` over its glyphs; the `406` half is arithmetic
on the recorded advances and needs one build to confirm.

The alternative is not a writer patch but a change to what a column separator *is* — a tab, or a
fixed-width convention agreed with every reader (`SEP`, `_txt_pieces_by_page`, `_ruler`'s per-cell split,
t13's `AMOUNT_ANY_RE`). That is a format decision.

## Marked

- *measured here*: `602` charW 5.40; 93 word boundaries, 7 with a gap ≥ 2 cells, all of them amount
  boundaries; HEAD end column 39 on all seven; geometric ends 28/26/25/24/27/27/24.
- *recorded*: 406's advances and 3.5 pt gap; the attempt 2/3 corpus numbers; the letterhead's padded form.
- *inferred*: that (A) fires on all four letterhead boundaries (from the recorded pads — that PDF is not in
  the repository); that `602`'s t13 pass is an artefact of the drawn run (from the seven distinct geometric
  ends, not from a t13 run).
- *not stated in any source read*: whether `REPUBLIC OF INDIA` is one drawn line or three cells. The single
  spaces at 11/20/23 imply one line; the 406 PDF is not available to confirm.
