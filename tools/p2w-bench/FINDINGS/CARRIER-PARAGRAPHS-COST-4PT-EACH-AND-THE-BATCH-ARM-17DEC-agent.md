# Carrier-paragraph height in Google Docs — measured from the built .docx bytes

Read-only investigation on `kavopdf/app` @ 446a3b4 (depth-1 clone), engine fingerprint
`cc26032089ec6e51` (`corpus-convert.py:engine_now()`). No file under `app/` or `tools/` was modified.

## 0. Which bytes answer the question

Two different .docx exist for each document, and they are not the same file:

| document | engine output (ConvertOne/ConvertAll, this tree) | `/scratch/work/p2w/out` (corpus-convert) |
|---|---|---|
| Prakashan | sha256(document.xml) `7f601181…`, 1 092 783 B | `7518003d…`, 1 013 295 B |
| 041122 | `15b405aa…`, 4 027 683 B | `eb49bacc…`, 3 989 019 B |

`corpus-convert.py` post-processes every converted .docx with `merge-anchor-carriers.py`
(`_merge_carriers`, `corpus-convert.py:481`, called at `:775`), so `p2w/out` is the FOLDED file.
`eb49bacc` is the hash the repo records as the store's measured `docxml` for 041122
(`FINDINGS/16DEC-THE-CORPUS-IS-NOT-THE-ENGINES-OUTPUT-…-16DEC-relay.md`), i.e. **the Google page counts
on record were taken on the folded file, not on what the app ships.** Builds are deterministic
(two runs, identical hash). All counts below are from the engine output unless marked "folded".

## 1. Carrier paragraphs per sheet, and the height they cost

A carrier paragraph = `<w:p>` whose `pPr` is exactly `SHAPE_PARA_PPR` and whose body is drawing runs
only (no text outside `w:txbxContent`). Sheet = split at `<w:br w:type="page"/>`. Sheet height
`w:pgSz h=16838` tw = 841.9 pt.

Prakashan_Print_Fidelity_Handbook (10 sheets):

| sheet | carriers | drawings in them | @1.18 pt | @4 pt |
|---:|---:|---:|---:|---:|
| 1 | 34 | 34 | 40.12 | 136.0 |
| 2 | 115 | 115 | 135.70 | 460.0 |
| 3 | 79 | 79 | 93.22 | 316.0 |
| 4 | 23 | 23 | 27.14 | 92.0 |
| 5 | 14 | 14 | 16.52 | 56.0 |
| 6 | 67 | 67 | 79.06 | 268.0 |
| 7 | 11 | 11 | 12.98 | 44.0 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 6 | 11 | 7.08 | 24.0 |
| 10 | 34 | 34 | 40.12 | 136.0 |
| **total** | **383** | **388** | **451.94** | **1532.0** |

041122-Account_Opening_Form (9 sheets):

| sheet | carriers | drawings in them | @1.18 pt | @4 pt |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1.18 | 4.0 |
| 2 | 0 | 0 | 0 | 0 |
| 3 | 124 | 124 | 146.32 | 496.0 |
| 4 | 3 | 3 | 3.54 | 12.0 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |
| 7 | 1 | 26 | 1.18 | 4.0 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 62 | 62 | 73.16 | 248.0 |
| **total** | **191** | **216** | **225.38** | **764.0** |

Folded file (`p2w/out`) for comparison — carriers per sheet: Prakashan
`2,2,1,2,2,1,1,0,2,2` = 15 (sheet 10 = 2, holding 34 drawings); 041122 `1,0,2,2,0,0,1,0,6` = 12
(sheet 9 = 6, holding 62 drawings). The drawing counts are unchanged; only the paragraph count falls.

### Which model is the better one — the 4 pt floor

The bytes give the count; the per-paragraph charge is a renderer constant, so it has to be decided
against the writer's own per-sheet headroom (`-Dp2w.debugBudget=1`, budget 16 836 tw) and the two
renders on record (Google: 12 sheets for 10, 12 for 9).

| document | sheets the carriers push over, @1.18 pt | @4 pt | Google renders |
|---|---:|---:|---:|
| Prakashan | 0 → predicts 10 sheets | 3 (s7 +24.0, s9 +4.0, s10 +58.4 pt) → predicts 12–13 | **12** |
| 041122 | 2 (s5, s6 — model already over) → predicts 11 | 3 (s5 +83.5, s6 +70.0, s9 +25.6) → predicts **12** | **12** |

