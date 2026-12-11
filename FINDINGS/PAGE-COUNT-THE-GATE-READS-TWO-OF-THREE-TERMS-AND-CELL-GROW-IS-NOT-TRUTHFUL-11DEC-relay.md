# The page-count gate reads two of the three terms - and the third, cell growth, is not truthful

11 Dec 2026 · relay slot, 14:11 IST start · engine in tree `e513d5ae864272c7` · slot recovered from
a claim that never beat (see BLOCKERS.md, 14:12)

**Stage A.** Google refused **26** of 244 (gverify store: `page_count_refused`), the report prints
25 refused of 242 verified; LibreOffice refused **8** of 244. Both above zero, so Stage A was the
only work and `[page-count]` the only row. Row 233, `80_gstin_pan_cin_ifsc_table`, 0 of 5 attempts.

## What the surplus sheet carries, measured through Drive

`80_gstin_pan_cin_ifsc_table` is 1 page in the source, **1 page in LibreOffice**, **2 pages in
Google**. The second sheet carries one line:

    Deputy Commissioner (Commercial Taxes), Tumakuru Division

Google's page 1 ends at 818.7 pt of an 841.9 pt sheet; that line needs 39 pt (548 tw of
space-before + its line box). The source puts it at 628.0, LibreOffice at 628.8, Google at 828.9 -
a **200 pt drift accumulated down the page**, and it is progressive: by the third dealer block Google
is 85 pt lower than LibreOffice.

## The model says the page has 205 pt of slack

    FLOW page=1 flowTw=12733 budgetTw=16836 overTw=-4103 ... writtenTw=12726

4103 twips = 205 pt of judged slack, and Google lays the page 181 pt taller than the source drew it.
**No arm fired**: no `AUTOPAGE`, no `FOOTERGAP`, no `BODYGAP`. The engine wrote the page it thought
fitted and Google answered with a second sheet.

## Why: the gate reads two of the three terms the writer already tracks

`DocxWriter` tracks the page's Google height as three numbers:

| term | what it holds | in the geometric test at line 1807 |
|:--|:--|:--|
| `writtenTw` | the page's own height | yes |
| `googleExtraTw` | the excess Google lays on the **prose** lines | yes |
| `cellGrowTw` | the excess Google lays on the lines **inside table cells** | **no** |

`table()` cannot charge cell growth to the page - only the tallest column advances the flow, so the
row is charged instead (`cellGrowTw`, per the comment at the `cps` branch). The gate asked only for
`googleExtraTw`. A page made of tables is a page whose whole Google excess is invisible to the gate.

Measured over all 26 Google refusals, converting each with `-Dp2w.debugFlow=1`: **nine carry no
prose excess at all and no arm fires on them** - `80_gstin_pan_cin_ifsc_table` (4103 tw slack),
`370_offer_letter` (4763), `52_one_cm_margin_wide_body` (4307), `eq-matrix-05` (8411),
`406_passport_mrz_page` (2627), `344_customs_declaration` (1704), `360_restaurant_menu` (1395),
`script-devanagari-heavy-08` (3940), `401_trifold_brochure` (6972).

## The arm, and what it measured

Added `cellGrowSeen` to the gate and to the slack arithmetic (two-term sum -> three-term sum), on
both the rewrite gate and the `BODYGAP` arm. Built, corpus converted (244 of 244), full score
(243 of 243), `rank.py` published.

**Touched set, computed not guessed** - entry-content hash of all 244 `.docx`, HEAD vs patched:
**25 of 244 differ.**

| | |
|:--|:--|
| `80_gstin_pan_cin_ifsc_table`, Google, through Drive | **2 pages -> 1 page**, content ends 785.1 pt |
| arms that now fire on the 26 refusals | 24 of 26 (was 17 of 26) |
| `script-devanagari-heavy-08` share@5 | 1.69 -> **93.31** |
| `76_devanagari_table` share@5 | 12.47 -> **63.28** |
| `360_restaurant_menu` share@5 | 43.78 -> **52.24** |

`rank.py`: `REGRESSION: 3 document(s) worse than baseline`. **The change was reverted**, the tree is
back at HEAD, `regress.py --check` PASS, nothing committed from it.

## Why it failed, in one line

**`cellGrowTw` over-counts, so the three-term gate rewrites pages Google renders fine.**
`googleLineExcessTw(size)` is `1.18*size - hairline(size)` - the excess for a flow line written
`before + hairline`. A cell paragraph is written differently: the branch at the `cps` cell path sets
`w:line` to the **box**, i.e. the pitch itself ("THE LINE ADVANCE IS THE BOX"), so the excess a cell
line really costs Google is not that expression at all. Measured on `80_gstin`: the model's cell
pitch is 15.4 pt at 8.5 pt type, Google's is 17.1 pt - a real excess of 1.7 pt a line, where
`googleLineExcessTw(8.5)` says 9.4 pt, **5.5x too large**. `76_devanagari_table` is the proof that
the over-count matters: Google renders it fine today, the inflated term said "over the paper", the
rewrite ran, and its share@5 went 12.47 -> 63.28.

## The constant is already measured - the 06:49 run this morning has it

`tools/p2w-bench/FINDINGS/11DEC-THE-FOOT-BAND-GAP-IS-THE-LAST-LINE-OF-A-REFUSED-PAGE-fixer.md`,
instrumented at HEAD on `301_lab_report_panel`: **`cellGrowTw` charges 192 twips a row where Google
lays 110** - 1.74x the measured truth - and that finding already names the consequence: "that
over-charge is what makes every arm built on it fire on documents Google does not refuse". This run
is that consequence, measured from the other side: the arm fired on `76_devanagari_table`, which
Google does not refuse, and took its share@5 from 12.47 to 63.28. So the calibration is not a
research question, it is a 192 -> 110 correction that has to be made before `cellGrowTw` is allowed
into a gate, and the per-row figure has to become a per-line one because a row is 1 to 4 lines.

## What the next run should do, in this order

1. **Make `cellGrowTw` truthful for the absolute-y cell path** before it is allowed into any gate.
   The measured starting point is 110 twips a row at `301_lab_report_panel`'s type size against the
   192 charged; this run adds the second point (8.5 pt type, 308-twip box: model 15.4 pt, Google
   17.1 pt).
   The quantity to calibrate is Google's charge for a paragraph whose `w:line` is the box, not the
   hairline: two points are already measured (8.5 pt type, box 308 tw: model 15.4 pt, Google
   17.1 pt). `calibrate.py` already holds the per-face ratios; the missing term is what Google does
   with `w:line` above the hairline floor inside a cell.
2. Only then re-run the three-term gate. It is the right test; the third term is not yet a number.
3. `80_gstin_pan_cin_ifsc_table` is a **proven 2 -> 1** under this arm. It is worth 1 refusal and it
   is reproducible through Drive in one round trip.

## Instrument notes, for the record

* The gate at line 1990 (`BODYGAP`) shaves whatever a gap can find and does **not** require it to
  cover `wantTw`, although the comment above it says "the arm must refuse a partial payment rather
  than shave what it can find". Left as it is - it is not the cause here and changing it unmeasured
  would be a second unmeasured change in one run.
* `-Dp2w.debugFlow=1` prints `AUTOPAGE` only inside the rewrite block, so on a page the model thinks
  fits there is no line showing its Google height. Adding that line to `FLOW` is a 1-line change and
  it is what made the nine invisible pages visible here.
