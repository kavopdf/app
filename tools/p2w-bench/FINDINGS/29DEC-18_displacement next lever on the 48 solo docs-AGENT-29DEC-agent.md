# Is there an untried, cheap, Google-safe lever for `18_displacement` on the 48 solo documents?

**Short answer: no.** The 48 divide cleanly into three engine-visible groups, the largest is the
26 ruled-table documents (drawn `w:tblBorders/w:insideH`), and the "ruled table row is 0.75 pt
taller in Google" hypothesis and its stated `next:` line were **not untried** — that exact construct
(the horizontal rule moved off `tblBorders/insideH` into `w:pBdr` on the cell's last paragraph) has
been built and measured **nine times** (attempts 15, 36, 37, 43, 44, 45, 46, 47, 48, plus the
27 Nov and 22 Dec probes). It removes the 0.75 pt/row charge exactly as the hypothesis predicts and
clears **no** document in the current 48, because on these documents the charge is a small part of
the displacement, and because no engine-visible predicate separates the 4 documents it gains from
the 5 it loses (2 806 predicates screened). `HYPOTHESES.md`'s `next:` line is stale.

**What I read** (nothing in the clone was modified; the engine was not built and the corpus was not
run): `tools/p2w-bench/HYPOTHESES.md` §18_displacement; `tools/p2w-bench/ATTEMPTS.json` key
`18_displacement` (attempts = 59, 52 recorded reasons, 60 outcomes, `state: open`, `status: PARKED`,
`last: 29 Dec 13:40`); `benchmarks/gverify/*.json` (244 records — clean **36**, failing 18 at all
208, **solo 48**); `benchmarks/RANKING.csv` neighbours `benchmarks/CENSUS.csv` and
`benchmarks/DISP-TABLE.csv`; and the `29DEC-*` FINDINGS files on 18_displacement, in particular
`29DEC-AGENT-18-DISPLACEMENT-NO-UNTRIED-GOOGLE-SAFE-LEVER-AFTER-ATT52-53-29DEC-agent.md`,
`29DEC-AGENT-THE-27-SOLO-18-DOCS-WITH-NO-DRAWN-INSIDEH-…-29DEC-agent.md`,
`29DEC-AGENT-NO-ENGINE-VISIBLE-PREDICATE-SEPARATES-PBDR-GAINS-FROM-LOSSES-29DEC-agent.md`,
`29DEC-18_DISPLACEMENT-ATT60-ARIAL-AUTOBOX-ONE-SHEET-LANDED-29DEC-fixer.md`, and the earlier
`28DEC-AGENT-ARM15-BLAST-RADIUS-82-DOCS-CARRY-INSIDEH-26-FAIL-18-ALONE-28DEC-agent.md`,
`28DEC-AGENT-18_DISPLACEMENT-EVERY-REFUTED-ARM-PREDATES-TODAYS-ENGINE-28DEC-agent.md`,
`28DEC-AGENT-18_DISPLACEMENT-NO-UNTRIED-GOOGLE-SAFE-LEVER-ON-THE-53-SOLO-DOCS-28DEC-agent.md`.

---

## 1. The 48 solo documents, and the grouping

Population: every `benchmarks/gverify/<doc>.json` whose `failed == ["18_displacement"]`. That is
**48 of 244** (244 records: 36 clean, 208 failing 18_displacement, 48 of those failing it alone).

The set is the 53 solo documents of 28 Dec **minus the five that have since been cleared**:
`310_court_judgment`, `313_power_of_attorney`, `321_auditors_report` (clean on engine
`315bbe2480f682a8`, 29 Dec 01:41 — the box-exact construct that landed at attempt 55) and
`413_tagged_pdf_actualtext`, `414_transparency_softmask` (clean on engine `3fd8de454c1d069e`, 29 Dec
10:39 — attempt 60's Arial auto-box, "Google clean 33 → 36 of 244"). Both of those landings are on
the **body/line-box** class, not the table class — which is the first piece of evidence about where
the remaining upside is.

### Grouping by an engine-visible property

The decisive write-time property is the table's border state, because the engine writes
`w:tblBorders` itself (`DocxWriter.borders()`) and the 0.75 pt charge is carried by a drawn
`insideH`. The 48 fall into three disjoint groups:

| group | property the engine can see at write time | documents | share |
|---|---|---:|---:|
| **A** | `w:tbl` present **and** `w:tblBorders/w:insideH` drawn (`w:val` ∉ {nil, none}) | **26** | 54 % |
| **B** | `w:tbl` present, all six `tblBorders` `nil`/`none` (whitespace table; rules are shapes) | **18** | 38 % |
| **C** | no `w:tbl` at all (body text only) | **4** | 8 % |

Two other coarse properties, for completeness: **44 of 48 carry at least one `w:tbl`** (A+B), and
**44 of 48 are one page** (the exceptions are `417_rotate180_and_mirrored`,
`balance-sheet-and-profit-loss`, `legal-pleading-us-01` at 2 pages and
`landscape-page-inside-portrait-document` at 3). Neither splits the set usefully — the table split
is the one that separates mechanisms.

Group membership and per-document numbers, all read from `benchmarks/gverify/*.json`:

| group | document | pages | n_out | med_dy (pt) | worst_dy (pt) | tallest out-run size (pt) |
|---|---|---:|---:|---:|---:|---:|
| A | `301_lab_report_panel` | 1 | 86 | +17.6 | 68.6 | 9.0 |
| A | `303_discharge_summary` | 1 | 37 | +15.0 | 15.6 | 8.5 |
| A | `316_contract_with_schedules` | 1 | 30 | +7.6 | 34.3 | 10.0 |
| A | `320_balance_sheet_statutory` | 1 | 72 | +18.3 | 143.0 | 8.0 |
| A | `325_demat_holdings_statement` | 1 | 82 | +12.1 | 48.6 | 7.2 |
| A | `341_shipping_manifest` | 1 | 274 | +20.8 | 328.3 | 7.0 |
| A | `342_packing_list` | 1 | 50 | +17.4 | 18.6 | 8.0 |
| A | `370_offer_letter` | 1 | 26 | +12.8 | 15.8 | 10.5 |
| A | `381_incident_report_timeline` | 1 | 60 | +13.5 | 58.5 | 7.5 |
| A | `402_calendar_month_grid` | 1 | 36 | +9.1 | 18.6 | 11.0 |
| A | `balance-sheet-and-profit-loss` | 2 | 168 | -11.9 | 40.0 | 12.0 |
| A | `electricity-bill` | 1 | 118 | +11.5 | 65.2 | 7.2 |
| A | `eway-bill` | 1 | 124 | +27.1 | 162.1 | 7.2 |
| A | `gst-invoice-3line-items` | 1 | 103 | +23.7 | 98.3 | 6.6 |
| A | `insurance-policy-schedule` | 1 | 97 | +19.0 | 93.8 | 7.2 |
| A | `invoice-line-items-qty-rate-amount` | 1 | 82 | +8.0 | 30.9 | 7.8 |
| A | `landscape-page-inside-portrait-document` | 3 | 92 | +9.7 | 76.6 | 7.4 |
| A | `marksheet-subject-left-marks-right` | 1 | 85 | +17.0 | 90.6 | 8.4 |
| A | `marksheet-university-consolidated` | 1 | 150 | +15.6 | 163.3 | 7.6 |
| A | `mobile-bill` | 1 | 107 | +10.4 | 174.9 | 7.4 |
| A | `purchase-order` | 1 | 99 | +9.6 | 105.4 | 7.2 |
| A | `report-2col-table-spanning-both-columns` | 1 | 19 | +1.7 | 5.1 | 20.0 |
| A | `salary-slip-corporate` | 1 | 150 | +10.8 | 49.6 | 7.4 |
| A | `table-with-merged-cells` | 1 | 82 | +15.5 | 20.5 | 7.2 |
| A | `table-with-no-header-row` | 1 | 196 | +11.1 | 371.7 | 7.4 |
| A | `two-tables-stacked-with-no-gap` | 1 | 67 | +14.5 | 50.5 | 7.4 |
| B | `16_right_aligned_amounts_txtpos` | 1 | 53 | +8.2 | 32.7 | 9.0 |
| B | `22_invoice_four_columns_txtpos` | 1 | 59 | +11.8 | 38.9 | 9.5 |
| B | `25_signature_block_underscores_txtpos` | 1 | 26 | +9.8 | 40.8 | 10.0 |
| B | `27_two_column_left_short_txtpos` | 1 | 12 | -2.5 | 5.3 | 8.8 |
| B | `29_dot_leaders_txtpos` | 1 | 12 | -1.2 | 9.3 | 11.0 |
| B | `302_radiology_report` | 1 | 30 | +20.9 | 28.5 | 8.5 |
| B | `362_price_list_dense` | 1 | 255 | +7.7 | 11.1 | 7.0 |
| B | `365_recipe_card` | 1 | 17 | +1.2 | 17.4 | 8.5 |
| B | `374_org_chart` | 1 | 20 | +4.5 | 61.6 | 7.5 |
| B | `41_coloured_headings_white_bg` | 1 | 29 | +10.0 | 15.0 | 12.5 |
| B | `61_two_col_abstract_spanning` | 1 | 26 | -4.4 | 8.6 | 8.8 |
| B | `73_marksheet_subject_marks_grade` | 1 | 58 | +7.9 | 11.8 | 9.0 |
| B | `annual-review-2col-uneven-columns` | 1 | 42 | -6.8 | 13.3 | 22.0 |
| B | `balance-sheet-two-columns-of-figures` | 1 | 90 | +13.0 | 13.6 | 7.8 |
| B | `bus-timetable-station-left-times-right` | 1 | 169 | +4.8 | 119.4 | 8.6 |
| B | `legal-pleading-us-01` | 2 | 25 | -2.4 | 7.7 | 10.0 |
| B | `payslip-label-left-amount-right` | 1 | 97 | +7.3 | 91.4 | 8.6 |
| B | `price-list-right-aligned-amounts` | 1 | 162 | +15.8 | 565.9 | 8.8 |
| C | `334_patent_document` | 1 | 2 | +1.2 | 25.9 | 7.0 |
| C | `53_single_space_body_15_headings` | 1 | 7 | -2.1 | 4.8 | 10.0 |
| C | `415_inline_images` | 1 | 2 | +15.8 | 21.8 | 11.0 |
| C | `417_rotate180_and_mirrored` | 2 | 8 | +2.3 | 51.5 | 16.0 |

Group statistics (medians over each group):

| quantity | A — 26 ruled | B — 18 whitespace | C — 4 body only |
|---|---:|---:|---:|
| pages | 1 (3 docs 2–3 pp) | 1 (2 docs 2 pp) | 1 (1 doc 2 pp) |
| `n_out` | 85.5 | 36.0 | 4.5 |
| `med_dy` | +13.15 pt | +7.5 pt | +1.75 pt |
| tallest out-run size | 6.6–20.0 pt (mode 8.5–9) | 7.0–22.0 pt | 7.0–16.0 pt |

**Which groups are large:** A is the largest at 26 (54 %), B is second at 18 (38 %), C is 4.
The 26 are the ones the ruled-row hypothesis is about; the 18 are the ones the auto-line-box
construct just proven at attempts 55/60 is about (their dy is a ramp of 0.17–0.70 pt per line —
`29DEC-AGENT-THE-27-SOLO-18-DOCS-…` §2); the 4 are `334_patent_document` (2 out-runs),
`53_single_space_body_15_headings` (7), `415_inline_images` (2) and
`417_rotate180_and_mirrored` (8, a rotated-page placement).

*Caveat on provenance.* The insideH classification is the one the 28 Dec run measured off the built
`word/document.xml` (`28DEC-AGENT-ARM15-BLAST-RADIUS-…`: 82 of 244 carry a drawn insideH; 26 of them
were solo then and all 26 are still in today's 48). I did not rebuild the engine, so I did not
re-derive it byte-for-byte; the 22 Dec census (`22DEC-THE-075PT-CHARGE-IS-INSIDEH-…`) and the 28 Dec
one agree, and the only engine change since (attempts 55 and 60) touches flow `w:spacing`, not
`w:tblBorders`. The `docx_table_rows`/`declared_row_pt` columns in `benchmarks/DISP-TABLE.csv` cover
47 of the 48.

---

## 2. The largest group (the 26 ruled tables): is there an untried, Google-box-only lever?

**No — and this is measured, not assumed.** The lever space for a table row's box is exhausted:

1. **The row height itself.** `HYPOTHESES.md` §18_displacement records the eight-variant probe
   (`tools/p2w-bench/probe-rowpitch.py`, 27 Nov): no borders → 15.00/15.00; all six borders →
   15.00/15.75; `trHeight` 285 with all six → 14.25/15.00; `hRule="exact"` → identical to
   `atLeast`. "No value of `trHeight` and no value of `hRule` produces the same row height in both."
   Also measured: `w:hRule="exact"` is inert, Google normalises `exact`→`atLeast`
   (`18_displacement-GOOGLE-IGNORES-TRHEIGHT-1045-relay.md`); `w:tcMar` and `w:vAlign` are
   Google-inert (`24DEC-AGENT-TABLE-TXT-READ.md`); the `tcBorders` form of the rule swap is inert
   on all 82 (attempt 46, `28DEC-ARM15-IN-THE-ENGINE-AS-TC-BORDERS-IS-INERT-ON-ALL-82`).
2. **The one construct that does change Google's row box and nothing else** is the `insideH` →
   `w:pBdr/w:bottom` swap (arm15). It is **tried, nine times** (§3 below).
3. **The paragraph box inside the cell.** The only Google-only asymmetry the record has ever
   established is `w:line` under `lineRule="exact"`: Google ignores `w:line` and lays its own
   `r_g·size`, LibreOffice honours it as twips. That was spent in attempts 49–60 and refused by the
   LibreOffice pixel ratchet each time (att 56: LO share@5 up on 410/412/413/414/417/602; att 57–59
   ascent forms cannot separate the two readers; only the **one-sheet, anchor-free** scope landed,
   att 60). It is also the wrong term: it moves a paragraph's advance, not a ruled row's 0.75 pt
   border charge.
4. **The residual is not the charge.** This is the number that kills the group: with the pBdr arm
   in the engine (attempt 47, engine `166db4d8d5a8bc38`, 84 of 244 docxml moved) the solo documents
   barely moved — `301` 86→79, `303` 37→**37**, `320` 72→**72**, `325` 82→80 — and **0 gained, 3
   lost** (`320` and `381` gained `25_invisible_text`, `325` gained `59_shape_anchor`). The
   0.75 pt × Σ(rows−1) term is 2–12 pt on documents whose median `med_dy` is 13 pt and whose
   `worst_dy` runs to 371 pt.
5. **No predicate can scope it.** `29DEC-AGENT-NO-ENGINE-VISIBLE-PREDICATE-SEPARATES-PBDR-GAINS-FROM-LOSSES`
   screened 50 engine-visible quantities (all table geometry: rows, `trHeight` distribution, row
   slack, extent, squeeze, anchors/cell, merges, page size) as 2 806 single thresholds and all
   pairs and triples: **0 separate the 4 gains from the 5 losses**. The only separator in the whole
   screen is Google's own `med_dy` (107–191 pt for the gains, 9–21 pt for the losses), which the
   engine cannot compute.
6. **The class-level answer is already in the record.**
   `29DEC-AGENT-18-DISPLACEMENT-NO-UNTRIED-GOOGLE-SAFE-LEVER-AFTER-ATT52-53` answers "no" for the
   53-document set; `28DEC-AGENT-18_DISPLACEMENT-NO-UNTRIED-GOOGLE-SAFE-LEVER-ON-THE-53-SOLO-DOCS`
   lists every construct family and its refusal (`w:position`, `w:framePr`, `wp:anchor`,
   `w:drawing`, letter-spacing, `w:jc=distribute` are on `google_safe.py`'s IGNORED list;
   `w:trHeight`, `w:tcMar`, `w:vAlign` are Google-inert; `docGrid linePitch`, paragraph-mark `w:sz`
   and a 1 pt empty run are inert; `w:vanish` removes the advance too). Attempts 49–60 then closed
   the line box as well.

So for the 26, the honest answer to "is there an untried lever that changes the Google row box
only" is **no**: the row box has exactly one Google-only handle (the border), and the border has
been moved off `insideH` nine times.

---

## 3. Was the ruled-table `next:` line ever attempted?

**Yes.** `HYPOTHESES.md` §18_displacement ends:

> `next: emit a ruled table's horizontal rules outside trHeight accounting (zero-height ruled
> paragraphs between rows, or line shapes), then prove 303 reads 15.00 pitch in BOTH renderers.`

That is arm15, and it is in `ATTEMPTS.json` — grep for `insideH` / `pBdr` in the reasons list finds
it in attempts **15, 36, 37, 43, 44, 45, 46, 47, 48** (and the 27 Nov build in
`18_displacement-PBDR-IN-CELL-PARAGRAPH-REFUTED-IN-LIBREOFFICE-27NOV-relay.md`, plus the two patches
`18_displacement-RULES-AS-PBDR-TOP-2330-fixer.patch` / `-BOTTOM-2330-fixer.patch`). The `next:` line
was written 27 Nov and the construct was built for the first time on 22 Dec — the hypothesis block
was never updated after that, which is why it still reads as untried.

What it measured, in order:

| attempt | construct | result |
|---|---|---|
| 15 (22 Dec) | `insideH`→`w:pBdr/w:bottom` per cell, `insideH` dropped | pitch 19.15→18.40 = source, 26 rules still drawn, **clears nothing**; `n_out` 196→212 because the table top is a separate pre-existing +5.91 pt |
| 15b (22 Dec) | above + spacer `w:before` 172→55 | `table-with-no-header-row` `n_out` 196→**4** of budget 11, `med_dy` 11.1→−1.2; still fails on a 211 pt run that is the page footer emitted as the last **body** paragraph (no `word/footer1.xml` in the package) |
| 44 (28 Dec) | arm15 re-measured alone on the newer engine | fails; the table top is still separate |
| 45 (28 Dec) | arm15 + the footer gap un-shaved, byte-edited | **Google 47/47 PASS and LibreOffice 47/47 PASS** on `table-with-no-header-row` — the only double-renderer clean in the record; not landed: arm15 alone loses `59_shape_anchor` on `402_calendar_month_grid`, and the FOOTERGAP shave has no construct-based skip that keeps the four landed wins |
| 47 (28 Dec) | arm15 in the engine, scoped by row slack | 0 gained, **3 lost** (`25_invisible_text` on 320 and 381, `59_shape_anchor` on 325); "the paragraph-border form is not a free replacement for insideH" |
| 48 (28 Dec) | arm15 unscoped, `insideH` left drawn, 88 docxml moved, all 88 measured in Google | 4 gained / 3 became clean (`324`, `76_devanagari_table`, `script-devanagari-heavy-08`) / 5 lost (`59_shape_anchor` ×2, `23_line_pitch` ×3); LO 2 gains, **10 losses**; `regress.py --check` REFUSED; reverted |

**How many of the 48 carry an insideH border: 26** (§1, group A) — exactly the population the arm
edits. Note that all 26 are still solo today: the three documents the unscoped arm made clean
(`324_loan_amortisation_schedule`, `76_devanagari_table`, `script-devanagari-heavy-08`) fail other
checks, so **arm15 closes nothing in the 48** even before the LibreOffice cost is counted.

**What the engine change would have to touch** (if it were ever re-run):

* `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` — `private static String borders(int[] sideSz, String[] sideColour, boolean[] sideDrawn)` at **:9682**, which writes `<w:tblBorders>` and is where `insideH` is set to `single` or `nil` (side index 4 of `TABLE_SIDES`).
* `DocxWriter.java` — `private static void table(StringBuilder sb, PdfToWord.Table t, Ctx ctx)` at **:9921**, the row loop at **:10377** (`hRuleInside = ruledTable && (t.ruled || t.innerH)`, `szRuleInside = sideSz[4]`) and **:10853**, which is where the per-cell `w:pBdr` would be emitted on each cell's last paragraph and where `w:trHeight` is written (`TRHEIGHT` at :951, used at :1003, :5243, :11210).
* `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java` — `sideDrawn[4]` (`insideStroke(...)` at **:8485**) and `rowStroke[]` at **:8487**, the per-row separator stroke the "line shapes / zero-height paragraphs between rows" variant would need, since `insideH` is one weight for every row boundary and `rowStroke` is the per-row truth.

The "zero-height ruled paragraphs between rows, or line shapes" half of the `next:` line was never
built (no reason string in attempts 1–60 and no FINDING mentions a `v:line`/`w:pict`/line-shape or
inter-row-paragraph form). It is also the more dangerous half: a line shape is a `wp:anchor`
drawing, and `59_shape_anchor` is the check this arm already loses on two documents.

---

## 4. Recommended next attempt

There is no untried, Google-box-only lever left for the 26, so the recommendation is the one gap
that is a *measurement* gap rather than a construct gap: **attempt 45's two-part construct
(arm15's `insideH`→`w:pBdr` plus the un-shaved FOOTERGAP) was ever measured on one document out of
the 26 — `table-with-no-header-row` — and its blast radius on the other 25 is not in the record.**

**What to change (one sentence):** take the byte edit of attempt 45 — move each ruled table's
`w:tblBorders/w:insideH` to a `w:pBdr/w:bottom` on every cell's last paragraph in every row but the
last, and stop shaving the FOOTERGAP — and apply it to the other 25 group-A documents as a
`tablegap.py`-style byte edit, measuring both renderers, with no engine change.

**Predicted to move:** Google's `n_out` down by the 0.75 pt × Σ(rows−1) charge plus the table-top
term on the 25, and — because attempt 47 showed the charge is only 2–12 pt of a 13 pt median
displacement on this group, and because attempt 48's three cleans were all non-solo documents —
**0 to 2 of the 48 become clean**, at a measured LibreOffice cost of up to 10 checks and a
`59_shape_anchor` / `23_line_pitch` risk on `402_calendar_month_grid`, `purchase-order`,
`table-with-merged-cells` and `40_devanagari_shaping_font`. Expected value is negative; if the
measurement returns 0 cleans, the row should be closed rather than re-armed, and the effort moved
to group B (18 documents, the ramp class) where attempts 55 and 60 have just closed 5 documents.

---

## Open questions

* The insideH classification of the 48 is taken from the 28 Dec census of the built `.docx`, not
  re-derived here (the corpus `.docx` are not in the repository and I was asked not to build the
  engine). If any of the 26 has changed border state since 28 Dec, group A's count would move.
* `benchmarks/gverify/*.json` is not one engine: 211 of 244 records sit on `dc5072e4a11656a6`
  (27 Dec), 12 on `d18f7d0f42813e8d`, 8 on `a4814b5246bc0114`, 4 on `315bbe2480f682a8`, 3 on
  `3fd8de454c1d069e` and 6 on four older ids. The 48 solo records are therefore not all measured
  against today's bytes.
* `displacement.out_runs` is capped at 40 runs per document, so the "tallest out-run size" column
  in the §1 table describes the worst 40 recorded runs, not all `n_out`.
