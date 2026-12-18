# THE CONTROL WAS THE TOOL, AND THE TWO FORMS RENDER AT ONE POINT

**19 Dec 2026, fixer slot 02:00.** Stage A. Google refused 3 of 244, LibreOffice 0 of 244.
Three rows, all `[page-count]`. This run changed no document and claims no document.

---

## 1. The "control failure" that cost the last run its arms was a defect in the tool

The 19 Dec 00:55 run closed with:

> the control was supposed to read 12/12/11, which is what the store says. It did not, and a
> clean build of the same engine hash emits different bytes (1452 paragraphs against 1273).
> So no arm on this class can be judged until the control is re-measured on the bytes the tree
> actually builds.

That conclusion is wrong, and it was produced by `cache-vs-build.py`.

`cache-vs-build.py` built with **`ConvertOne`**. The corpus is not built by `ConvertOne`. It is
built by `ConvertAll` plus `ReadingOrder.apply()` plus the two post-conversion merges
(`merge_anchor_carriers`, `merge_baseline_paragraphs`). Those three steps delete paragraphs:

    document                              ConvertAll   -carriers  -baselines   after
    041122-Account_Opening_Form            1452 p       179         0            1273 p
    Account_Opening_Form_Fillable_filled   1488 p       181         0            1307 p
    Prakashan_Print_Fidelity_Handbook      1271 p       368         3             900 p

1273 and 1307 are exactly the paragraph counts of the cache files and exactly the `docxml` hashes
the store recorded. So the tree **does** rebuild the store's document byte-for-byte by content;
the tool was comparing it against a document no corpus build produces. Same engine hash, two
different documents, because the two builders are different programs.

### The fix, and its measurement

`cache-vs-build.py` now imports `corpus-convert.convert_shard()` (so it cannot drift from the build
it witnesses), writes its keys to a temp directory (a witness must not edit the evidence), and
compares **every zip entry by name and content** instead of the whole-file sha - two builds of one
document differ in every entry's mtime, so a file-level hash calls every rebuild MOVED.

    BEFORE  cache-vs-build.py --stems <the three refusals>
            0 of 3 rebuild to the bytes in the cache; 3 do not        [EXIT 1]
    AFTER   cache-vs-build.py --stems <the three refusals>
            3 of 3 rebuild to the DOCUMENT in the cache; 0 do not     [EXIT 0]
    AFTER   cache-vs-build.py --stems-from <20 documents>
            20 of 20 rebuild to the DOCUMENT in the cache             [EXIT 0]

**And it still catches a real divergence** (a tool that always says "same" is worse than none):
with `CACHE` pointed at a copy of `041122` whose `w:sz w:val="2"` was changed to `"3"`,

    MOVED 041122-Account_Opening_Form  cache 39c2e6a2d53f (1273 p)  build eb49bacc387c (1273 p)
    0 of 1 rebuild to the DOCUMENT in the cache                       [EXIT 1]

`regress.py --check` on the full corpus: **PASS**, no document worse, both formats.

---

## 2. The two Account forms render 46,880 characters at ONE POINT. The source draws them at 6.

This is a content defect, not a page-count defect, and it is bigger than the refusal that hides it.

    source PDF   chars by size: 6.0 -> 17236, 6.5 -> 11208, 6.53 -> 10006, 10.0 -> 6909, ...
    our render   chars by size: 1.0 -> 46880, 10.0 -> 3187, 11.0 -> 139     (50,206 total)

In the docx: **1445 of 1445** `w:sz` values in `041122` are `w:val="2"` (1 pt); **1443 of 1466**
in `Account_Opening_Form_Fillable_filled`. It is specific to these two: a random 12 of the corpus
read 0.0 % to 3.2 %, and `Prakashan` 2.5 %.

### Why: the size is in the text matrix, and the engine reads the Tf operand

The page's own operators, from `041122-Account_Opening_Form.pdf` page 1:

    /TT0 1 Tf
    6 0 0 6 71.3276 493.7383 Tm
    (\(Father Name is mandatory, if PAN is not provided\))Tj

The drawn size is `1 x 6 = 6 pt`. The `Tf` operand is 1. `PdfToWord` line 2227 takes the size from
`TextPosition.getFontSize()`, which is the **unscaled text-space** size, and its own comment states
the belief that this is "the same number without the rounding" as `getFontSizeInPt()`. That is true
only when the text matrix does not scale - which is the common case, and not this one.

**A patch was written and it did not move this document.** `PdfToWord` has a second, hand-written
content-stream walker whose `addMark()` computed the device size as `|fontSize| * |CTM|`, and the
missing text-matrix scale was added there (`device = |fontSize| * |Tm scale| * |CTM|`, compiled
clean). Rebuilding `041122` through the corpus path then produced **`w:sz="2"` 1445 times again,
1273 paragraphs, unchanged** - because the table model's `t.sizes` does not come from that walker.
The patch was reverted. **The live site is `PdfToWord:2227`, the `TextPosition` path, and it was not
changed.**

