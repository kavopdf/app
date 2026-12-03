# 18_displacement — A-findings: the row-height pixel grid, a proven root cause and a refused fix

**Date:** 3 Dec 2026 · **Engine:** `e2e92d44fae74de4` (HEAD of `kavopdf/app`) · **Renderer:** Google Docs
(Drive convert → PDF export), scored with `tools/p2w-bench/verify_google.py` (42/47 checks, live).

## Verdict up front

- **Root cause proved** for the dominant shape of this class: Google Docs lays a table row out at
  `max(cell content height, 15 * round(w:trHeight / 15))` — the declared height is snapped to a
  **0.75 pt device-pixel grid**, and only the content is continuous. Word and LibreOffice honour the
  declaration to the twip. On an evenly pitched table whose pitch is not a multiple of 15 twips the
  snapped error has the **same sign on every row**, so it accumulates down the page. Measured exactly:
  bus-timetable's 16.40 pt rows are laid 16.50 pt apart, 39 rows, 3.9 pt of drift, 155 of 177 runs out
  of tolerance.
- **A fix was written, built and measured on Google. It is REFUSED.** It removes the ramp on two
  documents (bus-timetable 155 → 33 runs out; price-list 218 → 174) and damages four
  (table-with-no-header-row 28 → 132, marksheet 16 → 159, gst-invoice loses `46_text_crossing_rule`).
  **No document lands.** Even where it works, a second, independent defect remains: the table sits a
  constant 2.5–2.7 pt low on the page, so the page still fails.
- The measurement above is not a LibreOffice proxy. Every number in this report is a Google export.

## 1. How the fault was measured

The Google loop was rebuilt inside this run (the platform `upload` tool is not available here, so the
documented route was replaced by one that works):

1. `.docx` from the engine → a throwaway public branch of the repo → `raw.githubusercontent.com` URL.
2. `GOOGLEDRIVE_UPLOAD_FROM_URL(..., mime_type="application/vnd.google-apps.document")` — Drive converts
   it to a Google Doc on arrival.
3. `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(mimeType="application/pdf")` — Google's own render.
4. `python3 verify_google.py <src.pdf> <google.pdf> --docx <engine.docx> --json out.json`.

Control: mobile-bill re-rendered this way scores **47/47**, matching its stored verdict, so the loop
reproduces the record. The 14 reachable solo-18 documents were re-rendered and all 14 reproduced
`failed: ["18_displacement"]` on this engine.

Baseline detail (`n_out` / per-page budget / worst run):

| document | med_dy | worst_dy | n_out / budget |
|---|---|---|---|
| bus-timetable-station-left-times-right | +4.2 | 5.9 | 155 / 9 |
| price-list-2col-dense-right-aligned | +5.8 | 8.8 | 218 / 13 |
| table-with-no-header-row | +0.7 | 4.0 | 28 / 11 |
| marksheet-university-consolidated | −0.6 | 2.6 | 16 / 9 |
| gst-invoice-3line-items | −1.9 | 2.9 | 53 / 6 |
| 72_bank_statement_no_rules_right_amounts | −1.0 | 3.5 | 7 / 4 |
| two-tables-stacked-with-no-gap | −1.2 | 2.9 | 5 / 4 |
| 74_balance_sheet_indented_subitems | +1.5 | 4.6 | 15 / 3 |

## 2. The root cause, proved

### 2.1 The law

A probe document (one table, negligible cell content, `hRule="atLeast"`, 19 declarations, exported
through Drive) gives the laid height of every declared `w:trHeight`:

| declared (tw) | 300 | 310 | 315 | 318 | 320 | 322 | 325 | 328 | 330 | 335 | 340 | 345 | 350 | 360 | 375 | 400 | 600 | 700 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| laid (tw) | 300 | **315** | 315 | **315** | **315** | **315** | **330** | **330** | 330 | **330** | **345** | 345 | **345** | 360 | 375 | **405** | 600 | **705** |

Every entry is `15 * round(v / 15)` — the declaration is snapped to Google's 0.75 pt pixel grid, round
to nearest, and the row is laid at `max(content, snapped)`:

