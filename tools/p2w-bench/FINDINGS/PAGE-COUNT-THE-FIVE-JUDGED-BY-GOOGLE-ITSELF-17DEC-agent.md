# THE FIVE REFUSALS, JUDGED BY THE RENDERER INSTEAD OF BY THE WRITER — AND THREE ARMS THAT DID NOT MOVE THEM

Written 17 Dec 2026 by the fixer run that claimed the slot at 23:59 IST. Every number below is
copied from a tool or from a PDF this run rendered. Where a number is not clean, it says so.

## 0. The state this run started from, and the state it left

    python3 tools/p2w-bench/gverify.py --report | head -4

    before:  186 verified | 10 pass every check | 174 fail | 2 refused     53 of 244 NOT BUILT HERE
    after:   244 verified | 13 pass every check | 226 fail | 5 refused     0 not built

The corpus on the pod had been built by a `pod-prep` run that the 1607 MiB pod limit killed at
18:31 (`install-gate.sh` -> `pod-prep.sh` -> `corpus-convert.py`). 189 of 244 `.docx` were on disk
and no stamp had been written, so `gverify` answered over 186 rows and could not say anything about
the other 58. This run finished the build:

    python3 tools/p2w-bench/corpus-slice.py --budget 240 -j 2      # 55 converted, 0 failed
    DONE - 244 documents converted, stamp written for engine 562b4558250de5d3

**`244 of 244` now carry a verdict on the engine in the tree, on both legs.** The five refusals
this run then worked on were real refusals on the tree engine, not stale rows from an older build:

    google 5 of 244 refused, libreoffice 0 of 244 refused
    041122-Account_Opening_Form            renders 12, source 9
    Account_Opening_Form_Fillable_filled   renders 12, source 9
    Prakashan_Print_Fidelity_Handbook      renders 12, source 10
    eq-matrix-05                           renders  2, source 1
    itr-computation-with-slab-table        renders  2, source 1

## 1. What the renderer actually does — five Drive renders, one per document

Every earlier arm on this class was aimed at a `.docx` and judged by the writer's own model of it.
This run rendered each refused document through Google (upload -> `GOOGLEDRIVE_CREATE_FILE` as
`application/vnd.google-apps.document` -> export PDF) and measured the export. The renders are the
evidence; the model is the thing under test.

Per-page ink extent, Google's render against the source (`last y` = lowest ink in points of 842):

    041122-Account_Opening_Form   src 9  google 12
      p1 google 660.5  681 words | source 843.4  602 words
      p2 google 662.3  595       | source 843.4  545
      p3 google 400.5   99       | source 843.4  818     <- 442 pt of white on Google's page 3
      p4 google 654.0  577       | source 843.4  570
      p5 google 275.0 1812       | source 843.4 1809     <- 567 pt of white
      p6 google 227.2 1635       | source 843.4 1635     <- 616 pt of white

    itr-computation-with-slab-table  src 1  google 2
      p1 google 834.2  282 words, 47 blocks | source 842.2  304 words, 42 blocks
      p2 google  53.6   24 words            | (nothing: the source is one page)
      -> the spill is ONE row of the slab table, ~10 pt of content.

    eq-matrix-05  src 1  google 2
      p1 google 801.0  124 words | source 496.8  155 words
      -> Google lays 304 pt MORE than the page's own ink, on a page with 345 pt of white.

Three things follow, and none of them is "the page is 1 twip over":

1. **`041122` and `Fillable` are not hairline overruns.** Google lays page 1 with 681 words where the
   source page 1 has 602, and STILL breaks at 660 — the document's content is redistributed, not
   merely stretched. The three extra sheets carry 99 / 143 / 125 words and then a sheet with no text
   at all. `1111`-twip gap arithmetic cannot describe that.
2. **`itr` IS a hairline overrun**, and its arithmetic is exact: the writer's final page is
   `AUTOPAGE-FINAL spacing=16049` against `budget=16836` (787 tw = 39 pt of slack), the page carries
   `googleExtraTwSeen=866`, so the judged slack is **-79 tw**, and Google spills by one row.
3. **`eq-matrix` is over in the renderer and comfortably under in the model**: `written=8447`,
   `extra=4560`, `budget=16836` — the writer believes 191 pt of slack, and Google needs a second
   sheet anyway.

## 2. Why no existing arm can pay `itr` — measured, not argued

