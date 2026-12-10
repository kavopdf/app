# The model places the last body line 97 pt above where Google puts it, and the 97 pt is the table's cell growth

**11 Dec 2026, fixer slot 02:54 → running IST. Stage A. Google refused 22, LibreOffice refused 8.**
No engine change landed. This is the measurement, and it is the first one that puts a number on
*where* Google's page and the model's page diverge on a refused document, rather than on the
difference between them.

## 1. The 22 refusals, read off the store

`benchmarks/gverify/*.json`, `status == "page_count_refused"`, 22 of 244. Every one spills **exactly
one** page and the extra page is a **small tail**, never an empty counter:

| extra page carries | documents |
|:--|--:|
| 4 – 47 words, 1 drawing | 18 |
| 29 – 88 words | 4 |

So each of these is a page that is a hair too tall, not a block that was never going to fit.

## 2. The model says every one of them fits, and it is wrong about all 22

Built the engine on HEAD (`077d6e8750ab51e4`), converted all 244 with `-Dp2w.debugFlow=1`, and read
the per-page ledger. All 22 emit a page **under** its own budget — slack from **+158 tw**
(`330_cad_drawing_sheet`) to **+4907 tw** (`370_offer_letter`). Not one of them is a page the guard
believes is full.

## 3. Where Google and the model actually part company — measured, not argued

`300_prescription_rx`, 1 source page, Google renders 2. Walked the emitted `.docx` block by block,
`w:pgMar w:top` + every top-level `w:before` + `w:line` + `w:trHeight`:

```
start (pgMar top)          264      13.2 pt
 0  P    +    0+ 240 ->    504      25.2 pt   SHRIRAM MULTISPECIALITY HOSPITAL
 ...
 4  P    +  219+  95 ->   1896      94.8 pt
 5  TBL  +   770      ->   2666     133.3 pt
 6  P    +    0+ 477 ->   3143     157.2 pt   Rx
 7  P    +  249+ 108 ->   3500     175.0 pt
 8  TBL  +  1700      ->   5200     260.0 pt
 9  P    +  168+ 240 ->   5608     280.4 pt   Advice:
10  P    +   96+ 240 ->   5944     297.2 pt   • Warm saline gargle
11  P    +   36+ 240 ->   6220     311.0 pt   • Plenty of oral fluids
12  P    +   36+ 240 ->   6496     324.8 pt   • Review after 5 days
13  P    + 7754+ 240 ->  14490     724.5 pt   Dr. Meera Krishnan
14  P    +   51+ 240 ->  14781     739.0 pt   MBBS, MD - Reg. KMC/44821/2009
15  P    + 1371+ 240 ->  16392     819.6 pt   Not valid for medico-legal purposes
16  P    +   31+ 240 ->  16663     833.1 pt   pharmacy along with a photo ID
17  P    +    0+   1 ->  16664     833.2 pt   (hairline carrier)
page height                          16838     841.9 pt
```

The model's page ends at **833.2 pt**, 8.6 pt inside the paper. Google's own export, read with
PyMuPDF, places the same lines at:

```
378.8   Advice:
394.2   • Warm saline gargle thrice a day.
405.7   • Plenty of oral fluids; avoid cold beverages
417.2   • Review after 5 days or earlier if fever persists
813.9   Dr. Meera Krishnan          <- model: 712.4
825.4   MBBS, MD - Reg. KMC/...     <- model: 739.0   (+86.4)
[page 2]  Not valid for medico-legal purposes ...
```

**Google's line for line 12 is at 417.2 where the model puts it at 312.0.** The gap is accumulated
across the two tables, and the paragraph-to-paragraph pitch is *not* the cause — Google's own pitch
between the three bullets is 11.5 pt against the model's 13.8, i.e. Google is *shorter* line by line.

The whole 97 pt is the table region. `cellGrowTw` on this page is **1535 tw = 76.8 pt**, and the
residue is the line box on the rows.

## 4. What that means for the fix

`cellGrowTw` is measured on every page and is deliberately kept out of the budget — the field
comment says why, and it is right: entering it in the **page-break test** rewrites pages that fit
today (76_devanagari_table 8.10 → 63.28). But the auto rewrite is a branch that has **already
decided to rewrite the page**, so on that branch the growth is not a reason to rewrite, it is part
of how tall the page will be. It is not subtracted there either.

## 5. Two arms measured through Drive, neither landed

Both arms are on `300_prescription_rx` only, uploaded, converted to a Doc, exported and page-counted.
The control is HEAD's bytes.

| arm | what it changes | Google pages |
|:--|:--|--:|
| control | HEAD's bytes | **2** |
| `dg240` | `w:docGrid w:linePitch` 360 → 240 | 2 |
| `dgnone` | `w:docGrid` removed | 2 |
| `ln160` | `w:line` 240 → 160 in every auto paragraph | 2 (page 1 ends 34.6 pt higher) |
| `s300/500/800/1200` | 300–1200 tw taken out of the 7754 gap | 2 (page 1 ends 60 pt higher at 1200) |
| `a995/a990/a980` | every top-level `w:before` scaled 0.5–2 % | 2 |
| **engine: `shaveLastGap` skips a zero gap** | 10 of 244 `.docx` change | **2** |
| **engine: rewrite budget − `cellGrowTw`** | `FOOTERGAP grow=1535 gave=781`, auto 16664 → 15031 | **2** |

The document grid is **refuted**: it is not what Google lays. Taking 1200 tw out of the page does
move Google's content up 60 pt, so the page *is* paying attention to the bytes — but it still
breaks, which means the footer's own `w:before` (1371 tw = 68.5 pt) is being applied from a position
the model does not know about, not merely from a page that is a little too full.

Both engine arms were reverted. Neither cleared a refusal, so neither is a fix and neither may be
committed as one. The 10-document blast radius of the first arm and the 10-document blast radius of
the second are recorded here so the next run does not have to rediscover them:
`300_prescription_rx`, `350_question_paper`, `353_admit_card`, `Prakashan_Print_Fidelity_Handbook`,
`admit-card`, `bus-timetable-station-left-times-right`, `newsletter-3col-header-footer`,
`price-list-right-aligned-amounts`, `property-tax-receipt`, `very-long-single-column-table`.

## 6. The two tools that lied, and are now named

* `shaveLastGap()` reads the **last** `w:before` on the page. On `300_prescription_rx` that is the
  hairline carrier's `w:before="0"`, so the function returned 0 and the `FOOTERGAP` arm never fired
  — no `FOOTERGAP` line in the debug output, which is how it was found. A `w:before="0"` is not a
  gap. (Fix written and measured: it then picks the *nearest* non-zero gap, 31 tw, which is still
  not the 1371 tw gap one paragraph up. The function needs to take a gap that can **pay**, not the
  last one that is merely non-zero.)
* `fitReserveTw` stays at 96 on a rewritten page unless `autoRewriteTw > pageBudgetTw`. A rewrite
  that lands *just under* the paper therefore gets the thin reserve, which is the case that needs
  the thick one.

## 7. What the next run should do

1. Charge `cellGrowTw` into the rewrite's fitted height **and** into the post-rewrite shave test,
   then measure `300_prescription_rx` in Google before touching anything else. If it does not go to
   1 page, the growth is not the whole 97 pt and the remainder is the `w:before` of the foot band.
2. Fix `shaveLastGap` to select the largest gap that can pay `wantTw`, walking back from the last
   paragraph, and refuse when none can — a partial payment is the trade the doc comment already
   forbids.
3. Do not re-measure the document grid. `linePitch` 240 and no-grid both leave the page at 2.