- content-driven rows are **continuous** (a second probe with `trHeight=1` lays 16.436 pt, not a pixel
  multiple), so the content can express any height exactly;
- the snapped declaration can therefore only ever *add* height when it rounds up, and only when the
  content does not already exceed it.

### 2.2 Why it accumulates, measured on a real document

bus-timetable's rows are 16.40 pt on the page (328 tw). The engine declares `w:trHeight="328"` with the
cell's content at 328 tw, so the row is the content. Google snaps 328 → 330 tw = 16.50 pt. Every row
pays the same +2 tw, so the table drifts:

```
source  times column: 109.2174 125.7174 142.2174 ...   pitch 16.400  (39 rows)
google  times column: 109.2174 125.7174 142.2174 ...   pitch 16.500
```

dy on that page rises +0.1 pt per row from the top of the table to the bottom: the measured ramp is
0.20, 2.60, 2.70, 2.80 … 5.80 pt, i.e. 3.9 pt of accumulated drift, which is the 155/177 out-of-tolerance
runs the check reports.

This also explains why the lever recorded in ATTEMPTS ("declare each pitch-bound row 2 tw short") cannot
work by itself: 328 − 2 = 326 tw snaps to **330** as well, so Google's row does not move at all. Only a
change that crosses a grid boundary (≤ 322 tw, or a change to the content) can move that row.

### 2.3 The second, independent defect (not fixed here)

With the ramp removed (see §3), bus-timetable's dy becomes **flat at +2.7 pt**: `med_dy 2.7`,
`worst_dy 2.73`, and the heading above the table is still at +0.2. The whole table sits 2.5–2.7 pt below
where the page draws it — the flow→table gap, not the row pitch. 18 charges it because 2.7 pt exceeds
`clamp(0.35 × size, 1.5, 4.5)` = 2.59 pt for the 7.4 pt runs on that page (33 runs out against a budget
of 9). **Any fix that only removes the ramp cannot land this document.**

## 3. The fix that was built and measured (REFUSED)

### 3.1 The change

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, in the table row loop, at the point the row
is emitted (`inner.append("<w:tr>")`, line 6716 on HEAD; the patch is
`18disp-A-fix-REFUTED.patch`, and the full diff is in §6):

```java
// THE DECLARED HEIGHT, WHICH IS NOT THE ROW'S HEIGHT.  (comment abridged here; full text in the patch)
int declaredHeightTw = rowHeightTw;
if (rowHeightTw <= rowLineTw) {
    declaredHeightTw = 15 * (rowHeightTw / 15);   // one pixel rung under the content
}
inner.append("<w:tr>");
if (rowTwHere > 0) {
    inner.append("<w:trPr><w:trHeight w:val=\"").append(declaredHeightTw)
         .append("\" w:hRule=\"atLeast\"/><w:cantSplit/></w:trPr>");
}
```

Rationale: `trHeight` is a **floor**. Declaring it at or below the content leaves
`max(declared, content) = content` in Word and LibreOffice — the layout is unchanged there — while on
Google the snapped declaration now sits at or below the content, so the continuous content wins on both
sides. Only the `w:trHeight` attribute changes: verified by diffing the two `document.xml` files, nothing
else in any of the eight documents differs.

### 3.2 What it did on Google (8 documents, before → after, all re-rendered)

| document | before | after | med_dy | worst_dy | n_out |
|---|---|---|---|---|---|
| bus-timetable-station-left-times-right | 41/42 | 41/42 | +4.2 → +2.7 | 5.9 → 2.7 | 155 → **33** |
| price-list-2col-dense-right-aligned | 41/42 | 41/42 | +5.8 → +5.2 | 8.8 → 6.2 | 218 → **174** |
| table-with-no-header-row | 46/47 | 46/47 | +0.7 → −3.1 | 4.0 → 4.3 | 28 → **132** |
| marksheet-university-consolidated | 46/47 | 46/47 | −0.6 → −3.6 | 2.6 → 4.6 | 16 → **159** |
| gst-invoice-3line-items | 46/47 | **45/47** | −1.9 → −3.2 | 2.9 → 3.7 | 53 → 74 |
| 74_balance_sheet_indented_subitems | 41/42 | 41/42 | +1.5 → +0.9 | 4.6 → 3.6 | 15 → 15 |
| 72_bank_statement_no_rules_right_amounts | 41/42 | 41/42 | −1.0 → −1.0 | 3.5 → 3.5 | 7 → 7 |
| two-tables-stacked-with-no-gap | 46/47 | 46/47 | −1.2 → −1.2 | 2.9 → 2.9 | 5 → 5 |

