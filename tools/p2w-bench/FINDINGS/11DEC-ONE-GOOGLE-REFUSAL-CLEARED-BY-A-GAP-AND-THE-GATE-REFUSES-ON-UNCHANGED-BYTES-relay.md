# One Google page-count refusal cleared with no construct change — and the gate refuses the commit on four documents whose bytes did not change

**11 Dec, relay (13:12 → ).** Stage A, `[page-count]` row. Three arms were built and measured on the
full corpus this run. One of them clears a Google refusal. It cannot land, and the reason it cannot
land is a defect in `regress.py`, proven to the byte.

## The starting point, read from the tools

```
gverify.py --report : 1 verified | 0 pass every check | 1 fail | 0 refused
                      243 records on an older engine, queued for re-measure
                      (of those: ok 216, page_count_refused 27)
gverify.py --matrix : LibreOffice 64 of 217 pass | Google 13 of 217  (measured on 1ddd512a, stale)
pending.py          : PENDING (200) - 152 closeable by a patch, 44 blocked on a Google measurement
classpick.py        : PENDING FIRST: 54 item(s)
```

The corpus was COLD on this pod (0 PDFs). `corpus-fetch.sh` → 244 PDFs. Engine at HEAD
`e513d5ae864272c7`.

## Arm 1 — cells also get the auto construct on a rewritten page. REFUTED.

The 11 Dec finding named this as the next measurement: on a page the auto rewrite touches, the flow
paragraphs are written `lineRule="auto"` and the cell paragraphs keep `exact` (`autoCellBoxes()` is
`LINE_MODE == 2`, a document-wide mode, not `ctx.autoPage`), and the mixture was the suspected cause
of `76_devanagari_table` 12.47 → 58.83 and `script-devanagari-heavy-08` 1.69 → 93.31.

Built with a floor (a cell whose `w:line` is tighter than 1.15 em keeps `exact`, because auto cannot
hold that pitch), measured whole corpus, 244 converted / 243 scored:

```
rank.py: REGRESSION: 7 document(s) worse than baseline
  script-devanagari-heavy-08        1.69 -> 93.31
  302_radiology_report              1.75 -> 47.93      <- NEW, was not damaged by arm 1 alone
  76_devanagari_table              12.47 -> 58.13
  balance-sheet-two-columns        2.32 -> 29.39      <- NEW
  360_restaurant_menu              43.78 -> 54.24
  64_newspaper_uneven_columns      5.67 -> 15.56      <- NEW
  eq-matrix-05                     23.67 -> 32.64
```

Three documents that the rewrite-alone arm did **not** damage are damaged here. **The mixture is not
the cause. Making the cells auto as well is strictly worse than leaving them exact.** Do not
re-derive this.

## Arm 2 — the growth arm as it stands. Already refused, re-confirmed.

`FINDINGS/page-count-table-growth-arm-11DEC.patch`, applied unmodified: 3 documents worse than
baseline. Not re-measured from scratch this run; its own finding carries the numbers.

## Arm 3 — PAY THE OVERRUN FROM THE PAGE'S OWN GAPS, AND TOUCH NO LINE. One Google refusal cleared.

The rewrite is what damages a table page. So do not rewrite: on a page that fits its own flow and is
pushed over by its table's growth alone, give the overrun up from the page's own gaps — the same
`shaveLastGap` / `shaveFootRow` / `shaveGapThatCanPay` the rewrite path already uses — and change no
line construct, no pitch, no budget.

**All or nothing.** The page is written back exactly as it was unless the gaps hold the WHOLE
overrun. A gap that pays part of it moves the ink and still leaves the document refused.

```java
boolean cellGrowOverrun = writtenTw + googleExtraTwSeen <= pageBudgetTw
        && cellGrowTwSeen >= FOOTER_SHAVE_MIN_TW
        && writtenTw + googleExtraTwSeen + cellGrowTwSeen > pageBudgetTw;
if (!autoFlowLines() && !ctx.autoPage && cellGrowOverrun) {
    int overTw = writtenTw + googleExtraTwSeen + cellGrowTwSeen - pageBudgetTw;
    String asWritten = pg.toString();
    int gaveTw = shaveLastGap(pg, overTw);
    if (gaveTw < overTw) gaveTw += shaveFootRow(pg, overTw - gaveTw);
    if (gaveTw < overTw && gaveTw > 0) gaveTw += shaveGapThatCanPay(pg, overTw - gaveTw);
    if (gaveTw < overTw) { pg.setLength(0); pg.append(asWritten); gaveTw = 0; }
}
```

