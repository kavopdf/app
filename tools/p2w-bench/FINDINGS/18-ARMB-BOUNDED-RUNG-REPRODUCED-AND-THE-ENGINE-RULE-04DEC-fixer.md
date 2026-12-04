# 18_displacement: Arm B reproduced independently at 47/47 — the bounded rung is real, and here is the engine rule

**04 Dec 2026, fixer slot 08:25. Engine `6c932780c45671c4` (HEAD, unmodified).** Every number is
Google Docs, through `probe-docx.sh`, on the same build of the document.

This run did not trust the 04:59 run's Arm B; it re-ran it from scratch. It reproduces exactly.

## The pair, measured today

| build | `w:trHeight` on the 10 tall rows | Google | `n_out` | budget | med dy | worst pt |
|:--|:--|:--|--:|--:|--:|--:|
| control (engine as it stands) | 370 on all ten | 46/47 FAIL `18_displacement` | **28** | 11 | +0.7 | 4.0 |
| **arm B** | 365 on the **last four** (0-based rows 17, 19, 22, 24) | **47/47 PASS** | **0** | 11 | +0.2 | 1.8 |

Control `n_out` 28, med +0.7, worst 4.0 — the 04:59 finding recorded 28 / +0.7 / 3.99. The arm lands
0 out against a budget of 11. **Reproduced, not inherited.**

## What the engine actually writes, and why the ten rows are tall

`ConvertOne table-with-no-header-row` emits this `w:trHeight` sequence, 26 rows, in document order:

```
350 350 370 350 370 350 350 370 350 370 350 350 370 350 370 350 350 370 350 370 350 350 370 350 370 350
```

Sixteen rows at 350 tw, ten at 370, and the 370s sit on a repeating 3-row beat. The page draws its 26
rows at **exactly 18.40 pt** apart, which is **368 tw** — between the two rungs the engine has. The
engine's own rung (`ROW_RUNG_UNDER_TW = 10`, `DocxWriter.java:54`, applied at `:6601` under
`pitchBinds && footRoom`) never reaches these ten rows, so they stay at 370 and lay ~0.58 pt tall
each. The excess is **cumulative**: nothing crosses tolerance until the fifth tall row, and from
there to the foot of the page every row is out. That is why the worst offenders are the running
footer and the caption *below* the table, not the table itself.

Charging 365 to the last four tall rows bounds the accumulated excess instead of shifting it, and
every run on the page comes back inside tolerance.

## The engine rule, stated precisely enough to implement

> **Bound the cumulative row excess; do not shift it.** When a table's declared row heights alternate
> between two rungs across eight or more rows, and the taller rung is above the page's own row pitch,
> write the taller rows at the lower rung once the excess accumulated so far has passed about 1.5 pt —
> then restart the accumulation.

The general form, which needs no alternating-rung detector at all, is an error-diffusing accumulator
over the table — the same arithmetic as Bresenham:

```
targetCumTw = (r + 1) * pagePitchTw        // pagePitchTw from rowEdge[r+1] - rowEdge[r]
thisRowTw   = clamp(targetCumTw - writtenCumTw, 0, rowCapTw)
writtenCumTw += thisRowTw
```

`writtenCumTw` starts at 0 for the table and `pagePitchTw` is the uniform page pitch when the row
edges are uniform. Arm B is that formula with `pagePitchTw = 368` applied by hand to the ten tall rows.

**Guard it hard before it goes near the corpus.** Only when all of these hold, or the change will
move tables it has no business moving:

1. `exactRows` and `rowEdge != null` — the page's own row edges were measured.
2. The page pitch is **uniform** across the table (every `rowEdge[r+1] - rowEdge[r]` within ~0.1 pt),
   so there is one true target and not an average of two.
3. The declared `rowTwHere` is **constant** across the table — the accumulator must not fight a table
   whose rows genuinely differ.
4. At least 8 rows.
5. The deviation `|declared - pagePitch|` is at least one rung (5 tw) — below that the rung
   quantisation is the whole error and diffusion buys nothing.

## The three documents that decide it

Do not land this on a corpus pass alone. Probe these three first; they are the whole test, ~15 s each:

| document | today | must be after |
|:--|:--|:--|
| `table-with-no-header-row` | 46/47, `n_out` 28 | **47/47, `n_out` 0** |
| `362_price_list_dense` | **42/42 PASS** | 42/42 — its rows are already right; the accumulator must leave it alone |
| `16_right_aligned_amounts_txtpos` | **42/42 PASS** | 42/42 |

`362` and `16_right` are the pair that killed Arm C this run (see
`ARMC-REFUTED-IN-GOOGLE-TWO-CLEAN-DOCUMENTS-REGRESS-04DEC-fixer.md`). Any row-height rule that moves
them is wrong, whatever it does for the table document.