**Documents cleaned: 0. Documents made worse: 4.** `regress.py --check` would refuse it, correctly.

### 3.3 Why it fails — the two regimes

The discriminator is whether the **content** or the **declaration** holds the row up, and my condition
(`rowHeightTw <= rowLineTw`) is true for almost every row because `rowLineTw` is the model's own content
figure, not Google's.

- **Content-bound rows** (bus-timetable: cell `before` 317 tw, so content ≈ 328.7 tw ≥ the 328 declared).
  The declaration is a floor that never binds. Lowering it is inert in Word/LO — **verified**: LibreOffice
  renders the patched bus-timetable to identical baselines, all 40 lines byte-equal in position — and on
  Google it lets the continuous content (328.7 tw) decide instead of the snapped 330. That is the gain.
- **Declaration-bound rows** (marksheet: cell `before` 194–210 tw against a 350/370 tw row, so the text
  sits at the top and the declaration is the row's height). Lowering the declaration shortens the row in
  **every** reader. LibreOffice, measured: the patched marksheet's rows move up by 0.3–0.5 pt
  (base pitch 18.3/21.6/16.9 → 18.0/21.4/16.9). On Google those rows go 18.90 → 18.15 pt, i.e. from
  +0.40 to −0.35 of a 18.5 pt pitch — a *worse* error, on every such row, with the same sign. That is the
  damage, and it is why four documents regress.

So the change is not a trade that can be tuned: it is right in one regime and wrong in the other, and my
guard does not separate them. The correct guard would be "the cell's own content height reaches the
declaration", i.e. `cellBeforeTw + 0.069 * sz * 20 >= rowHeightTw` per cell — that would keep the
bus-timetable gain and avoid the marksheet/table-with-no-header damage. It is not worth building on this
evidence, because:

## 4. Why even a correctly scoped version of this fix lands nothing

The two documents it helps go 155 → 33 and 218 → 174 out-of-tolerance runs. Neither passes, and both fail
for the reason in §2.3: the table sits a constant 2.5–2.7 pt low on the page. Removing a ramp is not the
same as placing the table. Any attempt at this class that does not also fix the flow→table gap will spend
a Google round trip per document and land zero, which is the history this class already has.

## 5. What is ruled out / established for the next attempt

- **Established, reusable:** Google's row-height law (`max(content, 15*round(trHeight/15))`), measured on
  19 declarations and confirmed against four independent probes (content-driven rows at 16.436 pt, a
  pinned 50 pt row laid at 50.25 pt, a 0.75 pt step across 18.90/18.15, and bus-timetable's 16.50).
  This is the missing instrument: the repo's note on `mobile-bill` ("Google lays a declared trHeight
  about 1.5x the declaration's own change") is the *declaration-bound* regime seen through a few points;
  the pixel grid is what produces it.
- **Ruled out by construction:** "declare the row 2 tw short". 326 tw and 328 tw both snap to 330, so the
  Google row cannot move. Any future lever must cross a 15-twip boundary, or move the content.
- **Ruled out by measurement:** the paragraph-mark size. The repo's `TableText` style sets `sz=20` on the
  paragraph mark of every cell paragraph, which looked like a 10 pt line box on 8.5 pt rows. Three variants
  of bus-timetable with the style at 20 / 17 / 14 half-points exported **byte-identical geometry**
  (row pitch 16.50 in all three, first baseline 109.2174 in all three). Google does not charge the mark.
- **Not the cause here:** the in-row baseline placement. With the declaration lowered, bus-timetable's rows
  lay at 16.402 pt and the drift disappears entirely, i.e. the cell box (`before + 0.8 * line`) is right;
  what is left is the table's own top edge.
- **The 7 DejaVu documents were not touched**, per the brief.

## 6. The exact code change (kept as a patch, not committed)

`18disp-A-fix-REFUTED.patch` in this output folder is the complete diff against HEAD. The added block is:

```java
            // THE DECLARED HEIGHT, WHICH IS NOT THE ROW'S HEIGHT.
            //
            // Google Docs lays a table row out at
            //     max(cell content height, 15 * round(w:trHeight / 15))
            // - the declared height is snapped to ITS OWN DEVICE PIXEL GRID (0.75 pt = 15
            // twips, round to nearest) and only the content is continuous. Word and
            // LibreOffice honour the declaration to the twip. Measured on 19 declarations in
            // one document exported through Drive (probe: trHeight sweep, 3 Dec): 300 -> 300,
            // 310 -> 315, 318 -> 315, 320 -> 315, 325 -> 330, 328 -> 330, 330 -> 330,
            // 335 -> 330, 340 -> 345, 400 -> 405, 700 -> 705. Every one is 15*round(v/15).
            //
            // So a row declared AT its own content - which is what this loop writes for a
            // pitch-bound row (rowHeightTw == rowLineTw) - is laid out one pixel rung too tall
            // whenever the pitch is not a multiple of 15 twips, and the error has the SAME
            // SIGN on every row of an evenly-pitched table, so it accumulates down the page:
            // bus-timetable-station-left-times-right's 16.40 pt rows were laid 16.50 pt apart,
            // 39 rows, 3.9 pt of drift, 155 of 177 runs out of tolerance.
            //
            // Declaring the height one rung BELOW the content removes it and changes nothing
            // in Word: trHeight is a FLOOR, so a declaration under the content is inert there
            // (row = max(declared, content) = content, byte-identical layout), while Google's
            // snapped declaration now sits at or under the content and the continuous content
            // wins on both sides. Measured on that document: declared 328 -> laid 16.50 pt per
            // row; declared 315 -> laid 16.40 pt, the page's own pitch, drift 0.
            //
            // ONLY where the content is what holds the row up. Where the pitch floor binds
            // (rowHeightTw > rowLineTw) the declaration IS the row's height in every reader,
            // and shortening it would move the row - that case is left exactly as it was.
            int declaredHeightTw = rowHeightTw;
            if (rowHeightTw <= rowLineTw) {
                declaredHeightTw = 15 * (rowHeightTw / 15);
            }
            inner.append("<w:tr>");
            if (rowTwHere > 0) {
                inner.append("<w:trPr><w:trHeight w:val=\"").append(declaredHeightTw)
                     .append("\" w:hRule=\"atLeast\"/><w:cantSplit/></w:trPr>");
            }
```

and the only other change is the one line it replaces (`rowHeightTw` → `declaredHeightTw`).

## 7. Risk / housekeeping

- The patch is **not committed**. The working tree carries it; `regress.py --check` would refuse it on
  the four regressions in §3.2 and should.
- No engine behaviour outside tables changes: the only attribute touched is `w:trHeight`, and only where
  the declaration is already at or below the content.
- Probe artefacts: the Google Docs created for the probes were **trashed** (47 files, names `p-*`, `b1-*`)
  and the temporary GitHub branch used to get `.docx` to Drive was **deleted**. Nothing was left in the
  corpus folder, and no file in the repo was deleted or committed.

## 8. One-line summary for the class ledger

`18_displacement`: the largest sub-shape in this class is a **Google pixel-grid snap of `w:trHeight`**
(`max(content, 15*round(trHeight/15))`) that accumulates on evenly pitched tables; it is proved and it is
removable, but removing it alone lands **0** documents because the table also sits a constant 2.5–2.7 pt
low. The naive removal regresses four documents and was refused. Next attempt must pair the row pitch with
the flow→table gap.
