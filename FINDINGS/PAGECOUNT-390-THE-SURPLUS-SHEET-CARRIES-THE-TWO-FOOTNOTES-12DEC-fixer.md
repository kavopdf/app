# 390_wide_data_appendix: the surplus sheet carries the page's two footnote lines, and the arm that would move them cannot fire

**12 Dec 2026 · fixer slot (claim 22:53 IST) · STAGE A · `[page-count]` row 236 · engine reverted to `30b5fab92ee3657c`**

## The numbers this run started on, read from the tools

```
gverify.py --report  : 244 verified | 13 pass every check offered | 211 fail at least one | 20 refused (page count)
gverify.py --matrix  : LibreOffice 66 of 224 pass every check | Google 13 of 224
                       measured on 30b5fab92ee3657c, tree 30b5fab92ee3657c - 244 of 244 on both legs
pagecount.py         : Google refused 20, LibreOffice refused 7, refused by both 4, Google-only 16
pending.py           : PENDING (241) - 212 closeable by a patch, 29 blocked on a Google measurement
classpick.py         : refused, PENDING FIRST
```

Both refusal counts are above zero, so STAGE A is the only work and `[page-count]` the only row.
Row 236, `390_wide_data_appendix`, is the first page-count row in `pending.py`'s order with zero
attempts.

## What the surplus sheet carries - measured, not inferred

The recorded verdict said only `pages: 2, want: 1`. This run put the document through Drive by hand
(copy to `/scratch/output` -> `upload` -> `GOOGLEDRIVE_CREATE_FILE` with
`mimeType=application/vnd.google-apps.document` -> `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`) and
read the exported PDF:

```
pages: 2   page 1 rect 842 x 596 (landscape)

page 1  lowest ink  360.43 pt   - 236 pt of the sheet left empty below it
page 2  chars 188
        y 544.7  "Units: Temp C, Cond uS/cm, TDS mg/L, Turb NTU, DO mg/L, BOD mg/L, COD mg/L, ..."
        y 556.7  "Below detection limit reported as < 0.01. Methods: APHA 22nd edition."
```

Those are the page's **last two lines**, and in the source they are drawn at exactly 544.7 and 556.7
pt - the renderer has not moved them, it has put the sheet's own bottom edge between them and the
table. **Page 1 is 60 percent full and the document is refused anyway.**

The source page, for comparison:

```
table header      y 44.1 - 49.5
rows S01..S18     y 57.1 .. 283.5     (13.0 pt apart, 19 rows incl. header)
                  ... 261 pt of blank page ...
footnote line 1   y 544.7 - 550.7
footnote line 2   y 556.7 - 562.7     <- the source's lowest ink
```

## The mechanism, in the writer's own numbers

```
-Dp2w.debugBudget=1 on 390_wide_data_appendix:
BUDGET written=11227 flow=11227 extra=727 pinned=1311 cellGrow=2280 budget=11904
```

11904 twips = the 595.3 pt sheet. `written + extra + pinned = 13265` is over it, so the page is
already being rewritten in the auto construct - confirmed in the bytes: the flow paragraphs on this
page are `w:line="240" w:lineRule="auto"`.

The footnote paragraph is **not** a flow line, it is a positioned one:

```
<w:pPr> ... <w:spacing ... w:before="5153" w:after="0" w:line="240" w:lineRule="auto"/> ...
```

5153 twips = 257.65 pt, and 287.35 (the modelled table bottom) + 257.65 = 545.0 - the source's own y,
placed correctly. The gap is spent in full because `inFootBand(ctx, b.y)` is true: the line sits at
0.914 of the sheet, inside the 0.90 foot-band test, and that branch exists so a running footer keeps
its real gap instead of being clamped.

The table is where the model and Google part. Every cell paragraph is the hairline construct:

```
<w:p><w:pPr><w:pStyle w:val="TableText"/><w:spacing w:before="202" w:after="0"
        w:line="7" w:lineRule="exact"/></w:pPr>...
```