At 1.18 em of a 1 pt mark (1.18 pt) neither document overflows on any sheet, and the model predicts
10 and 11 sheets — it cannot produce either render. At a 4 pt floor both renders fall out exactly
(12 and 12), and 160.0 pt over sheet 10 of Prakashan against 34–36 carriers is 4.4–4.7 pt each, inside
the 4.0–5.5 pt window the repo measured independently (`FINDINGS/FINDING-MULTIPAGE-OVERFLOW-16DEC-agent.md`:
"Only the LibreOffice-equivalent window (4.0–5.5 pt) is measured … near its 4 pt floor").
The 1.18 figure is right about the *basis* (the 1 pt paragraph mark governs — 1.18 em of the 11 pt
`docDefaults` size would be 13.0 pt, which over-predicts by 3×) and wrong about the *floor*.
**Better model: 4 pt floor.** Note the repo's third number, 0.83 pt/carrier, was a residual on
`60_page_border` and does not survive on these two documents.

## 2. Can the carriers be batched without moving a shape? Yes.

Every drawing in both documents is `wp:anchor` with an absolute page offset and `wp:wrapNone`:
`inline=0` of 502 drawings (Prakashan) and 0 of 2 653 (041122); corpus-wide 0 of 14 031 anchors.
Verbatim, 041122 sheet 9 (`docPr id="1973"`):

```
<w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
 w:before="0" w:after="0" w:line="1" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr></w:pPr>
<w:r><w:drawing><wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0"
 relativeHeight="251660213" behindDoc="1" locked="0" layoutInCell="1" allowOverlap="1">
 <wp:simplePos x="0" y="0"/>
 <wp:positionH relativeFrom="page"><wp:posOffset>6522244</wp:posOffset></wp:positionH>
 <wp:positionV relativeFrom="page"><wp:posOffset>430886</wp:posOffset></wp:positionV>
 <wp:extent cx="778469" cy="50800"/><wp:effectExtent l="0" t="0" r="0" b="0"/>
 <wp:wrapNone/><wp:docPr id="1973" name="KavoPDF text 1973"/>
```

`relativeFrom="page"` + `posOffset` + `wrapNone` = the paragraph is not consulted for placement.
Proof by construction: I folded every carrier on every sheet into one (`/scratch/work/merged/`) —
374 folded on Prakashan (383→9), 186 on 041122 (191→5) — and all 502 / 2 653 `posOffset` and
`w:extent` tuples are byte-identical and in the same order; all `docPr` ids unchanged.
LibreOffice render before/after: page count unchanged (10, 9), no text difference, words move
≤0.6 pt (Prakashan) and ≤2.3 pt (041122) because LibreOffice *does* honour `lineRule="exact"` and
each folded paragraph no longer pays its 1 twip; ≤1.5 % of pixels differ (glyph edges). No shape moves.

Precedent in the same bytes: a carrier already holds 26 drawings on 041122 sheet 7 and 6 on
Prakashan sheet 9; corpus-wide the largest batched carrier holds **124** drawings (041122 sheet 3,
which is one of the two files Google already renders), so a batch of that size is already shipped.
Not determined from the bytes: whether Word/Google impose a cap on drawings per paragraph above 124.

## 3. The batch path already exists — `flushShapes` / `SHAPE_PARA_PPR` (DocxWriter.java:5147)

```
5147  private static final String SHAPE_PARA_PPR =
...
5163  private static void shape(StringBuilder sb, Shape s, Ctx ctx) {
5164      shapeRun(ctx.shapeCarrier, s, ctx);          // every body shape goes to the page carrier
5174  private static void flushShapes(StringBuilder sb, Ctx ctx) {
5175      if (ctx.shapeCarrier.length() == 0) return;
5176      sb.append("<w:p><w:pPr>").append(SHAPE_PARA_PPR).append("</w:pPr>")
5177              .append(ctx.shapeCarrier).append("</w:p>");
```

`pageBody` even merges the carrier into a paragraph that already exists, which costs zero line boxes:
`3557 if (shapeInsertPt >= 0) { sb.insert(shapeInsertPt, pendingShapeRuns); … } else { orphanShapeRuns.append(…) }`,
`3583 if (shapeInsertPt >= 0 && ctx.shapeCarrier.length() > 0) { sb.insert(shapeInsertPt, ctx.shapeCarrier); … }`,
`3593 flushShapes(sb, ctx);`.

**What it does not cover** — the two per-shape emitters, which is where all 383/191 carriers come from:

* `anchorShape()` (`8231`/`8246`, body `8318`–`8386`): one `<w:p>` per anchored text box.
* `anchoredPicture()` (`4822`, body `4828`–`4859`): one `<w:p>` per placed image (33 pictures on
  Prakashan, 1 on 041122, all in carriers).

**The condition that chooses batched vs per-shape** (`8318`, and the branch it guards at `8369`):