### What it is NOT: the font size is not the page-count lever

Measured in Google, on the tree's bytes, one Drive name per arm:

    control (HEAD bytes)                        12 pages
    every w:sz 2 -> 12 (6 pt, emitted only)     15 pages   <- worse
    TableText style 10 pt -> 1 pt               12 pages   <- inert

So the 1 pt is already the engine's own fit; shrinking it further is not available, and enlarging it
makes the refusal worse. **Any arm that doses the declared size is dosing a number the page count
does not read.** That is a bound on the whole class, and it cost three measurements to establish.

---

## 3. One store row is stale and nothing noticed

`gverify.py --report` says `244 of 244` current on the engine in the tree. For `Prakashan` that is
true of the *source hash* and false of the *document*:

    store holds   docxml e26d74a2601b269a...  (903 p, Google 11)
    tree emits    docxml 447288bd42770edf...  (900 p, Google 11 - re-measured this run)

`merge-baseline-paragraphs.py` landed 56 minutes after that row was measured. `engine_now()` hashes
`app/.../engine/*.java` only, so it covers neither `tools/engine-verify/ConvertAll.java` nor
`merge-*.py`, and the row stayed CURRENT through a change to the document it names. The page count
happened to be 11 either way, so nothing was harmed this time; the witness is what is missing.
`grestamp.py --stamp` on a byte proof is the mechanism that exists for this and is still not in the
fixer's loop (OWNERSHIP.md §4b).

---

## 4. What the next run starts with

* The control is honest. Any arm on this class can now be judged.
* `041122` 12 / `Fillable` 12 / `Prakashan` 11, all three re-measured this run on the bytes the
  tree emits, on fresh Drive names (`ctrl-19dec-0200`, suffix `ctrl0200`).
* Delete the 26 tables of `041122` and Google renders the source's 9 (prior run, arm F). The
  surplus is inside the tables.
* Ruled out by measurement, not by reasoning: the text size (15 pages at 6 pt), the style size
  (inert), 97 % of the 2653 anchored shapes (inert), `hRule=exact` (clips, then Google refuses),
  `cantSplit` (inert), cell margins (already 0).
* Still open: the last page, which is neither the row-height ladder nor the cell `w:before`.
* **And the 1 pt text is a separate, larger job than the page count** - it is why these two
  documents cannot be "one page-count fix from clean". Fixing it changes the size the table model
  lays out, so it must be measured on the full corpus, Google and LibreOffice, not on a sample.

---

## 5. Arm L clears all three refusals and must NOT be landed

Measured this run, on the bytes, one Drive name per arm (`arm-rowfloor-all3`, suffix `rowfloor3`):

    HEAD bytes                             12 / 12 / 11
    arm L: every w:trHeight -> val="1" hRule="atLeast", every w:before -> 0
                                            9 /  9 / 10      <- the source counts exactly

**Google refusals 3 -> 0.** And it is a false fix, which is why it is not landed.

Arm L does not shave the row floor, it deletes the table geometry: `hRule="atLeast" val="1"`
lets Google lay each of the 88 rows at its own 0.75 pt lattice point, so the tables collapse to
a sliver at the top of the sheet. The page count then matches because the flow no longer fills
twelve sheets - not because the content was laid out correctly.

The 42 checks say so, on `041122` scored against its source for the first time (it has always been
refused, so it has never carried a score):

    041122-Account_Opening_Form   GOOGLE 26/47
    fails: 04_chars_missing 05_chars_extra 10_font_sizes 14_filled_shapes 17_matched_runs
           18_displacement 23_line_pitch 32_stroke_lines 34a_span_size_match 37_super_subscript
           38_list_markers 42_justification_edges 43_within_10pt_x 44_header_footer
           45_char_accuracy 47_margins 59_shape_anchor 60_text_column_right_edge
           62_table_columns 65_table_span_down 66_table_cell_width

and against the corpus it would be the worst document in it:

    scored documents 241, median 40 passes of its denominator, mean 40.2
    documents at or below 26 passes: 0 of 241

So a page-count arm that reaches 9 by collapsing the tables buys the refusal at the price of the
document. **Do not build a fourth variant of it.** What is needed is an arm that reaches 9 while
the rows still carry their source heights - i.e. one that stops Google inflating each declared row
by its 0.75 pt lattice step WITHOUT discarding the declaration, which is the opposite of arm L.

### The bound this run establishes, in one line

The two forms cannot be "one page-count fix from clean": their text layer renders at 1 pt (§2) and
their table geometry, kept faithfully, does not fit nine sheets in Google. Both have to be fixed,
and the second one cannot be fixed by throwing the geometry away.
