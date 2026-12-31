# 18_displacement: the AUTOPAGE rewrite's effect on the page's own sum, over the 46 solo documents

**1 Jan 2027** · fixer run (slot 02:55 IST) · diagnosis only, no engine change landed.
Engine `0bb317f05f7da4c8`, corpus warm 244/244. Google clean **46** of 244, LibreOffice **80**,
refused **0/0**, `snapshot.py` CLEAR, `classpick.py` -> `18_displacement`.

## 0. The question this run asked

`classpick.py` says 18_displacement is the only class in the .docx half with a document its check
alone can finish: 46 documents fail ONLY that check (`benchmarks/gverify/*.json`), and no other check
id has a single solo document (re-derived this run from the store three ways, identical).

Attempts 89-107 have been about the *pitch*: the auto floor line, the face box, the staircase rung,
the spacer fold, the auto-line over-read. None of them asked whether the page the writer emits is
the page the source drew **in total height** — i.e. whether `spacingTw` of the page that is finally
written equals the exact page it replaced.

## 1. What was measured

`-Dp2w.debugFlow=1` on each of the 46 solo-18 documents, one `ConvertOne` each, on the engine in
the tree. The `AUTOPAGE` line reports `exact=<spacingTw of the page before the rewrite>` and
`auto=<spacingTw of the page the rewrite wrote>`.

| | documents |
|---|---:|
| the AUTOPAGE rewrite fires and SHRINKS the writer's own page sum | **31** |
| the AUTOPAGE rewrite fires and GROWS it | **11** |
| the rewrite does not fire at all | **4** |

Total shrink over the 31: **57 570 twips** (median 1 604 tw = 80.2 pt per document; the largest is
4 094 tw = 204.7 pt on `table-with-no-header-row`). Total growth over the 11: 7 493 tw.

The four the rewrite does not touch: `306_clinical_protocol_synopsis`,
`335_msds_safety_data_sheet`, `393_spectrum_peak_table`, `417_rotate180_and_mirrored`.

Largest shrinkers (twips, exact -> auto):

    table-with-no-header-row            16310 -> 12216   (-4094)
    362_price_list_dense                15920 -> 12332   (-3588)
    mobile-bill                         16219 -> 12856   (-3363)
    eway-bill                           16268 -> 12927   (-3341)
    marksheet-subject-left-marks-right  15926 -> 12712   (-3214)
    salary-slip-corporate               16234 -> 13029   (-3205)
    341_shipping_manifest               11507 ->  8305   (-3202)
    320_balance_sheet_statutory         15640 -> 12501   (-3139)

## 2. What the shrink IS, measured on two documents

A temporary `-Dp2w.dumpExact` (added, used, reverted; nothing committed) wrote the page XML the
rewrite replaced. Comparing it with the page the writer finally emits:

`table-with-no-header-row` — the flow's six paragraphs before and after:

| # | text | exact before+line | auto before+line |
|---|---|---:|---:|
| 1 | `Vehicle MH-12-KT-4471 · driver R. Pawar` (header, 11 pt) | 1040 + 13 = 1053 | 0 + 240 = 240 |
| 2 | `Vehicle log sheet — October 2026` (13 pt) | 427 + 13 = 440 | 141 + 240 = 381 |
| 3 | hairline spacer (1 pt) | 172 + 75 = 247 | 172 + 75 = 247 |
| 4 | `Columns, in order: …` (7 pt) | 231 + 10 = 241 | 80 + 240 = 320 |
| 5 | `Total distance for the month: …` (7 pt) | 270 + 10 = 280 | 110 + 240 = 350 |
| 6 | footer line (6 pt) | 4500 + 9 = 4509 | 98 + 240 = 338 |

The table's 26 `w:trHeight` rows are identical in both (9540 tw).

So the shrink is **two terms and they are not the same kind**:

1. **the footer leaves the flow.** In the exact page the running foot is a flow paragraph whose
   `w:before` is 4500 tw (the gap the page itself left between body and foot). The rewrite writes
   it as a real `word/footer1.xml` (present in the emitted .docx, absent from the exact page) and
   the body loses 4 171 tw with it. **This is correct** — the foot is then the renderer's footer,
   not 425 pt of white space in the body.
2. **the page-top gap is dropped.** The first flow paragraph goes from `before=1040` to
   `before=0` — 813 tw (40.6 pt) — and that is **not** a construct the writer asked for: the
   paragraph is still a flow paragraph, still at the top of the body, and the source draws it
   52.0 pt below the page top (margin 800 tw = 40 pt, header baseline 52.52 pt). Measured the same
   way on `320_balance_sheet_statutory` (536 -> 0), `41_coloured_headings_white_bg` (1230 -> 0),
   `22_invoice_four_columns_txtpos` (1190 -> 0), `balance-sheet-two-columns-of-figures`
   (1057 -> 0): **5 of 5 documents checked lose the page-top gap**.

## 3. The honest negative: it does not explain the displacement

Pearson r between the page-sum delta and the document's `worst_dy` over the 42 documents the
rewrite touches is **-0.267**. The 31 shrinkers average `worst_dy` 83.0 pt; the 11 that grow
average 74.7 pt. Term 1 above is legitimate and dominates the sum, so the shrink is not a defect
and must not be read as one.

**What is left as a real, unclaimed defect is term 2 alone: the page-top gap the rewrite drops.**
It is small (40.6 pt on the one document measured in full) and it is the one thing the rewrite
changes that the source does not ask for.

## 4. What this rules out, and what the next run should take

* **Ruled out:** "the AUTOPAGE rewrite collapses the page and that is the reflow". The collapse is
  the footer moving to `word/footer1.xml`; it is correct and it does not correlate with dy.
* **Left open and measured, not yet attempted:** the first flow paragraph's `w:before` is 0 in the
  rewritten page where the exact page had the source's page-top gap (1040 tw on
  `table-with-no-header-row`). Where it is computed is not yet located — the exact pass reaches it
  through the hairline box (`topGap = targetY - LINE_BASE*linePt` = 52.5 - 0.8*0.65 = 52.0 pt =
  1040 tw, arithmetic confirmed), and the auto pass writes 0 with `line=240`, which is the shape
  `spacing()` produces when `beforeTw = 0`, so the loss is upstream of `spacing()` in the
  rewritten pass and not in the auto branch itself. The next run should take that one question.
* **Not re-tried:** the auto face box (attempts 95-104, landed only under the drift-chain scope),
  the staircase rung (106), the auto-line over-read (107), the cell Google box (100). Each has a
  measured refutation in ATTEMPTS.json.

## 5. Reproducing

    bash tools/p2w-bench/corpus-fetch.sh && bash tools/p2w-bench/jdk-fetch.sh
    bash tools/p2w-bench/build-engine.sh
    cd tools/engine-verify
    java -Dp2w.debugFlow=1 -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
         ConvertOne /scratch/work/p2w/corpus/<name>.pdf /tmp/dbg_<name>
    # grep AUTOPAGE: exact=<before> auto=<after> budget=<pageBudgetTw>
