# Where `flowTw` / `budgetTw` live, where the row-pitch correction writes `w:trHeight`, and whether a magnitude gate can be evaluated there

Engine file throughout: `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`
Tree measured: commit `d5112c2` (shallow clone of `github.com/kavopdf/app`). Line numbers are HEAD
(uncorrected) unless marked **post-patch**, which means the file after
`tools/p2w-bench/PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch` is applied. The patch applies clean to HEAD
(`git apply --check` passes) and shifts every line at/after old 6598 by +29.

---

## 1. `ctx.flowTw` and `ctx.budgetTw`: declarations, computation, updates

### Declarations — `Ctx`, lines 826–829

```java
826    /** Flow height already spent on this page, in twips. */
827    int flowTw;
828    /** The page's own height in twips - the budget the flow must not exceed. */
829    int budgetTw;
```

Both are `int` twips. `TWIPS_PER_PT = 20.0` (line 52). Related constants: `PAGE_ROUNDING_TW = 2` (line 383),
`ROW_RUNG_UNDER_TW = 10` (line 54), `FOOT_ROOM_MIN_TW = 100` (line 56), `TABLE_SLACK_PT = 12f` (line 7435).

### `budgetTw` — one real assignment per page, two inside the squeeze attempts

```java
1177            ctx.flowTw = 0;
1178            ctx.budgetTw = (int) Math.max(1L, Math.round(ph * TWIPS_PER_PT) - PAGE_ROUNDING_TW);
```

Set once per page, at the top of the page loop, **before** `pageBody` is called for any pass. It is the paper's
height, not a remaining-space figure. Then:

```java
1233            int pageBudgetTw = ctx.budgetTw;
...
1295                    ctx.budgetTw = Math.max(1, pageBudgetTw - overheadTw);
...
1317                ctx.budgetTw = pageBudgetTw;
```

