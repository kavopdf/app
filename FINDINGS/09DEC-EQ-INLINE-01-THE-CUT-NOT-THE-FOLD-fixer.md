# eq-inline-01 — the clause on its own row is a CUT, not the fold; the cut can be suppressed and it measures better, but Google-safe refuses the page it makes

**Run:** 09 Dec 2026, relay slot 00:16 IST · **class:** `regression:eq-inline-01` (row 1 of `pending.py`)
**Engine measured:** `668c411aa45e6bb8` (patch built and measured, then REVERTED — the tree is back on `4aa94e96eca2c907`)
**Outcome:** `reverted`. The construct measures better on two documents and the gate refuses it. Numbers below.

---

## 1. What is actually wrong on eq-inline-01

Not the superscript fold, and not the mean-size pitch. The page draws its first body line as **one
baseline** and we write it as **two paragraphs**:

```
y=116.27  x=72.00   The area of the circle is A = πr          (ends 228.01)
y=112.50  x=228.50  superscript "2"  (raised 3.77 pt, ends 233.0)
y=116.27  x=237.27  and the circumference is C = 2πr, so the ratio A/C = r/2   (to 523.28)
```

The clustering puts the raised "2" on a line of its own — correct, that is what the fold below is for.
Then the **segment pass** in `toLines` measures the gap between the end of "r" (228.01) and the start of
"and" (237.27) as **9.26 pt against an outlier of 6.0** and cuts. The clause is written as a paragraph
of its own at `x=237.27`, i.e. a whole clause pushed onto a new row and indented 237 pt.

`.docx` before the patch:

```
1  'The area of the circle is A = πr2'                                  ind 72.0
2  'and the circumference is C = 2πr, so the ratio A/C = r/2'           ind 237.2
```

The hole is left by the exponent: the raised run sits *above* the baseline, not between the words, so
the host line's own glyph sequence has a gap where the "2" is drawn.

## 2. Attempt 1 — merge the split in the clustering loop (a NO-OP, measured)

`toLines` clusters by comparing each glyph with the **previous glyph**. A look-back of up to six raw
lines ("does this glyph share a baseline with any recent line") puts the two halves back together, and
it does: the raw line then holds 68 glyphs. The segment pass **cuts it again** — the cut is downstream
of the clustering. Measured: eq-inline-01 **6.16 → 6.16** (nothing), eq-matrix-05 23.67 → 23.87.

## 3. Attempt 2 — a script standing in a gap is not a gutter (measured, then refused)

The rule: a gap is only a field boundary if nothing is drawn in it. The filler has to be a **script** —
a line smaller than the host (≤ 0.9 × host size), off its baseline by 0.2…0.55 em, of **at most three
glyphs** — and a gap wider than **1.5 em** still cuts whatever stands in it.

Both bounds are measurements, not taste:

* without the 1.5 em cap, eq-matrix-05's cell subscript blocks ("1112") span the 18.9 pt and 39.4 pt
  gaps between neighbouring cells exactly and weld the matrix's columns into one line: **23.67 → 35.42**;
* without the three-glyph cap, a four-glyph subscript row still fills a ≤1.5 em gap: 23.67 → 24.26;
* with both, eq-matrix-05 is **23.67**, unchanged.

Full corpus, 244 converted / 243 scored on engine `668c411aa45e6bb8`:

| document | before | after | Δ |
|:--|--:|--:|--:|
| **eq-inline-01** | **6.16** | **4.86** | **−1.30** (text recall 96.83 → 98.41) |
| **eq-display-02** | **2.35** | **1.66** | **−0.69** |
| eq-mixed-06 | 8.25 | 8.31 | +0.06 |
| eq-fraction-03 | 2.75 | 2.80 | +0.05 |
| eq-integral-04 | 10.52 | 10.57 | +0.05 |
| eq-matrix-05 | 23.67 | 23.67 | 0 |
| journal-2col-with-footnotes | 6.31 | 6.31 | 0 |
| 10_stamp_as_image | 5.90 | 5.90 | 0 |
| 07_stamp_over_table | 2.70 | 2.70 | 0 |
| 19_hanging_indent_txtpos | 0.00 | 0.00 | 0 |

`regress.py --check`: **PASS**, both formats, no document worse. `rank.py` published 243 scored rows,
0 regressions.

The paragraph really is repaired — the clause is back in the line it belongs to:

```
1  'The area of the circle is A = πr2 and the circumference is C = 2πr, so the ratio A/C = r/2'  ind 72.0
```

### Why it was refused

`google_safe.py` (run inside `regress.py --check`) refuses the commit:

```
eq-inline-01: w:drawing 28 now, the mark has 15 for this document
eq-inline-01: wp:anchor 28 now, the mark has 15 for this document
eq-inline-01: w:spacing-letter 3 now, the mark has 2 for this document
eq-display-02: w:spacing-letter 14 now, the mark has 11 for this document
REFUSED. This commit would land a regression or an unmeasured engine.
```

Counted in the emitted `.docx`: the page carries **28 `<w:drawing>` / 28 `<wp:anchor>`** and **23 of
them sit in one paragraph** — the writer has taken the page's *positioned* path (`DocxWriter.para` →
`pinnedBoxes` / `anchorBox`, entered when `ctx.positioned` is set or a gap exceeds `gapCapTw`) and
written one anchored text box per line. Google does not read the text of a floating drawing, so this is
the "PDF wearing a .docx extension" construct the gate exists to refuse, and it is refused with no
override.

**So the improvement is real in LibreOffice and unusable in Google.** The next attempt on this row has
to put the clause back into the line **and** keep the page in the flow — the question is why the merged
paragraph trips `gapCapTw`/`ctx.positioned`, not whether the cut should be suppressed.

## 4. Do not repeat

* Folding less (`sameFace()`), unfolding, `w:position`, keeping the host's own size, a 30 % clustering
  tolerance, `rowParts == 1`: all refuted earlier, see `SUPERSCRIPT-FOLD-DIGEST.md`.
* Merging the two raw lines in the clustering loop: measured, no-op (the cut is in the segment pass).
* Suppressing the cut **without** a flow-safe writer path: measures −1.30 / −0.69 and is refused.

## 5. Numbers a later run needs

* the gap that cuts eq-inline-01: **9.26 pt** (228.01 → 237.27), outlier **6.0**, host size 10.91 pt;
* the exponent: x 228.50…233.00, raised **3.77 pt**, one glyph;
* eq-inline-01's row carries 5 attempts; this run used 2 of them (one no-op, one refused).

## 6. A tool defect this run hit, and did not work around

`pending.py` hands the row out as `regression:eq-inline-01` and says "pass this to `skip.py --attempt`
and `attempt.py --class`". `skip.py` accepts it (recorded, 2/5). **`attempt.py` refuses it**, with
`--force`:

```
refused: 'eq-inline-01' is not a class in benchmarks/DEFECT-CLASSES.md.
```

`attempt.py:121 CLASS_RE` matches `content-…`, `single-element-far-out`, `t\d+_…`, `\d+[a-z]?_…` and
`none` — a pending-row id (`regression:eq-inline-01`) and its document name (`eq-inline-01`, which the
per-document table of `benchmarks/DEFECT-CLASSES.md` row 220 does carry, with the status `OPEN`) match
none of them. So a **regression row can never record an attempt in `ATTEMPTS.json`**, and `report.py`
reads that file: this run's report says "0 attempt(s)" while the attempt store says 2 of 5. The
regression kind has 5 attempts by the prompt and no way to spend one in the ledger it names.