`price-list-2col-dense-right-aligned` is the fourth: the blanket -10 tw rung cost it 41/42 → 40/42 on
`46_text_crossing_rule` (27 Nov). A rule that is bounded rather than blanket should not reach it, and
that is worth one probe.

## Cost, measured this run

`ConvertOne` 4 s, `edit.py` <1 s, `probe-docx.sh` 13–16 s a document. The whole pair above cost
under two minutes once the pod was warm. The engine rule plus the full gate is the expensive part:
build 35 s, corpus convert ~220 s, score ~21 min in five slices, `regress.py --stamp/--check` ~2 min.

## The blocker, measured: `77_arabic_rtl_document`'s control is not 18.72

The run before this one reverted the engine rule because `77_arabic_rtl_document` went max_pt
18.72 -> 50.40. It never re-scored the control, so 18.72 was unverified. It is measured now, at HEAD,
engine `6c932780c45671c4`, through `probe-docx.sh`:

| `77_arabic_rtl_document` at HEAD | |
|:--|:--|
| checks | **40/47** — 7 failing |
| `18_displacement` | med_dy **+11.1**, worst **34.27**, `n_out` 12 of 22 matched runs, budget 2 |
| `17_matched_runs` | source 44, render 22 — half the runs never matched |
| `26_text_overlap` | 135 |

So the control's worst line is **34.27 pt**, not 18.72, and this document is seven checks from clean
before any row-height rule touches it. Three consequences:

1. The arm's cost is real but smaller than recorded: 34.27 -> 50.40 is about +16 pt on one line, not
   +31.7. The 18.72 was not this engine's number.
2. The document cannot become clean from this class whatever the arm does. Its `17_matched_runs` of
   44 vs 22 and `26_text_overlap` of 135 are RTL reading-order failures, not row pitch.
3. Non-negotiable 3 still refuses it. A regression is a regression on a document that is already
   failing. The guard this needs is one that does not reach a table whose rows are already out of
   tolerance — the accumulator should refuse to act on a table whose control `n_out` is non-zero,
   which is a property the engine does not currently compute but the row loop could carry.

**Do not land the arm until 77_arabic's 18_displacement `n_out` is unchanged at 12.** That is a single
probe and it is the whole remaining objection.

## Blast radius, measured statically over the whole converted corpus

Before spending the corpus pass, the guard was checked against every table the engine has already
written. Static scan of `word/document.xml` in all 243 converted documents: a table fires the rule
only if it has **≥8 rows**, **exactly two distinct `w:trHeight` values**, and those two values
alternate across **≥50%** of the row boundaries.

| | |
|:--|:--|
| documents scanned | **243** |
| tables that would fire | **39**, across **20** documents |
| height pair, every one of the 39 | **350 / 370** |

The 20: `admit-card`, `balance-sheet-and-profit-loss`, `bank-statement-5-pages`,
`boq-tender-bill-of-quantities`, `delivery-challan`, `electricity-bill`, `eway-bill`,
`form16-part-b`, `gst-invoice-multipage-item-table`, `gst-invoice-with-qr-code`,
`insurance-policy-schedule`, `invoice-line-items-qty-rate-amount`, `itr-computation-with-slab-table`,
`landscape-page-inside-portrait-document`, `marksheet-subject-left-marks-right`,
`marksheet-university-consolidated`, `mobile-bill`, `mutual-fund-statement`,
`one-page-rotated-180-degrees`, `property-tax-receipt`, `salary-slip-factory-wages`,
`table-across-page-break-repeated-header`, `table-with-no-header-row`,
`very-long-single-column-table`.

**And the three documents that decide safety are all outside it**, which is why the guard is the
right one and the previous run's rule was not:

| document | its one table | fires? |
|:--|:--|:--|
| `77_arabic_rtl_document` | 5 rows, heights `370 / 390 / 750` | **no** — under 8 rows, three distinct heights |
| `362_price_list_dense` | 29 rows, heights `168 / 240` | **no** — alternation below the 50% bar |
| `16_right_aligned_amounts_txtpos` | 13 rows, uniform `380` | **no** — one declared height |

So the guard I wrote **removes the `77_arabic` blocker by construction**: the previous run's rule was
a budget over "the ten tall rows" of any table, which reached a five-row Arabic table it had no
business touching. The alternating-rung detector cannot reach it. That is the difference between a
trade and a fix, and it is a static property, not a hope.

The corpus pass is still owed before a commit — the gate wants the whole corpus re-measured on the
patched engine — but the 20 documents above are the entire list it can move, and none of them is
currently clean in Google except `table-with-no-header-row`'s own class target.
