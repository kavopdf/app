# The fragment merge clears eq-matrix-05's page count and costs four documents - closed

**12 Dec 2026, fixer slot (17:53 IST). STAGE A. Attempt on `page-count:eq-matrix-05`.**

Stage A, read live at the start of the run, in this order:

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 211 fail at least one | 20 refused (page count)
    python3 tools/p2w-bench/pagecount.py
      Google refused 20, LibreOffice refused 7, refused by both 4, Google-only 16
    python3 tools/p2w-bench/pending.py | head
      PENDING (242)

So the only row this run may take is `[page-count]`, and the tree was measured (store 244 of 244 on
`30b5fab92ee3657c`, the engine in the tree).

## What was built

The arm the 12 Dec 01:58 finding named and did not build: **merge the fragments that share a line.**

Two edits, both in `PdfToWord.java`:

* `touching(prev, next, pageWidth)` - a new predicate next to `sameRow`. It accepts a pair that
  **touches**: no white space between them (`next.x - prev.right` in `[-1.0, +1.5]` pt), on a
  near-baseline (`|dy| <= max(1.2, 0.40 em)`), same column, not rotated, not past the paper.
* `toParagraphs`' grouping joins the line into the paragraph before it when `touching` holds, and
  `buildPara` appends that fragment's **runs** to the box before it instead of opening a box of its
  own - so the pair gets no tab stop (a tab stop would be pushed clear of the text before it by
  `flowRow`'s 0.4 em and move the fragment 4 pt right of where the page drew it).

`sameRow` could never do this: it demands a gap wide enough to become a tab stop, so a pair with
0.31 pt between them was refused by construction and the grouper closed the paragraph.

## Why this document

`-Dp2w.debugParas` (added by this run) on the shipped bytes, top-level paragraphs of page 1:

    PARA [x289.29 y140.83 s10.91 a]      <- paragraph 1
    PARA [x295.05 y142.47 s7.97 11]      <- paragraph 2, gap 0.31 pt, baseline 1.64 pt apart
    PARA [x313.98 y140.83 s10.91 a]      <- paragraph 3
    PARA [x319.75 y142.47 s7.97 12]      <- paragraph 4

The page draws `a11 a12` as one line at y=132.3. The engine wrote four top-level `<w:p>`, each with
`w:line="13" w:lineRule="exact"`. Google does not honour `exact`: it lays a full line box per
paragraph, so 26 source lines became 32 Google lines and the one-page document came back as two.

## Measured, one Drive render per arm, same instrument (`gmeasure.py`)

| arm | Google pages | page 1 content | page 2 |
|:--|--:|:--|:--|
| HEAD (control) | **2** | 671.9 pt, 123 words | 104.4 pt, 49 words |
| merge, stretch zeroed on the merged box | **1 - page count matches** | 654.1 pt, 244 words | - |
| merge restricted to a size change (sub/superscript only) | 2 | 756.6 pt, 186 words | 193.4 pt, 58 words |
| merge, stretch inherited from the first fragment | 1 | 654.1 pt | - |

The restricted arm is **worse than HEAD** in Google (756.6 pt against 671.9): the same-size fragments
are what the page needs merged, and restricting to the sub/superscript case does not clear the page.
The inherited-stretch arm clears the page but `google_safe.py --check` refused it - see below.

## Why it cannot land

The full corpus was converted on the merge engine and re-measured 243/243
(engine `eb44963ae4cd83ea`). `regress.py --check`, full corpus, both formats:

    docx: 4 REGRESSION(S)
      78_mixed_english_devanagari_line    68.11 -> 70.17   share@5 up
      script-tamil-01                     75.64 -> 81.40   share@5 up
      eq-mixed-06                         70.67 -> 71.47   share@5 up
      eq-inline-01                         6.16 ->  6.18   share@5 up
    debt ratchet: eq-matrix-05 33.92 -> 65.18 JOINED

Eleven documents' `.docx` changed (content hash, not zip clock): `78_mixed_english_devanagari_line`,
`Prakashan_Print_Fidelity_Handbook`, `eq-display-02`, `eq-fraction-03`, `eq-inline-01`,
`eq-integral-04`, `eq-matrix-05`, `eq-mixed-06`, `script-gujarati-04`, `script-mixed-indian-07`,
`script-tamil-01`.

**The cause is the mechanism itself.** A page that cuts a word or a formula into fragments a point
apart is reproduced faithfully only while each fragment keeps the x the page drew it at. Merged into
one box, the renderer lays the concatenation from its own metrics, and every glyph after the join
drifts. That is why the four documents above get worse and why `eq-matrix-05` itself goes 33.92 ->
65.18 on the pixel measure: the page count is right and the line is drawn as one line, but its
glyphs are no longer at the x the source has.

`w:position` would put the dropped subscript back, and it is **not available**: `google_safe.py`
lists it as ignored by Google (`vertical-raise`), so using it to buy LO fidelity is a construct
Google does not honour.

## Two narrower arms, both measured

* **Restrict the merge to a size change** (a real sub/superscript). `google_safe.py --check` passes,
  but `eq-matrix-05` is back at 2 pages and laid **taller than HEAD** (756.6 pt against 671.9). Dead.
* **Keep the first fragment's `stretchPt`.** `google_safe.py --check` REFUSED: `w:spacing-letter`
  11 -> 16 on `eq-display-02` and 2 -> 6 on `eq-inline-01`. A merged box has no word-gap measurement
  across the join, so `stretchOf`'s own guard (shortfall vs the gaps that explain it) cannot be
  applied to it; zeroing the merged box's stretch is the conservative branch of that same rule and
  is what the landing arm above carries.

## State at the end of the run

* **Engine reverted to HEAD.** Corpus rebuilt on HEAD, `regress.py --check` **PASS** on the full
  corpus and both formats.
* Google 20 refused / LibreOffice 7 refused - **neither count moved in a committed tree.**
* `page-count:eq-matrix-05` recorded as attempt 2/5 with every number above.
* `tools/p2w-bench/gmeasure.py` used for all four renders; nothing in Drive was deleted.

## What a future attempt on this class must do

The construction is still the right idea - one line of the document is one paragraph - but it must
reproduce each fragment's **drawn x**, not the concatenation's natural advance, and it may not use a
construct Google ignores to do it. Nothing in this run's measurements says how; the four candidate
constructs (`w:tabs` at the measured x, `w:position`, `w:spacing`, a table cell per fragment) are
each already refused on a measured render - `w:tabs` by `flowRow`'s 0.4 em clearance which this run
measured as a 4 pt right shift, the other three by `google_safe.py`.
