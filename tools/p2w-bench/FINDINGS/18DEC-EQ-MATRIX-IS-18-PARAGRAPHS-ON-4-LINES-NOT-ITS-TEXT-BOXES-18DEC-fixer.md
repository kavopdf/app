# `eq-matrix-05` is 18 paragraphs standing on 4 lines, not 35 text boxes

18 Dec 2026, `:50` fixer, Stage A (`00_page_count`). Google refused 4 of 244, LibreOffice 0 of 244
at the start of this run (`gverify.py --report | head -4`). Six probes were built on the HEAD
bytes and each was rendered by Google Docs through `gpage-local.py`. Nothing was committed to the
engine: the arm that would carry this is named at the end and is not built.

    HEAD, re-measured live this run   2 pages   (source 1)
    v1  carrier runs -> first block   2 pages   all 36 drawings on page 1
    v2  carrier moved to body[0]      2 pages   identical to v1
    v3  18 paragraphs -> 1            1 page    ink bottom 729.2
    v4  the same 18 -> 4 by baseline  2 pages   page 2 ink 206.5 -> 93.7
    v5  HEAD minus 2 empty spacers    1 page    ink bottom 746.1
    v6  v4 plus the 2 spacers dropped 1 page    ink bottom 646.8

Every probe is lossless on content: 560 characters and 36 `w:drawing` elements in the HEAD file and
in every variant (`v4`/`v6` also drop two paragraphs that carry no text and no drawing).

## 1. The record is wrong about this document, and the probes say so

`18DEC-THE-FOUR-REFUSALS-ARE-FOUR-DIFFERENT-DEFICITS` and the 17 Dec census both name the
mechanism as *"35 `wps:txbx` boxes Google flattens into the flow"*. **The boxes are not the cost.**

* **v1** moves the trailing carrier's 17 runs into the document's first paragraph and deletes the
  carrier. After it, **all 36 drawings render on page 1** — at HEAD, page 2 carries 17 of them.
  **Page count: 2. Unchanged.** So Google moving those boxes between sheets costs no page.
* **v2** moves the whole carrier paragraph to the top of the body instead, which is the most
  conservative possible host change. Same result: 2 pages, identical last-page ink.
* What *is* on page 2 at HEAD is 140 characters of flow text — `det M = 1 · |4 5; 0 6| − 2 · …  (5)`
  — not a box. Page 2 has **0 images** once the carriers are hosted on page 1.

## 2. What the page is actually made of

The source draws this page as ~14 visual lines between y 68.8 and y 496.8. The HEAD `.docx` writes
**18 top-level paragraphs** for the region from the first matrix to the second determinant
(`word/document.xml` blocks 2..19), and the source draws that region on **four** baselines:

| source baseline | the paragraphs the writer emits | count |
|:--|:--|--:|
| y 131.6–144.2 | `[ ]`, `a`, `11`, `a`, `12`, `A = (1)` | 6 |
| y 145.9–157.8 | `a`, `21`, `a`, `22` | 4 |
| y 169.7–180.6 | `and its determinant is ∣ ∣`, `∣`, `a a ∣`, `12` | 4 |
| y 178.7–209.2 | `det A = … (2)`, `∣ ∣ 11 22 12 21`, `a`, `21` | 4 |

Every one of them is written with `w:line="13" w:lineRule="exact"` (0.65 pt) or similar. **Google
does not implement `lineRule="exact"`** — this repo has measured that since 13 Dec — so each
paragraph costs a full line box, and the render lays the six fragments of one matrix row as six
stacked lines. Measured on the live render: `a` at y 184.1, `11 a` at 195.1, `12` at 218.4,
`A = (1)` at 233.7 — one per line, where the source has them side by side on y 131.6–157.8.

* **v4** regroups exactly those 18 into the 4 the page drew, using the source's own vertical
  intervals (two boxes are on one line when their `[y, bottom]` intervals overlap by more than half
  the smaller one). Page 2's ink falls from **206.5 pt to 93.7 pt**: 113 pt recovered from 14 line
  boxes. The refusal does not clear — one empty paragraph still spills.
* **v3** merges all 18 into a single tabbed paragraph (crude: the fragments run together, so this
  is a mechanism proof, not a candidate) and the document renders **1 page**.

## 3. The two empty paragraphs are worth 147 pt, and they are load-bearing