202 twips of `before` plus a 0.35 pt `exact` line. LibreOffice honours `exact`, so the cell advances
202+7 = 209 twips and the row's `w:trHeight w:val="260" w:hRule="atLeast"` holds it at 13 pt - the
source's own row pitch. Google Docs does not implement `exact`: it lays its own line box and charges
`before` on top of it, so the cell advances ~202 + 1.15 em of 5 pt = ~317 twips and the row grows to
it. **19 rows x ~3 pt = the 73 pt by which Google's table is lower than the model's**, and 257.65 pt
of gap on top of it puts the footnote lines at 618 and 630 pt on a 596 pt sheet.

This is the construct `DocxWriter.java:273-280` names in its own words ("one page becomes two"), and
it is the same unpaid cell term the 12 Dec 22:55 finding measured on `300_prescription_rx`.

## The arm, and why it cannot reach this document

The row's own guidance says the next arm is not to rewrite the page but to correct **the height the
page is judged against**. That was tried, built and measured this run:

```
in flowFromBox's afterTablePt branch, after `beforeTw = edgeGap`:
    if (!ctx.inColumn && ctx.cellGrowTw > 0 && ctx.budgetTw > 0) {
        long googleBottomTw = (long) ctx.flowTw + ctx.cellGrowTw;
        long roomTw = (long) ctx.budgetTw - googleBottomTw - Math.round(linePt * TWIPS_PER_PT);
        if (roomTw < beforeTw) beforeTw = (int) Math.max(0L, roomTw);
    }
```

It builds. It does not fire. On `390_wide_data_appendix` the emitted gap is **still `w:before="5153"`**
after the change - byte for byte the same as HEAD - because `ctx.cellGrowTw` is **zero at that
paragraph**: this page is already an auto page, and the rewrite resets `cellGrowTw` to 0
(`DocxWriter.java:2181`) before writing it again. The `cellGrow=2280` in the BUDGET line is the
first, measuring pass; by the time the footnote is placed it has been thrown away.

So the one number that says how much lower Google will lay this table is deliberately not available
on the only pages that need it, and the arm has no way in through that variable.

**Reverted. Not committed.** `git checkout -- app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`,
rebuilt, HEAD is `30b5fab92ee3657c` again.

## What this row now knows that it did not

1. The surplus sheet carries **the last two lines of the page**, not the footer, not an empty
   paragraph, not a trailing break. The pixel measurement cannot see this because a refused document
   is never compared line by line.
2. Page 1 is **60 percent full**. This is not a page that overflows by a hair; it is a page whose
   table is laid 73 pt lower by Google and whose 257.65 pt positioning gap was computed against the
   model's table bottom. **Cutting the gap is the only lever** - there is no content to remove and
   nothing to squeeze.
3. `cellGrowTw` is unusable as the correction on an auto page, because the rewrite zeroes it. Any
   arm of the "correct the height the page is judged against" family must carry that height across
   the rewrite (a field that is not reset at `:2181`), or read it from the table's own
   `w:trHeight`/cell-box arithmetic at placement time.

## The arm this leaves, stated so the next run does not have to find it

Preserve the Google cell excess across the page rewrite - a separate field, never reset by
`pageBody`'s second pass - and then apply the clamp above. On this document the clamp would spend
`11904 - (5740 + 2280) - 14 = 3870` twips instead of 5153, landing the first footnote line at
480.5 pt in the model and at **~553 pt in Google** - inside the sheet. Whether that trade is worth
the LibreOffice pixel move it costs (the same two lines move ~65 pt up on a page that scores nothing
today) is the full-corpus `regress.py --check` question, and it was not measured this run.

## One defect in this run's own tooling, recorded rather than fixed

`round.py --claim-fixer` was killed at 240 s by the sandbox mid-`git pull --rebase` and left
`.git/index.lock` behind. Every later `git add` then failed silently and the claim reported
"LOCAL ONLY (origin says no claim)" twice before the stale lock was found and removed by hand. A
claim that leaves a lock on a kill is a claim that costs the next run its slot.