```
8318  StringBuilder out = ctx.inColumn ? new StringBuilder(4096) : sb;
...
8369  if (out != sb) {
8370      int runAt = out.indexOf("<w:r>");
8372      int pprEnd = out.indexOf("</w:pPr>");
8373      if (runAt >= 0 && runEnd > runAt && pprEnd > 0) {
8381          ctx.shapeCarrier.append(out, runAt, runEnd + 6);
8382          sb.append(out, 0, pprEnd + "</w:pPr>".length()).append("</w:p>");
```

i.e. batched **iff `ctx.inColumn`** (a column-page cell, where the cell keeps an empty one-twip
paragraph for its own measured height); otherwise one paragraph per box. Which documents use it:
corpus census over all 244 converted documents — 78 emit at least one carrier, **57 of them already
have a carrier holding more than one drawing** (the `inColumn`/body path), 21 are pure per-shape;
1 506 carrier paragraphs corpus-wide, 73 of them batched (1 783 drawings).
Top carriers: Prakashan 383, Fillable 194, 041122 191, `05_round_company_seal_curved_text` 63,
`policy-2col-spanning-section-heading` 62.

## 4. The arm

Two edits, both inside the writers that emit their own `<w:p>`; the batching machinery is reused
unchanged.

1. `anchorShape()` `DocxWriter.java:8318` — make the throwaway builder unconditional:
   `StringBuilder out = new StringBuilder(4096);`
   and `8369`–`8382` — always take the run-move branch, keeping the empty paragraph only for a cell:
   ```java
   if (runAt >= 0 && runEnd > runAt && pprEnd > 0) {
       ctx.shapeCarrier.append(out, runAt, runEnd + 6);
       if (ctx.inColumn) sb.append(out, 0, pprEnd + "</w:pPr>".length()).append("</w:p>");
   } else { sb.append(out); }
   ```
2. `anchoredPicture()` `4822`–`4859` — build into a local `StringBuilder`, append the slice
   `runAt … runEnd+6` to `ctx.shapeCarrier`, and write nothing into `sb`
   (call site `4794`; the `wp:inline` branch at `4799` for unplaced pictures is unaffected).

No change is needed in `pageBody`: `3567`–`3593` already inserts the carrier's runs into the page's
first text paragraph (zero line boxes) and falls back to one carrier paragraph per page.

**Expected effect** (4 pt floor; the only model that reproduces the current renders):

| document | carriers now → after | line boxes removed | predicted sheets | Google today |
|---|---|---|---:|---:|
| Prakashan | 383 → 9 (0 if merged into text paragraphs) | 374 | **10** (no sheet over) | 12 |
| 041122 | 191 → 5 | 186 | **11** (sheets 5 and 6 are already over the writer's own budget at 18 510 / 18 240 tw vs 16 841 and are not carrier-driven) | 12 |

**Read this before trusting the page-count claim.** The Google verdicts on record (12 / 12) were
taken on the folded file (`docxml eb49bacc`), which carries only 6 carriers on 041122 sheet 9 and 2 on
Prakashan sheet 10. So the arm's saving is real for the app's output but *cannot* be credited against
the stored verdicts: on the folded bytes the same arm removes at most (6−1) and (2−1) line boxes and
is expected to change no page count — which is what `CARRIER-FOLD-LANDED-SAFE-BUT-PAGE-STILL-BREAKS-08DEC-agent.md`
measured (217 of 219 unchanged). A Drive render of the **engine output** is the only arbiter; I could
not run one here (no Google Drive authorization in this sandbox).

**Is batching safe?** Placement: yes — positions are absolute and byte-identical after folding, and
LibreOffice confirms no shape moves. What it is *not*: (a) it does not preserve paint order across
intervening paragraphs where two `behindDoc` shapes overlap (LibreOffice paints in document order;
differences stayed under 1.5 % of pixels and I did not isolate a moved mark); (b) an in-column box
must keep its cell paragraph, or the row height the writer measured shrinks (comment at `8374`–`8380`,
the `401_trifold_brochure` 0.03 → 0.12 measurement); (c) drawings-per-paragraph above 124 is untested.

## Not determined
* Google's exact per-carrier charge (only bracketed: 4.0–5.5 pt, from 160.0 pt / 34–36 carriers and
  the repo's independent measurement). No Google render was run.
* Why these bytes carry 34 carriers on Prakashan sheet 10 where the 17 Dec report records 36; the
  report's engine (`19282927258e6ed6`) is not this tree's. The document total (383) matches the
  repo's own "Prakashan 383 → 47".
* Whether Word imposes a drawings-per-paragraph limit.