`word/document.xml` blocks 21 and 24 are `<w:p>` with no run at all:

    <w:spacing w:before="1469" w:after="0" w:line="631" w:lineRule="exact"/>   (block 21)
    <w:spacing w:before="590"  w:after="0" w:line="254" w:lineRule="exact"/>   (block 24)

They are the table spacers `DocxWriter.table()` writes because *"OOXML gives a table no
before-spacing of its own"* (`DocxWriter.java:8875-8877`), and their `w:before` is
`t.rowTopPt - flowTopPt(ctx)` (`:8913`) — the distance from where the flow will be to where the page
drew the table's top rule. Together they carry 2059 tw of `w:before` (103 pt) plus 885 tw of
`w:line` (44 pt).

* **v5** deletes them and the document renders **1 page**. **This clear is not a fix.** Deleting the
  spacer moves the table 73.45 pt up off the y the page drew it at, which is the displacement the
  whole page-count class is not allowed to buy. v5's render runs to ink bottom 746.1 where the
  source ends at 496.8; the spacers were holding content where the page put it.
* **v6** is v4 plus the deletion — also 1 page, ink bottom 646.8 — and it is the same trade.

So the honest statement is: **the refusal is one page of overrun, the fragment stacking is 113 pt of
it and the two spacers are the rest, and only the stacking can be recovered without moving ink.**

## 4. The arm this names, and why it was not built this run

`isRow(List<Box>)` (`DocxWriter.java:5925`) already answers "do these boxes stand on one baseline",
and `flowRow` (`:5944`) already writes one paragraph with a tab stop at each field's measured x —
the construct that keeps a row on one line in Word, LibreOffice and Google. What the writer lacks
is the **same test ACROSS consecutive `Para` objects**: the reader hands it one `Para` per fragment,
each with a single box, so `isRow` never sees a row.

The change is a per-page merge in `pageBody`, immediately beside `pinShortParas(page)`
(`DocxWriter.java:3691`), on the pattern that function already sets:

* consecutive `Para`s, none `pinned`, `stamp`, `heading > 0` or list-bulleted;
* two boxes are on one line when their `[y, bottom]` intervals overlap by more than half the smaller
  height — measured on this document to group the sub/superscript fragments (87 % overlap) and to
  refuse the next matrix row (0 %);
* their x ranges disjoint and increasing;
* the merged `Para` carries the concatenated `boxes`, `runs` **and** `lines`/`lineX`/`lineY`/
  `lineSize`, so `writeTxt` emits the same lines in the same order and the `.txt` leg cannot move;
* scoped to a page whose model already overruns the budget, so a page that fits today is not
  touched by a byte — the same scope every landed arm on this class uses.

31 of the 244 documents carry two or more consecutive `w:line <= 30` fragment paragraphs (counted
this run; `416_many_tiny_pages`, the exempt one, carries 900). That is the blast radius, and it is
small enough to measure on Drive in one run — which is the measurement this run could not afford
after the six renders it spent finding the mechanism.

## 5. What would overturn this

* A Google render of **v4** that clears `eq-matrix-05` on its own. Then the spacers are not part of
  the refusal and the merge alone is the arm.
* A full-corpus measurement of the merge showing a document displaced on the pixel leg. Then the
  scope is wrong and the arm needs the "page already overruns" gate tightened further.
* Evidence that Google charges an empty `w:p` less than a full line box. Then §3 is wrong and v5 is
  a real fix rather than a displacement.

## 6. Reproduce

    # probe scripts, /scratch/work/probe/ in the 18 Dec 18:26 run
    python3 movcarr.py <head.docx> out_v1.docx 0 26      # carrier runs -> block 0
    python3 merge3.py  <head.docx> out_v4.docx           # 18 paragraphs -> 4 by baseline
    python3 dropempty.py <head.docx> out_v5.docx         # delete the two spacers

    # then, per variant: platform upload -> gpage-local.py --tag <name> --s3key <key>
    python3 tools/p2w-bench/gverify.py --report | head -4

---

## 7. The engine arm was BUILT and it is REFUTED. Read this before rebuilding it.

The merge described in §4 was written into `DocxWriter.mergeLineParas`, compiled, and converted.
It fires — 9 merges on `eq-matrix-05` with `-Dp2w.debugMerge=1` — and the document's paragraph
structure comes out right: `[ ]`, `a 11 a 12`, `A = (1)`, `a 21 a 22` are four paragraphs where the
source draws four lines. Two things went wrong, and the second is fatal:

