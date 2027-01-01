# 02 Jan — the page-foot trailing gap on the six solo-18 documents: the engine does not spend it, and restoring it clears none of them in Google

Sub-agent `18_dpage-foot trailing gap-01`, 02 Jan 2027, read-only. It compiled a patched copy of the
engine in `/tmp` (the repo was not touched), rendered with `soffice --headless` and scored with
`verify_google.compare()`.

## The gap, source vs .docx

| document | source gap, last table → trailing baseline | engine **requested** `w:before` | **declared** `w:before` | `w:line` |
|---|---:|---:|---:|---|
| table-with-no-header-row | 225.46 pt | 4500 tw = 225.00 | 98 tw = 4.90 | 240 auto |
| mobile-bill | 220.26 | 4396 tw = 219.80 | 354 tw = 17.70 | 240 auto |
| marksheet-university-consolidated | 109.92 | 2189 tw = 109.45 | **0** | 240 auto |
| eway-bill | 216.66 | 4324 tw = 216.20 | 392 tw = 19.60 | 240 auto |
| 320_balance_sheet_statutory | 354.64 | 7010 tw = 350.50 | 3340 tw = 167.00 | 240 auto |
| bus-timetable-station-left-times-right | 132.15 | 2633 tw = 131.65 | **0** | 240 auto |

The gap is measured correctly and then taken away: the page is over budget by the table rows' own
growth (`cellGrowTw` 3360-6303 tw) and the FOOTERGAP shave (`DocxWriter.java:3614-3672`,
`shaveLastGap` at 2098) rewrites the page's **last** `w:before` — exactly this paragraph. The engine's
own debug line prints it: `FOOTERGAP grow=3904 gave=3904 auto=12856 budget=16836`.

`gapCapTw()` does not clamp (spendGaps true → 20000 tw) and `inFootBand` (1351,
FOOT_BAND_FRACTION 0.90) changes nothing, because no gap here is over the cap.

## The construct, and its measured effect

    int shaveBudgetTw = inFootBand(ctx, ctx.footBottomPt) ? 0 : cellGrowTw;      // :3617
    int want = inFootBand(ctx, ctx.footBottomPt) ? 0 : Math.min(autoScopeTw, overAuto);  // :4235

With the shave suppressed in the foot band, the gap survives, `before` stays above `footPart()`'s
673-tw bail (4453) and the line moves into a section footer. LibreOffice leg, source vs render:

| document | foot-line dy before | after | n_out before → after | clears? |
|---|---:|---:|---:|---|
| table-with-no-header-row | −215.51 | −1.01 | 2 → 0 | **yes** |
| mobile-bill | −202.51 | −1.01 | 76 → 74 | no |
| marksheet-university-consolidated | −113.01 | −1.01 | 103 → 109 | no |
| eway-bill | −194.41 | −1.01 | 22 → 20 | no |
| 320_balance_sheet_statutory | −175.99 | −35.79 | 5 → 5 | no (`footPart` still bails) |
| bus-timetable-station-left-times-right | −123.33 | −1.43 | 71 → 69 | no |

Over all 44 solo-18 documents the LibreOffice leg goes **11 → 13 pass**, 0 newly fail, no page-count
change anywhere.

## Why it is not a lever: the negative runs are 2 of 196

The stored **Google** verdicts show the out-of-tolerance runs are overwhelmingly **positive** — the
table rows growing, the very `cellGrowTw` the shave is paying for:

| document | n_out (Google) | budget | negative out-runs | most positive |
|---|---:|---:|---:|---:|
| table-with-no-header-row | 196 of 215 | 11 | **2** | +371.71 |
| mobile-bill | 107 of 112 | 6 | **2** | +47.64 |
| marksheet-university-consolidated | 150 of 164 | 9 | **2** | +163.26 |
| eway-bill | 124 of 129 | 7 | **2** | +126.33 |
| 320_balance_sheet_statutory | 72 of 73 | 4 | **5** | +53.26 |
| bus-timetable-station-left-times-right | 169 of 177 | 9 | **2** | +6.54 |

Removing 2 out-runs against a budget of 11 changes no verdict. **Predicted Google clears: 0 of 6, 0 of
44.** The LO leg and the Google leg disagree badly on these documents (table-with-no-header-row is
n_out 2 in LO and 196 in Google), so the LO "+2 of 44" is not a Google prediction.

Not measured: the Google leg (no Drive round trip from the sub-agent), and the other 200 corpus
documents. Side effects seen on the LO leg only, all on documents that already fail 18_displacement.