`itr`'s page carries ten `w:before` values. The largest is **292 tw**; the next nine are 203 and
below. The dose the judged-height family wants is `GOOGLE_UNDERCOUNT_TW (1531) - (-79) = 1610 tw`.
`shaveGapThatCanPay` refuses any gap under `FOOTER_SHAVE_MIN_TW (1500)` and refuses a partial
payment, so it correctly declines. **`itr` has no footer-scale gap at all** — its 41 rows are a slab
table with ordinary line spacing. The debt has to come out of the content, and no gap arm can
reach it. That is why nine attempts on this row have not moved it.

## 3. The arm that was built, measured over the whole corpus, and reverted

**`p2w.judgedpay` — pay a NEGATIVE judged slack out of a footer-scale gap.** The existing BODYGAP
arm (`DocxWriter.java:2947`) only acts inside `judgedSlackTw >= 0`, so a page whose own sum plus its
Google excess is already over the sheet is left exactly as written, and the squeeze below it never
runs either (`writtenTw > pageBudgetTw` in the writer's units alone). `itr` is at -79 and
`Prakashan` page 5 at -86 — both inside the dose a footer-scale gap could pay, and neither was
looked at.

Built, and measured through the pipeline (`corpus-slice.py --force`, carrier merge included):

    documents whose word/document.xml changed : 33
    of the five refused documents changed     : 0
    refusals cleared                          : 0

`itr` is in the 33-document no-change set because its largest gap is 292 tw (section 2). The arm
touches 33 documents and buys no refusal, so it was **reverted** — `git checkout` of the one file,
rebuild, and the corpus rebuilt at HEAD (verified: 244 of 244 docxml hashes match the store again).

## 4. The second arm: the row-box arm outside `autoPage` — changed nothing

`DocxWriter.java:10209`'s row arm is gated on `ctx.autoPage`, and `autoPage` is set only when the
page's flow ALONE fits (`writtenTw + googleExtraTwSeen <= pageBudgetTw`, :2592). `itr` is the
opposite case: its flow does NOT fit, so `autoPage` stays false, its 41 rows are written at a
1.15 em box that Google lays at 1.18 em, and the arithmetic said that is worth ~0.024 em per row —
**~10 pt over 41 rows, which is exactly the spill**.

A `ctx.rowBoxArm` flag was added and set for the squeeze ladder's re-run whenever
`writtenTw + googleExtraTwSeen > pageBudgetTw`. Result, measured through the pipeline with the
carrier merge:

    01_stamp_rotated_15deg_upright      SAME     <- control: the harness reproduces HEAD byte for byte
    041122-Account_Opening_Form         SAME
    Account_Opening_Form_Fillable_filled SAME
    Prakashan_Print_Fidelity_Handbook   SAME
    eq-matrix-05                        SAME
    itr-computation-with-slab-table     SAME

**Zero bytes changed on all five.** The arm's own inner scopes (`googleBoxTw > cellBoxTw`,
`googleBoxTw <= rowLineTw`, `cellBeforeTw + googleBoxTw > rowHeightTw`) do not hold on these rows,
so widening the outer gate reaches nothing. Reverted.

The control document is the part worth keeping: a conversion of `01_stamp_rotated_15deg_upright`
followed by `merge-anchor-carriers.py` reproduces the store's `docxml` hash exactly, so the harness
that measured this section is faithful and the "SAME" verdicts are real.

## 5. The trap that invalidated this run's first three tests — read this before measuring anything

`ConvertAll` on a PDF directory is **not** the pipeline's output. `corpus-convert.py` runs
`_merge_carriers()` on every `.docx` after the conversion, and that merge folds consecutive
`anchorShape()` carrier paragraphs — 179 on `041122`, 368 on `Prakashan`, 32 on `eq-matrix`. Each
carrier costs Google ~0.83 pt, so on `041122` the merge alone is **~148 pt**.

This run measured three arms on raw `ConvertAll` output before noticing, and all three were
invisible to the difference the merge makes:

    cantSplit suppressed        google 12 -> 14 (x2), 12 -> 19     NOT INTERPRETABLE
    autoEm=1.18                 google 12 -> 14 (x2), 12 -> 19     NOT INTERPRETABLE

Both were discarded, not reported as refutations, because a conversion that has not been through
the merge is up to 148 pt taller than the document the pipeline ships. **Any arm measured outside
`corpus-convert.py` / `corpus-slice.py` is measuring a different document.** The control in
section 4 is the way to prove the harness before trusting a verdict from it.