1. **The first form deleted 35 drawings.** It merged the 17-box carrier paragraphs as well, the row
   emitter took those anchored boxes as *fields*, and the document went from 36 `w:drawing` elements
   to 1. Fixed by requiring `boxes.size() == 1` on both sides — a fragment is one box, always.
2. **The corrected form is still worse in Google: 2 pages, and the surplus sheet's ink goes from
   206.5 pt to 316.7 pt.** The reason is not the merge, it is what the merge changes downstream. The
   writer routes a page's lines into page-anchored text boxes only while the page is over budget
   (`ctx.positioned`); the merge makes the page fit the model, so the same lines are emitted as
   **flow** paragraphs instead — 24..31 of the arm's `document.xml`, where HEAD has two carriers
   holding 34 anchored boxes. Flowed, they are taller in Google than anchored, and the surplus sheet
   gets *fuller*.

So the docx-level probe (v4, §2) and the engine rule are not the same change: v4 merges the
fragments **and leaves the carriers alone**, while the engine's own routing decision turns the
carriers into flow once the page fits. **Any future arm on this must merge the fragment paragraphs
without changing the page's fit test** — or must anchor the merged row, not flow it. The engine
change was reverted; `DocxWriter.java` is at HEAD and the corpus is untouched.

---

## 8. The post-write arm was built, measured on the whole corpus, and REFUSED. This is the number.

The regroup was then written as a post-write step (`corpus-convert.py` calling `fragrow.py`
after `merge-anchor-carriers`), which keeps the engine's routing untouched, so it is the probe
rather than the refuted engine arm. The corpus was rebuilt and every changed document measured.

**38 of 244 documents change** (`fragrow.py --census` reports 48 carrying the pattern; 38 actually
have two fragments that share a line). Each was rendered by Google Docs through the release-asset
path, and the page counts were written into the store by `gcheck.py`:

    refusals    Google 4 -> 3 of 244     LibreOffice 0 -> 0
    clean       13 -> 13                 denominator 244, not 207
    eq-matrix-05                        2 -> 1 pages   CLEARED
    041122 / Fillable / Prakashan       12 / 12 / 11  unchanged
    the other 34 changed documents      all at their source page count

**And `regress.py --check` REFUSED it**, on the leg that matters more than the page count:

    docx: 29 document(s) fail MORE of Google's 42 checks than the committed results:
      304_package_insert_small_print  2 -> 6 failing
      311_fir_police_form             5 -> 6
      317_rti_response                3 -> 5
      335_msds_safety_data_sheet      5 -> 6
      372_timesheet_grid              3 -> 4
      380_runbook_terminal_output     5 -> 6
      392_statistical_console_output  3 -> 6
      407_id_card_front_back          3 -> 6
      417_rotate180_and_mirrored      1 -> 4
      600_reviewed_invoice_with_annotations 4 -> 7   (+19 more)

So the arm buys one page count with 29 documents' fidelity. **That is the trade the class is not
allowed to make**, and the gate stopped it, which is the gate working. The change was reverted, the
corpus rebuilt at HEAD, and the 38 store rows re-measured from HEAD assets: `--report` reads
`244 verified | 13 pass every check | 4 refused` again.

### Why it is wrong in general, and what would make it right

The regroup decides "one drawn line" from the fragment's own `w:before`, because the emitted `.docx`
carries no baseline. That is enough for `eq-matrix-05` — whose fragments are contiguous along x, one
`a` touching its own `11` at `x = right` to the hundredth of a point — and it is wrong for the 29,
where the fragments are separate visual lines that happen to declare a similar `w:before`.

The test that would separate them is the one only the engine has: **two fragments are one word when
the second's `x` equals the first's `right`**. On `eq-matrix-05` that is exact (`a.right = 295.05353`,
`11.x = 295.054`). Nothing in the emitted XML carries it, so the rule has to be applied where the
`Box` geometry is - and there it hits the routing problem in §7 unless the page's fit test is
evaluated on the unmerged list.

`tools/p2w-bench/fragrow.py` is committed as the instrument, not as the fix: `--census` is cheap and
read-only and answers "how many documents carry this pattern", `--regroup` reproduces every number
above. It is NOT wired into the pipeline.