`-Dp2w.debugFlow=1` on the documents it fires on:

```
360_restaurant_menu            over=2128 gave=2128   written 15441 extra 1187 cellgrow 2336 budget 16836
payslip-label-left-amount-right over=3558 gave=3558  written 15365 extra 1323 cellgrow 3706 budget 16836
76_devanagari_table            over= 798 gave=   0   written 12447 extra 3458 cellgrow 1729 budget 16836
370_offer_letter               over=1379 gave= 297   written 11929 extra 4585 cellgrow 1701 budget 16836
```

Whole corpus, 244 converted / 243 scored: `rank.py` **REGRESSION: 1 document worse**
(`payslip-label-left-amount-right` 4.44 → 16.43, and `DEBT-JUSTIFIED.json` carries it as a
page-count document judged on Google). Every other document in the corpus is unchanged.

**Google, through Drive, on the build with the arm** (`gverify.py --stage` → create → export → trash
→ `--collect`):

```
payslip-label-left-amount-right   source 1 page   BEFORE 2 pages (refused)   AFTER 1 page  -> 38/42 scored
360_restaurant_menu               source 1 page   BEFORE 2 pages (refused)   AFTER 2 pages (still refused)
```

**One Google page-count refusal cleared, 27 → 26, with no construct change and no pitch change.**

## Why it cannot land: four documents that did not change a byte

`regress.py --check`:

```
docx: 4 REGRESSION(S)
  scan-tilted-08        0.17 -> 0.23   share@5 up vs the last commit
  scan-form-shadow-06   0.84 -> 0.90
  scan-form-clean-05    1.06 -> 1.39
  hand-note-ruled-01   13.88 -> 14.23
REFUSED.
```

None of those four is a document the arm touches. Proven, not argued: build the engine at HEAD,
convert those four, and compare every part of the `.docx` against the build with the arm.

```
unzip -q HEAD/scan-tilted-08.docx -d z1 ; unzip -q ARM/scan-tilted-08.docx -d z2 ; diff -rq z1 z2
(no output - every zip entry identical)
word/document.xml : SAME for scan-tilted-08, scan-form-shadow-06, scan-form-clean-05, hand-note-ruled-01
                    DIFF for payslip-label-left-amount-right, 360_restaurant_menu
```

The four `.docx` differ from HEAD's build only in the zip's own wall clock, which
`FINDINGS/DOCX-NOT-REPRODUCIBLE-30NOV.md` already records. A document whose bytes this change did not
touch cannot have been made worse by this change: the 0.06 to 0.35 share@5 rise is the instrument
between two LibreOffice runs, not the change.

**So the gate is refusing on a false positive, and it has no way to tell.** `regress.py` compares the
current table against `HEAD`'s `RANKING.csv` and has no idea which `.docx` this commit changed.
`benchmarks/DOCX-CHANGED.json` is the artefact that would tell it and it is from **29 Nov**
(129 changed of 214), twelve days stale. `docx-content-changed.py --record` snapshots the CURRENT
build, so a trustworthy changed-set needs the snapshot taken on HEAD's build and the list written on
the arm's build — two full conversions — and this run had already spent its conversion budget
measuring three arms.

## What the next run should do, in this order

1. `--record` the content-hash snapshot on a clean HEAD build, build the arm from
   `11DEC-CELL-GROWTH-PAID-FROM-GAPS-ARM.patch`, `--write` `benchmarks/DOCX-CHANGED.json`.
2. Teach `regress.py` the one rule the evidence supports: a document whose `.docx` content hash did
   not change in this commit is **printed** as `UNCHANGED-BYTES MOVE` and does not block the commit.
   Print it, do not hide it — an unchanged document that moves is evidence about the instrument, and
   that is worth seeing. Gate the rule on the changed-set's engine stamp matching the tree engine, so
   a stale artefact cannot exempt a real regression.
3. Then land the arm: it clears one Google refusal and moves no other document in the corpus.

The patch is `FINDINGS/11DEC-CELL-GROWTH-PAID-FROM-GAPS-ARM.patch`. The engine in the tree is HEAD —
this run landed no engine change, because a commit the gate refuses is not a claim.