`1295` is per squeeze attempt (budget reduced by the page's uncharged overhead, `overheadTw`, computed at 1249);
`1317` restores it after the attempt loop. There is no `ctx.budgetTw +=` anywhere — it is a page constant.

Reads of `budgetTw`: `646`, `651`, `655`, `662`, `670` (all in `fitPage`), `6158` (the spacer guard's slack),
and the debug line `1353–1354`.

### `flowTw` — zeroed per page and per attempt, then accumulated

Resets:

```java
702        ctx.flowTw = 0;          // breakPage()
1177       ctx.flowTw = 0;          // top of the page loop
1283                    ctx.flowTw = 0;   // each squeeze attempt
```

Accumulations, all in `fitPage` (610–681) and the two block emitters:

```java
639            if ("1".equals(System.getProperty("p2w.colcharge"))) ctx.flowTw += b2 + l2;
646            int roomM = ctx.budgetTw - ctx.flowTw;          // measuring pass
648            ctx.flowTw += gapM + lineTw;
651        if (ctx.budgetTw <= 0) {
652            ctx.flowTw += beforeTw + lineTw;
655        int room = ctx.budgetTw - ctx.flowTw;
657            ctx.flowTw += beforeTw + lineTw;
662        room = ctx.budgetTw - ctx.flowTw - gap;
664            ctx.flowTw += gap + lineTw;
670            ctx.flowTw = ctx.budgetTw;                       // clamped to the paper
679        ctx.flowTw += lineTw;
2333        ctx.flowTw = Math.max(ctx.flowTw, (int) Math.round(rowEndPt * TWIPS_PER_PT));  // column-band page
6202        ctx.flowTw += spacerTw;                              // table spacer
7206        ctx.flowTw += (writtenRowsTw > 0
7207                ? twScale(writtenRowsTw, ctx.squeeze)
7208                : twScale((int) Math.round(Math.max(0f, extentPt) * TWIPS_PER_PT), ctx.squeeze))
7209                + (carrier ? carrierTw : 0);
```

`7206` is the only charge a table makes to the flow, and it is emitted **after** the row loop has closed.

### The page-level number the hypothesis actually needs

```java
1241            ctx.measuring = true;
1242            pageBody(pg, page, ctx, pw, ph, secGap);
1243            ctx.measuring = false;
1244            int needTw = ctx.flowTw;
1245            int writtenTw = spacingTw(pg);
...
1249            int overheadTw = Math.max(0, writtenTw - ctx.flowTw);
...
1252            if (writtenTw > pageBudgetTw) {
```

`writtenTw` — the height the page really occupies once written — exists only here, **after** a complete pass over
the page. That is the page's used vertical space; `pageBudgetTw - writtenTw` is its remaining vertical space.

---

## 2. The site the patch touches

The patch replaces one line at HEAD **6601**, inside the row loop of `table()` (loop opens at 6454,
`int keepRows = t.rows.size();` at 6372):

```java
6570            boolean pitchBinds = rowLineTw <= rowTwHere;
6571            int rowHeightTw = Math.max(rowTwHere, rowLineTw);
6572            if (ctx.squeeze != 1f) {
6573                rowHeightTw = Math.max(typeFloorTw, twScale(rowHeightTw, ctx.squeeze));
6574                rowLineTw = Math.max(typeFloorTw, twScale(rowLineTw, ctx.squeeze));
6575            }
...
6583            boolean footRoom = true;
...
6596                    footRoom = (lowest - topPtHere)
6597                            <= rowHeightTw / (float) TWIPS_PER_PT
6598                               - FOOT_ROOM_MIN_TW / (float) TWIPS_PER_PT;
6601            if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;
```

Post-patch that single line becomes the block at **6627–6682**, whose operative lines are:

```java
6651 (post)            int borderPairTw = (int) Math.round((szAbove + szBelow) * TWIPS_PER_PT / 8.0);
6652 (post)            boolean pairCorrected = false;
...
6665 (post)            if (pitchBinds && !ctx.tableFollows && borderPairTw > 0 && borderPairTw <= 15
6666 (post)                    && rowHeightTw > borderPairTw) {
6667 (post)                int declTw = Math.max(15, 15 * Math.round((rowHeightTw - borderPairTw) / 15f));
6668 (post)                // Never declare the row shorter than the type it holds...
6670 (post)                if (declTw - borderPairTw >= Math.max(1, typeOnlyTw)) {
6671 (post)                    rowHeightTw = declTw;
6672 (post)                    contentTwHere = Math.max(1, declTw - borderPairTw);
6673 (post)                    rowLineTw = Math.max(Math.max(1, typeOnlyTw), Math.min(rowLineTw, contentTwHere));
6674 (post)                    pairCorrected = true;
6675 (post)                }
6676 (post)            }
6677 (post)            if (!pairCorrected && pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) {
6678 (post)                rowHeightTw -= ROW_RUNG_UNDER_TW;
6679 (post)            }
```

The value is written to `w:trHeight` a few lines later, at HEAD **6687–6688** (post-patch **6765–6766**):

```java
6686            if (rowTwHere > 0) {
6687                inner.append("<w:trPr><w:trHeight w:val=\"").append(rowHeightTw)
6688                     .append("\" w:hRule=\"atLeast\"/><w:cantSplit/></w:trPr>");
6689            }
```

**What `rowsCorrected` is called there: nothing.** The identifier `rowsCorrected` exists only in prose — the
predecessor finding (`FINDINGS/ROW-PITCH-NARROWED-GUARD-BLAST-RADIUS-30NOV-relay.md:71`) and
`tools/p2w-bench/LAST-MESSAGE.md:67`. It is not a variable in the engine and not introduced by the patch. The
per-row state at the site is:

| name | line (HEAD) | meaning |
|:--|:--|:--|
| `pitchBinds` | 6570 | the row's content is not taller than its pitch, so the declaration binds |
| `footRoom` | 6583 | the row's lowest baseline leaves `FOOT_ROOM_MIN_TW` under it |
| `pairCorrected` | 6652 / 6674 (post) | this row took the border-pair correction instead of the 10-twip rung |
| `writtenRowsTw` | 6443, charged at 6606 | the table's height **as charged to the flow** |

**Units.** Everything at the site is integer twips (20 per point). The reduction is a whole **rung of 15 twips
(0.75 pt)**, produced by `declTw = max(15, 15 * round((rowHeightTw - borderPairTw)/15f))`, i.e. the row's
declaration is snapped to Google's 15-twip ladder after the pair is removed. `borderPairTw` is
`(szAbove + szBelow) * 20 / 8` twips, where `szAbove`/`szBelow` are `w:sz` values in eighths of a point. The
line the patch *displaces* (`ROW_RUNG_UNDER_TW`, line 54) is **10 twips (0.5 pt)** — a different constant from
the 15 the predecessor's arithmetic uses.

So `rowsCorrected × 15 twips` is an accurate shorthand for the patch's typical per-row delta, but it is a
prose construct: no counter exists, and the actual per-row reduction is
`rowHeightTw − 15·round((rowHeightTw − borderPairTw)/15)`, which is **15 or 0**, not always 15.

---

## 3. Is `budgetTw` available and meaningful at that site?

**Available: yes. Meaningful for the hypothesis: no.**

* `budgetTw` is non-zero and set at the site — line 1178 runs before any `pageBody` call. Inside a squeeze
  attempt it is `pageBudgetTw − overheadTw` (1295). So the variable is readable at 6601/6665.
* But `budgetTw` is the **paper's height**, not remaining space, and at the site `flowTw` is only the flow
  **spent above the table's top edge**. The table has not been charged yet — its charge is line 7206, after the
  row loop closes — and nothing below the table exists yet. So `budgetTw − flowTw` at 6601 is "room above this
  table", not "room left at the foot of the page".
* The number the hypothesis needs — whether the page can absorb a shortening — is `pageBudgetTw − writtenTw`
  (or `− needTw`), and both are computed at **1244–1245**, after the measuring pass at 1242 has already run the
  row loop. At the row site it does not exist yet, in any pass.

Two further structural facts make the site impossible:

1. **The delta is not known at the first corrected row.** The correction fires per row inside the loop; the
   table's total change is only known when the loop closes. `keepRows` is known (6372), but how many of those
   rows satisfy `pitchBinds && footRoom && 0 < borderPairTw <= 15 && declTw - borderPairTw >= typeOnlyTw` is
   not, until the loop has walked them.
2. **The flow ledger cannot see the correction at all.** The table's charge is

```java
6606            writtenRowsTw += Math.max(0, Math.max(pitchTwHere,
6607                    Math.max(rowTwHere, rowLineTw) + ruleTwHere));
```

   `rowHeightTw` — the only thing the correction writes — never enters it. `pitchTwHere`/`rowTwHere` are the
   page's own measured pitch, and `pitchBinds` guarantees `rowLineTw <= rowTwHere`, so the `max` is
   `rowTwHere` either way. Therefore `ctx.flowTw` is **identical** before and after the correction; a gate
   written as `ctx.flowTw + deltaTw <= ctx.budgetTw` is evaluating a sum the engine's ledger never moved.

The correction's only trace in the flow model is the *last* row, through the anchor:

```java
7174            if (r == keepRows - 1) {
7175                lastRowHeightTw = rowHeightTw;
...
7246        if (!Float.isNaN(lastRowTopPagePt) && lastRowHeightTw > 0) {
7247            rowBottomPt = lastRowTopPagePt + lastRowHeightTw / (float) TWIPS_PER_PT;
...
7252        ctx.lastBaseline = rowBottomPt;
```

That moves `ctx.flowY`/`ctx.lastBaseline` (where the next paragraph is placed), not `ctx.flowTw`.

### Where the gate could be implemented instead

**(a) Deferred second pass in the page loop — the only place a page-level number exists.** The page is already
written up to four times (measuring pass 1241–1242, then three attempts 1271–1310), and every side effect is
already rolled back between passes (1272–1280). A gate fits that machinery exactly:

* pass 1 (`ctx.measuring = true`, 1241) runs with a new `ctx.pairCorrection = false` and, in the same walk,
  accumulates a candidate count (every row that would qualify — the test needs no correction applied);
* after 1245 the page's slack is known: `pageBudgetTw − writtenTw`;
* the flag is set from that slack and the candidate count, then the page is written again (the attempt loop at
  1271, or one extra pass) with the correction live.

**(b) The engine's existing static proxy, available at the row site today.** The spacer guard already gates a
flow-moving decision on a magnitude computed from the *source* page, not the ledger:

```java
1401        ctx.pageInkBottomPt = pageInkBottom(page);
...
6157            int rowExcessTw = 15 * Math.max(0, ctx.pageRuledRowCount);
6158            int slackTw = ctx.budgetTw - Math.round(ctx.pageInkBottomPt * (float) TWIPS_PER_PT);
...
6161            int roomTw = Math.max(0, slackTw - ctx.spacerSplitTw - rowExcessTw);
```

`ctx.pageInkBottomPt` (declared 836, set at 1401 before any pass) and `ctx.pageRuledRowCount` (860, set 1403)
are both in scope at 6601/6665 and both are already computed from the page's own ink and rules. This is the
cheapest gate that can be written at the site, and it is the engine's own precedent for one.

**(c) A pre-pass inside `table()`.** `pitchBinds`, `footRoom`, `borderPairTw` and `typeOnlyTw` are all
computable before any XML is appended, so a counting loop before 6454 could produce the table's total delta and
gate on the table's own arithmetic. That still does not know the page's remaining space — it can only express
"the table is changing by no more than X", which is not the hypothesis.

---

## 4. The condition, in the engine's own names

**As the hypothesis literally states it, at the row site (6601 HEAD / 6665 post-patch)** — for a single row,
where `declTw` is the value about to be written:

```java
ctx.flowTw + (declTw - rowHeightTw) <= ctx.budgetTw
```

and at page granularity, after the measuring pass (i.e. after 1245), where `deltaTw` is the page's total
correction (`15 * correctedRows`, or measured by differencing two passes):

```java
writtenTw - deltaTw <= pageBudgetTw
```

**The well-posed version of the same idea** — "fire only where the page's remaining vertical space can absorb
the shortening" — needs the slack at the foot of the page and the renderer's reserve:

```java
// page loop, after line 1245 (needs the uncorrected writtenTw from pass 1)
int deltaTw = 15 * correctedRows;                       // twips, positive = shortening
boolean pairGate = (pageBudgetTw - writtenTw) >= deltaTw;   // slack at the foot of the page
// or, with the reserve the renderer is measured to need (line 1335, default 96):
boolean pairGate = (pageBudgetTw - fitReserveTw - writtenTw) >= deltaTw;
```

and the flag it sets is read at the site as a fourth conjunct:

```java
if (pitchBinds && footRoom && ctx.pairGate && rowHeightTw > ROW_RUNG_UNDER_TW) ...
```

**Site:** the flag must be *decided* in the page loop between line 1245 and the attempt loop at 1271 (or as an
extra pass modelled on 1271–1310), and only *read* at 6601 / 6665. It cannot be decided at 6601.

---

## 5. Reasons the gate would be wrong

1. **The literal inequality is a tautology for a shortening.** The correction makes the flow *smaller*
   (`deltaTw < 0`). `writtenTw - deltaTw <= pageBudgetTw` is therefore implied by the page fitting at all, and
   is still true for a page that overflows by less than `deltaTw`. As stated it fires on essentially every
   ruled table in the corpus — i.e. it is not a guard, it is the wide patch again. The five page-count
   regressions are on pages that *fit*; a "still fits" test cannot exclude them.
2. **`budgetTw` is the paper, not remaining space.** `budgetTw = round(ph·20) − 2` (1178). Any condition
   written against `budgetTw` alone is missing `− ctx.flowTw`, and inside a squeeze attempt `budgetTw` has
   already been silently reduced by `overheadTw` (1295) and restored at 1317 — so the same condition means a
   different thing depending on which pass is running, and the row site is reached in all four.
3. **`ctx.flowTw` cannot see the table or anything after it.** The table charges at 7206, after the loop; the
   paragraph below the table has not been written. `budgetTw − flowTw` at 6601 is "room above the table's top".
   A gate on it passes on nearly every page for the same reason the guard it replaces was too wide.
4. **`ctx.flowTw` does not move when the correction fires.** `writtenRowsTw` (6606) charges `pitchTwHere` /
   `rowTwHere + ruleTwHere`, never `rowHeightTw`. The ledger is blind to the change it is being asked to
   budget, so any arithmetic on `flowTw` is measuring a quantity that is invariant under the patch.
5. **The reserve is missing.** "Fits" for the renderer is `writtenTw <= pageBudgetTw − fitReserveTw`
   (default 96 twips, 1335; the comment at 1329–1334 measures 300 twips as the first value that stops
   LibreOffice breaking the page). A gate at `pageBudgetTw` is 96–300 twips too generous, and it is exactly
   the marginal pages the five regressions live on.
6. **Units.** The predecessor's "15 twips" is the border-pair / ladder rung. The line the patch displaces is
   `ROW_RUNG_UNDER_TW = 10` twips (line 54). `borderPairTw` is `(szAbove+szBelow)·20/8`; `ruleTwHere` (6476)
   uses `/16.0` — half the pair, the average rule. Mixing the 10-twip rung, the 15-twip rung and the
   half-pair `ruleTwHere` in one condition is easy and silently off by 33–50 %.
7. **`rowsCorrected` overcounts.** `pairCorrected` is set even when the snap does not move the declaration:
   `rowHeightTw = 300, borderPairTw = 5` → `declTw = 300`, reduction 0, `pairCorrected = true`. A counter built
   from `pairCorrected` inflates `deltaTw` on thin-rule tables.
8. **The correction runs before the squeeze is finished, and can undo it.** The scale is applied at 6573 and the
   correction overwrites `rowHeightTw` at 6671 with a value snapped *up* to a 15-multiple. On a page that
   fails to fit — the only pages the gate can refuse — a squeezed row can be declared **taller** than the
   squeezed height it had (`296 → 300`). Gating on magnitude does not fix that; it makes the gate's own
   arithmetic wrong for exactly the pages it acts on.
9. **The mechanism the gate addresses is not the mechanism the patch is measured on.** The patch is proven on
   `303` and `342` and refused for `01_page_count` and `55_orientation_mix` (five documents each, per the
   predecessor's §2). Page count is a boundary effect, which a slack test could in principle reach; the
   patch's *target* class, `18_displacement`, is text-vs-page-anchored-shape, and a slack test says nothing
   about it — a block moves relative to a page-anchored rule whether or not the page has slack. A magnitude
   gate can therefore pass the check it is validated on and leave the mechanism it was built for untouched.
10. **`pageFits` is not the budget guard.** The predecessor cites "`ctx.flowTw` against `ctx.budgetTw`
    (`pageFits`, the budget guard)". `pageFits` (3909–3997) reads neither: it is a static pre-test over
    `page.blocks` returning `required <= ph + 0.5f - TABLE_SLACK_PT`, and it feeds `ctx.spendGaps` (1186).
    The flowTw/budgetTw comparison is the squeeze machinery at 1233–1318. The two are different measurements
    and the hypothesis conflates them.
11. **Per-page, per-table, per-pass.** Any flag set per page is set from the *measuring* pass's `writtenTw`,
    but each attempt writes to `pageBudgetTw − overheadTw` with a different `ctx.squeeze`, so a page that fits
    in one attempt and not another gets one gate decision for both. The attempt loop keeps the *shortest*
    candidate (1298–1302), not the first that passes.