## 6. The one thing that DID clear a refusal — measured on both renderers

    -Dp2w.lineRule=auto    (convert 5 docs, merge carriers, one Drive render each, soffice for LO)

    document                              source   HEAD   lineRule=auto
    041122-Account_Opening_Form                9     12        12   same
    Account_Opening_Form_Fillable_filled       9     12        12   same
    eq-matrix-05                               1      2         1   CLEARED
    itr-computation-with-slab-table            1      2         2   same
    Prakashan_Print_Fidelity_Handbook         10     12        12   same

    LibreOffice: eq-matrix-05 1 page of 1, itr 1 page of 1 (unchanged at their source count).

`eq-matrix-05` renders at its source page count in **Google** with `lineRule=auto` and stays at one
page in **LibreOffice**. This is the first arm this run found that clears a Google refusal without
moving LibreOffice, and it is a flag the engine already has (documented in `ENGINE-FLAGS.md`:
`-Dp2w.lineRule=auto` took 8 of 10 refused documents from two pages to one on 08 Dec).

**It was NOT landed, and the reason is a number, not a preference.** `lineRule=auto` changes the
line rule of every flow line: on these five documents alone it rewrote 1039 + 518 + 132 + 137
`w:line` elements. Every document it touches needs a Google render and a LibreOffice score before it
can be defaulted, and `regress.py --check` refuses an engine whose changed documents are not
measured. That is a full-corpus job (244 uploads + exports), not something a single slot finishes.

**The next run's first arm is therefore: make `lineRule=auto` the default, rebuild, and measure the
whole corpus — Google first.** The predicted result is one refusal cleared (`eq-matrix-05`) and an
unknown number of check movements on the 239 documents the flag touches, which is exactly what the
full-corpus measurement has to answer.

## 7. What this run did NOT establish

* Whether `041122` / `Fillable` (12 for 9) have a mechanism at all in the writer's control. Their
  Google render redistributes content — page 5 carries 1812 words in 10 blocks and ends at 275 of
  842 — and nothing in the writer's page model describes a page that holds a third of the sheet.
  The 2653 anchored drawings and 378 `w:txbxContent` on this document are the only constructs of
  that size, and this run did not measure them separately.
* Whether `Prakashan`'s twelfth sheet is the `flushShapes` trailing carrier. The 17 Dec 11:05
  record on it is `cc26032089ec6e51`, not this tree; the arm needs a rebuild to test.
* The extra page's own geometry in `<name>.refused.pdf` — that file is not in any repository and
  cannot be re-made without a conversion.

## 8. Cost of each arm, so the next run can budget

    full corpus build (244, -j 2)       73-85 s per slice, 2-3 slices
    one document: convert + merge       ~11 s
    one document: Google render         ~20-30 s (upload + create + export)
    one document: LibreOffice render    ~4-8 s
    whole-corpus rebuild for a diff     ~4 min
    a 244-document Google measurement   ~2-3 h   <- the bar for defaulting a construct change

## 9. Independent replication of section 6 — reproduced exactly, with two corrections

A second agent, on its own clone at `a95a4a49c`, built the engine, converted `eq-matrix-05` twice
(control and `-Dp2w.lineRule=auto`), ran `merge-anchor-carriers.py` on both (32 carriers folded in
each), rendered both through Google and both through `soffice`, and counted:

    control      / Google Docs : 2
    treatment    / Google Docs : 1
    control      / LibreOffice : 1
    treatment    / LibreOffice : 1
    source PDF                 : 1

The claim reproduces on all five numbers. Two things it corrected, both of which matter to the next
run and are now part of the record:

1. **The extra page is not blank.** Control/Google page 2 carries the 3x3 determinant expansion of
   eq. (5), y 89.4 -> 205.5 pt, ~140 characters, and control page 1's text ends at 801.0 of 842.
   `eq-matrix-05` is an OVERFLOW, not a carrier-billing case - so `merge-anchor-carriers` is not what
   decides this document's count, even though the merge is required for the bytes to be the
   pipeline's.
2. **`lineRule=auto` wins by shrinking the whole flow, not by one line box.** Treatment's last text
   bottom is 636.9 against the control's 801.0 - a 164 pt difference - and `ConvertAll`'s own
   diagnostics move with it (`zeroGap` 6 -> 3, `zeroGapAnchored` 2 -> 1). That is a much larger
   effect than "1.18 em instead of 1.15 em", and it is the number the next run should explain before
   it defaults the flag: a 164 pt change on a page is big enough to move other documents' checks.
