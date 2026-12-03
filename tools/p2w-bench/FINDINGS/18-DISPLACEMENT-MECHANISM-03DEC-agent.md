# 18_displacement — the structural mechanism, the population, and the one change worth trying next

**Analysis only. Nothing in the clone was modified, built, deleted, committed or pushed.** Engine in the
tree: `e2e92d44fae74de4`. Store: `benchmarks/gverify/*.json`, 244 files, newest verdict 02–03 Dec 2026.

Everything below marked **[measured]** is a number I computed from the committed artefacts in this clone
(the 244 `gverify` JSONs, the 11 committed `.docx`, the 32 source PDFs under `benchmarks/corpus-extra/`,
`benchmarks/DISP-TABLE.csv`, `verify_google.py`). Everything marked **[quoted]** is a prior measurement
from `tools/p2w-bench/FINDINGS/` and I name the file. Where I could not check something I write
**not measured**.

---

## 0. The answer in nine lines

1. **The population is 122 of 244 documents**, not 21 and not 35. 114 pass, 8 were refused before
   scoring (`page_count_refused`). **[measured]**
2. `med_dy` is **not** what convicts a document and is **not** what distinguishes a failing document
   from a passing one: median `|med_dy|` is **2.7 pt** across the 122 failures, and the median
   `med_dy` of the *passing* 114 is **0.5 pt** — identical to the failing population's 0.5 pt. The
   verdict is a **count** verdict (runs beyond a per-run tolerance, per page). **[measured]**
3. The mechanism is not a number in the table model. It is the **layout model**: the engine writes
   every source line as its own paragraph, on a page with **zero margins**, carrying its vertical
   advance in `w:before`, with `w:line` set to a **hairline (0.5–0.65 pt) and `lineRule="exact"`**.
   Vertical position is therefore a **running sum with no absolute anchor**. Whatever Google charges
   for one paragraph's box instead of the declared one is charged again on the next, so the error
   **accrues once per line/row down the page**. **[measured]** — 100 % of paragraphs in 11/11 committed
   `.docx`; `w:pgMar top=0 bottom=0` in 11/11.
4. **62 of the 122 failures carry the accrual signature** (`RAMP`: worst_dy ≤ 11.7 pt, |med_dy| ≥ 0.2 ×
   worst_dy, one bad page). With the 19 `FLAT-TAIL` documents the accrual model is consistent with
   **81 of 122 (66 %)**. It cannot explain the other **41** (`SPIKE` 26, `MIXED` 10, `BLOCK` 5), which
   are block/section moves of 40–650 pt — a different fault. **[measured]**
5. **`18_displacement` is not one class.** A single engine change cannot clear it. That is the most
   useful negative result available and it is why 189 attempts have not landed a document: each one
   was aimed at a mechanism that governs at most two thirds of the population.
6. Of the five candidate mechanisms: **(c) the exact hairline line box is the carrier** (rank 1),
   **(b) the space-before inside the cell/paragraph is the delivery channel** (rank 2, and the only
   channel Google is measured to honour 1:1), **(a) declared row height / cell anchor / cell margins
   is refuted as a lever** (three independent measurements: `hRule`, ±2 tw on `w:trHeight`, and the
   absence of any `w:vAlign` in the tree). **(d) and (e) are excluded by the check's own code** — it
   scores the baseline (`roy`), so ascent cancels.
7. **The strongest specific form of the mechanism — "Google snaps the declared pitch to its 0.75 pt
   grid" — does not generalise.** Across the 139 table documents with a declared pitch, the predicted
   grid error correlates with `worst_dy` at **r = −0.068** and the failure rate is flat across error
   buckets (0.64 / 0.62 / 0.76). **[measured]** The document that falsifies it is
   **`legal-pleading-us-01`**.
8. **Recommended change:** put the whole pitch into `w:line` (`lineRule="exact"`) and leave `w:before`
   for genuine gaps only — the inverse of the deficit raise — scoped to tables whose rows sit on one
   exact repeated pitch (blast radius **9 documents**, measured by content hash). It should clear
   **7 named documents**, and it risks **2 named documents**, one of them currently **clean**.
9. Before landing it, one render settles the three competing laws for what Google charges for
   `w:line exact` (91–95 % of the ask, 21.5 %, or a flat 5–10 pt). That render has never been run and
   every fix in this class depends on it.

---

## 1. The population, exactly

Built from `benchmarks/gverify/*.json` — one file per document, 244 files.

| | count |
|:--|--:|
| documents in the store | 244 |
| `status: page_count_refused` (never scored) | 8 |
| scored | 236 |
| **fail `18_displacement`** | **122** |
| pass `18_displacement` | 114 |
| of the 122, `18_displacement` is the only failure | 21 |
| … with `59_shape_anchor` | 42 |
| … with `60_text_column_right_edge` | 36 |
| … with `27_text_off_page` | 18 |
| … with `26_text_overlap` | 22 |
| … with `44_header_footer` | 13 |
| … with `46_text_crossing_rule` | 6 |
| … with `23_line_pitch` | 6 |

The brief's figures (21 alone, 14 with 59, 8 with 60) are the *solo-and-pair* slice; the full census is
above and the per-document list is the appendix. `classpick.py --leverage` still reports 18 worth
**51.8** clean documents, which is a weight, not a count
(`FINDINGS/18-DISPLACEMENT-LEVERAGE-48-IS-A-WEIGHT-NOT-A-COUNT-29NOV.md`).

### 1.1 What the check actually scores (this is the frame for everything below)

From `tools/p2w-bench/verify_google.py`, lines 6060–6175:

    tolerance = clamp(0.35 * size, 1.5, 4.5) pt          per run, by that run's type size
    budget    = max(2, ceil(0.05 * n))                   per PAGE, n = runs on that page
    a page fails when  n_out > budget
                    or n_out == n                        (every run out: a block move)
                    or worst_here > 2.0                  (TAIL_FACTOR: one run > 2 x its tolerance)

and, critically, the dy population:

    ds  = [(g["roy"] - r["roy"], r["size"]) ...]      # roy = origin, projected into reading space
    dy18 = [g["roy"] - r["roy"] ...]                  # what med_dy / worst_dy report

**`roy` is the baseline, not the bbox top.** The check's own comment records the measurement that
settled this (27 Nov, engine `d28ca7516c3f9165`): `31_times_body_arial_headings` reads
**dy(origin) med +0.07 / max 0.96 pt** against **dy(bbox top) +2.70 pt**, the difference being
source Helvetica-Bold ascent 1.07 em against built LiberationSans-Bold 0.80 em.

Two consequences that shape the whole analysis:

* **`med_dy` is a report, never the verdict.** A document can fail with `med_dy = 0.0`
  (`416_many_tiny_pages` fails at −89.0, but `404_sudoku_grid` fails at −0.0 and
  `mutual-fund-statement` at 0.2), and a document can pass with `med_dy = 2.1`
  (`legal-lineno-table-04`, 42/47) or 2.0 (`checkbox-mixed-07`, 42/42). The failing population's
  `med_dy` distribution is **indistinguishable from the passing population's at the median**.
* **Candidates (d) and (e) are excluded by construction.** A baseline-vs-glyph-box offset and a
  substituted face's ascent/descent both cancel in `roy`. A fixer who "corrects the half-line offset"
  is correcting a number this check does not read. The check is right to do this; the cost is that
  every document that fails *because of* a face swap fails on a different check (53_embedded_faces
  co-fails on 2 of the 122, `53` is worth 1.6 clean documents).

### 1.2 The five shapes (my classification, from the JSON alone)

Rule, applied to every failing document: `ratio = |med_dy| / worst_dy`.
`BLOCK` = ratio ≥ 0.75 and |med_dy| ≥ 5 · `SPIKE` = worst_dy > 40 and ratio < 0.5 ·
`RAMP` = worst_dy ≤ 15 and ratio ≥ 0.2 · `FLAT-TAIL` = worst_dy ≤ 15 and ratio < 0.2 · `MIXED` = rest.

| shape | n | med_dy range | worst_dy range | bad pages (median) | what `med_dy` means |
|:--|--:|:--|:--|--:|:--|
| **RAMP** | **62** | −8.6 … +7.4 | 2.6 … 11.7 | 1 | the median of a one-sided ramp: `med_dy ≈ 0.4 × worst_dy` is the signature of an error that starts at 0 at the top of the page and grows |
| **FLAT-TAIL** | **19** | −0.5 … +1.6 | 2.9 … 14.2 | 1 | median clean, a handful of runs out: the page as a whole is placed right and specific cells/lines are not |
| **MIXED** | 10 | −12.3 … +37.6 | 16.1 … 61.1 | 1 | a large block plus a larger tail: two faults on one page |
| **SPIKE** | 26 | −69.2 … +33.7 | 41.2 … 650.5 | 2 | one section (an equation, a stamp, a page) placed far away; the median is elsewhere on the page and reads near zero |
| **BLOCK** | 5 | −89.0 … −6.5 | 6.5 … 89.1 | 2 | the whole page moved: `med_dy ≈ worst_dy`, and `n_out == n` |

Median `ratio` across all 122 is **0.40**, which is what a one-sided ramp predicts and a constant
offset does not. Sign is **not** uniform: **72 positive, 49 negative, 1 zero** [measured] — so the
older law in `FINDINGS/18-DISPLACEMENT-IS-ONE-UNIT-AND-ALWAYS-POSITIVE-25NOV.md` no longer holds on
the current store. Drift runs both ways, which is consistent with a per-event error whose sign depends
on the local construct (raised cell vs short cell), not with one systematic bias.

### 1.3 The page report, where the store carries it

22 of the 244 JSONs carry the instrumented `pages` array (n_out, budget, every_run_out). It is the only
place the store says *how far* a page is from its budget, and it separates two documents that read
identically from outside:

| document | page | runs | n_out | budget | every run out | worst pt |
|:--|--:|--:|--:|--:|:--|--:|
| `bus-timetable-station-left-times-right` | 1 | 177 | **155** | 9 | no | 5.87 |
| `68_journal_wide_table_spanning` | 1 | 74 | **61** | 4 | no | 35.50 |
| `legal-indian-court-03` | 2 | 47 | **47** | 3 | **yes** | 41.21 |
| `legal-pleading-us-02` | 2 | 33 | **33** | 2 | **yes** | 75.33 |
| `eq-matrix-05` | 1 | 123 | 82 | 7 | no | 301.98 |
| `checkbox-ticked-06` | 1 | 43 | 10 | 3 | no | 6.57 |
| `script-mixed-indian-07` | 1 | 26 | 19 | 2 | no | 6.14 |

`bus-timetable` is a near-uniform page: 155 of 177 runs out, worst 5.9 pt. `legal-indian-court-03` is a
**page moved as a block**: 47 of 47 runs out, worst 41.2 pt. These are not the same fault and no single
engine change reaches both.

---

## 2. What the documents have in common, structurally (measured from the committed `.docx`)

11 `.docx` are committed in this clone (`benchmarks/gverify-stage/`, 4; `tools/p2w-bench/PROBE-03DEC/`,
7). Six fail `18_displacement`, five pass — a paired sample, though a small one. Unzipping and reading
`word/document.xml` (`python3 -m zipfile -e` plus lxml) gives:

| document | 18 | med_dy | worst_dy | paras | `lineRule` | `w:line` (tw) min/med/max | `w:before` med | `w:after` ≠ 0 | `w:pgMar` top/bottom | `trHeight` rule | `vAlign` |
|:--|:--|--:|--:|--:|:--|:--|--:|--:|:--|:--|:--|
| `301_lab_report_panel` | **F** | 1.6 | 8.8 | 85 | exact ×85 | 1 / 11 / 108 | 201 | 0 | 0 / 0 | atLeast ×70 | none |
| `80_gstin_pan_cin_ifsc_table` | **F** | −12.3 | 24.6 | 96 | exact ×96 | 1 / 12 / 184 | 160 | 0 | 0 / 0 | atLeast ×75 | none |
| `marksheet-subject-left-marks-right` | **F** | −3.2 | 4.8 | 95 | exact ×95 | 1 / 11 / 140 | 214 | 0 | 0 / 0 | atLeast ×80 | none |
| `payslip-label-left-amount-right` | **F** | −0.4 | 3.0 | 95 | exact ×95 | 1 / 11 / 71 | 242 | 0 | 0 / 0 | atLeast ×84 | none |
| `340_bill_of_lading` | **F** | −4.2 | 5.6 | 36 | exact ×36 | 8 / 10 / 239 | 192 | 0 | 0 / 0 | atLeast ×15 | none |
| `383_api_docs_page` | **F** | 2.3 | 5.4 | 63 | exact ×63 | 1 / 10 / 140 | 270 | 0 | 0 / 0 | atLeast ×39 | none |
| `302_radiology_report` | P | −0.7 | 2.0 | 38 | exact ×38 | 1 / 12 / 60 | 228 | 0 | 0 / 0 | atLeast ×16 | none |
| `313_power_of_attorney` | P | 1.2 | 2.2 | 30 | exact ×30 | 13 / 13 / 13 | 407 | 0 | 0 / 0 | — (no table) | — |
| `316_contract_with_schedules` | P | 0.7 | 2.6 | 43 | exact ×43 | 11 / 13 / 51 | 267 | 0 | 0 / 0 | atLeast ×15 | none |
| `321_auditors_report` | P | 0.7 | 1.3 | 34 | exact ×34 | 13 / 13 / 13 | 267 | 0 | 0 / 0 | — (no table) | — |
| `370_offer_letter` | P | 0.5 | 2.9 | 38 | exact ×38 | 10 / 13 / 213 | 289 | 0 | 0 / 0 | atLeast ×17 | none |

Four structural facts hold on **11 of 11**, failing and passing alike:

1. **`w:lineRule="exact"` on 100 % of paragraphs**, with `w:line` a **hairline**: median 10–13 twips =
   0.5–0.65 pt against type of 7–10 pt (sz 14–20). The line box is **1/20th of a line**. The whole
   advance lives in `w:before` (median 160–407 tw = 8–20 pt), which is what makes
   `before + line` come out at ≈ 1.3–2.0 × the type size — a plausible single spacing.
2. **`w:after="0"` everywhere** — 0 non-zero `w:after` in all 11 documents. Any theory of this class
   built on `w:after` (including the "cell-raise written as `w:after`" described in the brief) is
   describing a tree that is **not** the committed one. The raise in this tree is written into
   `w:before` (`DocxWriter.java:7010`, the DEFICIT RAISE).
3. **`w:pgMar top="0" bottom="0"`** on an A4 page (`w:pgSz h=16838` tw = 841.9 pt). Nothing is placed
   absolutely: the first line's `w:before` is the page top, and every line below it is the running sum
   of the `w:before`s above. **The layout is relative.** That is the mechanism, stated structurally.
4. **One paragraph per source line.** `313_power_of_attorney`: 30 paragraphs for 30 lines, median 61
   characters, 0 multi-run paragraphs. `321_auditors_report`: 34/34, median 34 chars. So the running
   sum has **one term per line of the original page** — typically 30–180 terms per page, and up to 1500
   matched runs (`324_loan_amortisation_schedule`).
5. **Table rows are `w:trHeight hRule="atLeast"` and carry no `w:vAlign`** in any of the 11. There is no
   cell vertical anchor in this writer's output at all.

And one thing that does **not** separate the two groups: the hairline box is present in **67–100 % of
table-cell paragraphs in every document**, passing or failing (`313`/`321` have no tables). **The
construct is necessary and not sufficient** — which is exactly what the Google measurements of the
cell-box rewrite already said (0 clean of 6 solo-18 documents,
`FINDINGS/18-displacement-CELLBOX-HALF-ROW-REFUTED-ON-THE-SOLO-18-SET-6DOCS-12GOOGLE-RENDERS-03DEC-fixer.md`).

---

## 3. The candidate mechanisms, ranked, with the evidence for each

### Rank 1 — (c) the exact hairline line box, accruing once per line/row because placement is a running sum

**Claim.** The engine declares each vertical advance as `w:before = advance − box` plus
`w:line = box` where `box` is 0.5–0.65 pt. OOXML says a reader advances by `before + line`. Google
charges the paragraph's box at a price derived from the **face and size**, not from the 0.6 pt
declaration, and then charges `before` on top of it. The difference between the declared and the
charged box is a **per-paragraph** error; because the layout is a running sum over zero margins
(§2.3–2.4), it is **added again on every line below**, and the page's error grows linearly with
distance from the top.

**Evidence for.**

* **[measured]** The construct is universal: 100 % of paragraphs, 11/11 documents, `w:line` median
  0.5–0.65 pt, `w:after` always 0, margins 0.
* **[quoted]** The measured per-event error, from Google renders:
  `bus-timetable` +0.158 pt/row over 33 rows (16.40 declared, 16.558 laid — dy 0.12 pt at the top of
  the page, 5.81 pt at the foot) [05:12 03 Dec]; `341_shipping_manifest` 13.00 → 13.50 (+0.50/row,
  24 rows) and `320_balance_sheet_statutory` 14.00 → 15.00 (+1.00/row, 15 rows) [01 Dec];
  `403_crossword_puzzle` 11.00 → 11.25 (+0.25/row).
* **[quoted]** The same finding fits a straight line to the per-run dy: `320` = `+10.32 + 0.02899 y`,
  `341` = `+4.38 + 0.03597 y`, `403` = `−8.44 − 0.02703 y` — three of four are a **slope**, not an
  offset. A slope is what accrual produces and what a block move does not.
* **[measured]** `med_dy / worst_dy` median = **0.40** across the 122 — the median of a one-sided ramp.
* **[measured]** 62 of the 122 have the ramp signature and 50 of those 62 are table documents.

**Evidence against (the honest part).**

* **[measured]** The accrual **rate is not one number**: 0.158, 0.25, 0.50, 1.00 pt per event across
  four measured documents. No closed form I can fit explains all four, and the two models that would
  predict a rate — Google flooring the box at `0.069 em`, or snapping the pitch to a 0.75 pt ladder —
  both fail: see §4.1 and §4.2.
* The sign is not uniform (72 + / 49 −), so it is not one systematic bias.

### Rank 2 — (b) paragraph space-before inside table cells (the DEFICIT RAISE)

**Claim.** `DocxWriter.java:7010` fills a short cell to its row by moving the whole row into
`w:before` and leaving a hairline in `w:line`:

    deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw
    if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
            && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
        cellBeforeTw = rowHeightTw - cellBoxTw;
    }

For a single-line cell the box is 0.6 pt, so `before ≈ 328, line = 12` on a 340-twip row. Google places
the baseline **from the box**, so the text lands at the foot of the row, ~3.4 pt low, one row's worth of
`before` spent where Google does not spend it
(`FINDINGS/18-DISPLACEMENT-SINGLE-LINE-CELL-BOX-FOOT-02DEC-relay.md`).

**Evidence for.** `w:before` is the only channel measured to be honoured **1:1** by Google
(`FINDINGS/18_displacement-WBEFORE-IS-1TO1-GOOGLE-1005-agentA.md`, cited in the writer's own comment
at `DocxWriter.java:6985`). The half-row rewrite of the same site took `74_balance_sheet_indented_subitems`
from 41/42 to **42/42 in Google** (med 1.5 → 1.0, worst 4.6 → 2.5) — the only document this class has
ever cleared in Google with a box change alone.

**Evidence against.** **[quoted]** On the six solo-18 documents the same construct was **inert**: 0
clean, 1 lost a check (`eway-bill` 41/42 → 40/42). Its blast radius is **67 of 214 documents** by
content hash, and the whole-corpus gate refused it with **15 LibreOffice regressions, three from 0.00**
and `68_journal` share@5 5.29 → 9.60. So the channel is real and the *scope* is wrong: the raise is
already the right idea applied at the wrong place — to cells only, when every line in the document is
written the same way.

### Rank 3 — (a) table row height / cell vertical anchor / cell margins

**Claim under test.** The rows are declared at the source pitch, Google lays a different height, and the
error per row accumulates.

**Refuted as a lever, three ways, all measured:**

1. **`hRule` is inert.** A patched engine (`atLeast` → `exact`) changed only the `w:hRule` attributes
   and Google laid the identical rows (`FINDINGS/18-displacement-RULED-ROW-PITCH-IS-GOOGLE-ONLY-27NOV-fixer.md`;
   re-measured 01 Dec: "`atLeast` and `exact` lay the identical row").
2. **`w:trHeight` is inert.** Declaring every pitch-bound row **2 tw short** moved `bus-timetable`'s
   `w:trHeight` 328 → 326 and its cell box 317+11 → 315+11, and Google produced med_dy 4.1 / worst 5.8
   against 4.2 / 5.9 — **0.01 pt of change for 3.3 pt of removed table height**
   (`FINDINGS/18-displacement-TWO-LEVERS-REFUTED-...-03DEC-fixer.md`). The same finding measures that
   Google lays 331 tw for a 328 declaration **regardless of the declaration**.
3. **There is no cell anchor to change.** `w:vAlign` is absent from 11/11 documents [measured], and
   cell margins are not the carrier: the deficit raise already spends the row in `w:before`.

**What survives from (a):** the row *pitch* is where the accrual is counted, but the lever is the box,
not the declaration. This is the single most important correction the record has cost the most runs to
learn.

### Rank 4 — (d) a systematic half-line offset from baseline-vs-top-of-glyph-box conversion

**Refuted by the check's own arithmetic, not by measurement.** `verify_google.py:6160` builds `ds` and
`dy18` from `roy` (origin). A baseline-vs-bbox-top offset is a property of the two faces' ascents and
**cancels between source and render** the moment both sides are measured at the origin. The comment at
`:6120–6132` records the measurement that caused the change (27 Nov): `31_times` reads **+0.07 pt at
the origin** and **+2.70 pt at the bbox top**. Any fix aimed at (d) moves a number this check does not
score, and would show as "no effect" in Google — which is precisely the shape of several failed
attempts in `FINDINGS/`.

### Rank 5 — (e) font ascent/descent mismatch in the substituted face

**Refuted for the same reason** (`roy`), and independently by the control: `mobile-bill` — same face on
both sides — is unchanged and passes, while `31_times` (Helvetica-Bold 1.07 em → LiberationSans-Bold
0.80 em) differs by 2.70 pt at the bbox top and 0.07 pt at the origin. Face substitution is a real
defect; it is `53_embedded_faces`' question (worth 1.6 clean documents) and 2 of the 122 carry it. It
is **not** this class.

---

## 4. The two negative results that matter most

### 4.1 "Google snaps the declared pitch to a 0.75 pt grid" is a per-document law, not a class law

The strongest specific version of rank 1 in the record is: `laid = 0.75 × round(d / 0.75) + 0.75`
(`FINDINGS/18-DISPLACEMENT-LEVERAGE-48-...-29NOV.md`), which reproduces 13.00 → 13.50 and 14.00 → 15.00
exactly. It predicts a per-row error of `0.375 … 1.5 pt`, **always positive**, for any pitch.

I tested it on the whole store, joining `benchmarks/DISP-TABLE.csv` (declared row pitch for 139 table
documents) to `gverify`:

| predicted error per row (bucket) | documents | fail 18 |
|:--|--:|--:|
| 0.3 – 0.6 pt | 28 | 64 % |
| 0.6 – 0.9 pt | 69 | 62 % |
| 0.9 – 1.6 pt | 42 | 76 % |

Pearson correlation between the predicted per-row error and the actual `worst_dy`: **r = −0.068**
(n = 139). The model has **no discriminating power**. It is a true statement about a row on some
documents and a false statement about the class. Landing a fix derived from it is what produced
`58 better / 9 worse` and a refused gate on 30 Nov.

### 4.2 The falsifying document: `legal-pleading-us-01`

**`legal-pleading-us-01`** — 2 pages, **no table**, no rules, uniform **24.00 pt** leading over 54 lines
(measured with PyMuPDF on `benchmarks/corpus-extra/legal-pleading-us-01.pdf`), 112 runs matched,
`med_dy 2.0`, `worst_dy 5.4`, one bad page, fails `18_displacement` alone.

24.00 pt is exactly **32 × 0.75**: its pitch is *already on the grid the law claims Google snaps to*.
Under the grid-snap mechanism its drift should be zero. It is not — it ramps to 5.4 pt. That single
document falsifies the grid-snap form of the mechanism, and it does so without any table, which also
kills the "table row pitch" framing: **the accrual happens in ordinary body text at uniform leading.**
Any engine change scoped to tables cannot reach this document, and it is one of the 122.

### 4.3 The `0.069 em` floor model also fails

If Google floored the hairline box at `0.069 em`, the per-line error would be `0.069 × size − w:line`,
i.e. ≤ 0.20 pt per line at 8–10 pt type with a 0.55–0.65 pt declared line. Predicted total on
`301_lab_report_panel` (85 paragraphs, size 8, line 0.55 pt): **0.17 pt**. Actual `worst_dy`: **8.8 pt**.
**[measured]** So the price Google charges for the box is not a simple em fraction of the type size
either. This is the same gap the record calls "three laws, one authority"
(`FINDINGS/W-LINE-EXACT-THREE-LAWS-RECONCILED-25NOV.md`): 91–95 % of the ask, 21.5 % of the ask, or a
flat 5–10 pt — and **the render that separates them has never been run**.

---

## 5. Per-document explanation of `med_dy`

The appendix carries all 122. The rule that explains each one follows from §1.2:

* **RAMP (62).** `med_dy` is the median of a ramp that starts near 0 at the top of the page and reaches
  `worst_dy` at the foot, so `med_dy ≈ 0.4 × worst_dy` with the sign of the accrual. Read it as "the
  page is tilted": the document-level median is a *position on the ramp*, not a page offset.
  Example: `bus-timetable` med 4.2 / worst 5.9 — 0.12 pt at the page top, 5.81 pt at the table foot.
* **FLAT-TAIL (19).** `med_dy ≈ 0` is correct and not a measurement failure: most of the page is placed
  right and 3–10 runs in specific cells are not. Example: `payslip-label-left-amount-right` med −0.4 /
  worst 3.0 — 3 deficit-raised cells out of 84 in-table paragraphs [measured from its `.docx`].
* **MIXED (10).** Two faults: a block offset (which sets `med_dy`) plus a tail. `80_gstin_pan_cin_ifsc_table`
  med −12.3 / worst 24.6 with 20 deficit-raised cells of 75.
* **SPIKE (26).** `med_dy` is small **because the displaced thing is a minority of the page's runs** — an
  equation object, a stamp, a section. `eq-matrix-05`: 82 of 123 runs out, worst 302 pt, med 5.6.
  These are not vertical-layout errors and no change to line/row boxes will move them.
* **BLOCK (5).** `med_dy ≈ worst_dy` and `n_out == n`: a page or a table block was placed at the wrong
  y. `legal-indian-court-03` page 2: 47/47 runs out, worst 41.2.

**So: `med_dy` is structural for 81 documents (RAMP + FLAT-TAIL), and for 41 it is a statistic of a
different fault.** A negative result is worth stating plainly: for those 41, `med_dy` differs per
document with **no common cause** in the vertical line box — the common cause is elsewhere (equation
object placement, page-break/page-top handling, table splitting), and 18_displacement is only the
check that happens to notice.

---

## 6. The recommended engine change

### 6.1 The change

**Put the whole pitch in the box: emit `w:line = the advance, w:lineRule="exact"`, and reserve
`w:before` for genuine inter-block gaps only.** This is the exact inverse of the deficit raise at
`DocxWriter.java:7010` (and of the hairline that `spacing()` writes at `DocxWriter.java:155`), applied
at the row loop, scoped by the predicate the 30 Nov patch already wrote and measured:

    unruled table  &&  exact row edges  &&  rows >= 8  &&  every row on one pitch (spread <= 0.05 pt)
    &&  pitch off Google's 15-twip ladder by 1..5 or 10..14 tw

with the carried error budgeted to ±7 tw (half a rung) so that no table changes its own total height
by more than 7 tw and no page budget can move
(`PATCHES/UNRULED-SNAP-PER-TABLE-30NOV.patch`, blast radius measured at 9 documents by content hash).

**Why this and not the alternatives:**

* It attacks the accrual **at its source**. Every measurement in the record agrees that Google charges
  the box and honours `w:before` 1:1; if the box *is* the pitch there is nothing left for Google to
  price differently, and the per-line error goes to zero instead of being moved.
* It is **not** `-Dp2w.lineRule=auto`. Auto writes a **fixed** 240 tw (12 pt) box with
  `lineRule="auto"` regardless of the pitch, which is why it lost on large type (`31_times` med 2.6 →
  3.3, worst 3.5 → 8.7) — it is a *wrong constant*, not the wrong idea.
* It is **not** the cell-box half-row. Half the row is still a guess; the pitch is not.
* It is **not** a declaration change. `w:trHeight` and `hRule` are measured inert, twice.

### 6.2 What it should clear

The 9 documents the scoped predicate reaches, of which **7 currently fail 18_displacement**:

| document | now | med_dy / worst_dy | predicted |
|:--|:--|:--|:--|
| `bus-timetable-station-left-times-right` | 41/42 | 4.2 / 5.9 | **clears** (proxy measured 11.40 → 0.27 for the same pitch snap) |
| `333_datasheet_spec_tables` | 44/47 | 6.7 / 9.6 | 18 clears; still fails 59, 66 |
| `price-list-right-aligned-amounts` | 40/42 | 4.3 / 8.1 | 18 clears; still fails 53 |
| `351_omr_answer_sheet` | 40/42 | 3.7 / 5.6 | 18 clears; still fails 59 |
| `42_table_coloured_header_alternating_rows` | 40/42 | 2.1 / 4.1 | 18 clears; still fails 59 |
| `22_invoice_four_columns_txtpos` | 40/42 | −1.1 / 5.2 | **risky** — see below |
| `03_stamp_vertical_90deg` | 37/44 | 1.6 / 5.2 | 18 may clear; 04/13/35/59/62/63 keep it red |

Net clean documents from this change alone: **at most 1** (`bus-timetable`), the rest are documents
with a second failure. That is the honest yield, and it is why the class cannot be closed one document
at a time.

### 6.3 What it risks

| document | why | evidence |
|:--|:--|:--|
| **`16_right_aligned_amounts_txtpos`** | **currently CLEAN (42/42)** and the predicate fires on it — a change here can only lose a document | [measured] 42/42, med −0.1, worst 3.0; [quoted] it is one of the 9 |
| **`22_invoice_four_columns_txtpos`** | already fails `46_text_crossing_rule`; a taller box pushes text across a rule | [measured] 40/42 |
| `68_journal_wide_table_spanning` | the 30 Nov snap took its share@5 5.29 → 12.09; its pitch is mixed so the predicate should not fire — **verify, do not assume** | [quoted] |
| `marksheet-subject-left-marks-right`, `370_offer_letter` | 2.15 → 8.69 and 7.63 → 8.58 under the 30 Nov snap; `370` currently **passes 18** (worst 2.9) | [quoted] + [measured] |
| `salary-slip-corporate`, `76_devanagari_table`, `600_reviewed_invoice_with_annotations`, `gst-invoice-3line-items` | the rest of the 30 Nov share@5 regression list; all four fail 18 today | [quoted] + [measured] |
| the 6 co-failing `46_text_crossing_rule` documents (`22_invoice_four_columns_txtpos`, `405_sheet_music_lyrics`, `eq-inline-01`, `eq-mixed-06`, `marksheet-subject-left-marks-right`, `payslip-label-left-amount-right`) | any downward box change crosses a rule | [measured] |
| the 6 co-failing `23_line_pitch` documents (`80_gstin_pan_cin_ifsc_table`, `373_leave_application_form`, `404_sudoku_grid`, `64_newspaper_uneven_columns_ad_boxes`, `eq-fraction-03`, `eq-matrix-05`) | where `advance < box` the new construct needs a negative `before`; it must clamp, and clamping is a silent pitch change | [measured] |

### 6.4 The one render that must come first

Every number above rests on a law the record has never settled: **what does Google charge for
`w:line` with `lineRule="exact"`?** Three answers stand in the tree — 91–95 % of the ask, 21.5 % of the
ask, and a flat 5–10 pt — and they differ by 4× on the same construct
(`FINDINGS/W-LINE-EXACT-THREE-LAWS-RECONCILED-25NOV.md`). Under the 91–95 % law this change lands the
row where the PDF has it. Under the 21.5 % law it overspends fourfold and would be a disaster.

The separating experiment is cheap and has never been run: **one Google round-trip on a two-paragraph
`.docx`, one `w:line` exact at 14.4 pt and one at 144 pt, both on an `sz=2` empty paragraph.** It
predicts 13.1 / 137.0 pt (law 1), 3.1 / 31.0 pt (law 2), or the same number twice (law 3). Run that
before the patch, and the patch's sign is known in advance instead of after 214 conversions.

---

## 7. What I could not do, stated plainly

* **The 122 source PDFs are not in this clone.** Only 32 PDFs exist (`benchmarks/corpus-extra/`,
  `benchmarks/realworld/`), of which 17 are in the population — and they are the equation/script/form
  documents, i.e. the `SPIKE` stratum. The 62 `RAMP` documents' source PDFs are **not present**, so
  their source pitch could not be measured here; the pitch numbers I quote for them come from prior
  findings, not from my own reading.
* **No Google round-trip from this analysis.** The renders are the pod's, not mine; every Google number
  above is either in `benchmarks/gverify/*.json` or quoted from a `FINDINGS/` file that names its
  document and its engine.
* **The `.docx` sample is 11 documents** (6 fail / 5 pass). It is enough to establish that the
  hairline-exact construct is universal and that `w:after` is never used; it is **not** enough to
  separate fail from pass on any finer structural feature, and I did not claim it does.
* **`benchmarks/DISP-TABLE.csv` disagrees with `gverify` on 40 of 213 documents** (its `google_fail_18`
  column is older). I used `gverify` as the store of record and DISP-TABLE only for the declared-pitch
  and table-row columns, which are structural rather than verdicts.

---

## Appendix — all 122 documents failing `18_displacement`

Sorted by `worst_dy`. `ratio` = |med_dy| / worst_dy. Shape rule as in §1.2. `bad` = number of failing
pages. "others" = the other checks this document fails.

| document | score | med_dy | worst_dy | ratio | bad | shape | others |
|:--|:--|--:|--:|--:|--:|:--|:--|
| `very-long-single-column-table` | 43/47 | -3.0 | 650.5 | 0.00 | 3 | SPIKE | 04_chars_missing, 27_text_off_page, 44_header_footer |
| `table-across-page-break-repeated-header` | 42/47 | -38.4 | 399.6 | 0.10 | 2 | SPIKE | 04_chars_missing, 27_text_off_page, 44_header_footer, 60_text_column_right_edge |
| `bank-statement-5-pages` | 42/47 | -54.1 | 350.0 | 0.15 | 5 | SPIKE | 25_invisible_text, 27_text_off_page, 44_header_footer, 59_shape_anchor |
| `eq-mixed-06` | 30/42 | 3.1 | 309.2 | 0.01 | 1 | SPIKE | 04_chars_missing, 05_chars_extra, 17_matched_runs, 26_text_overlap, 34c_span_weight_match, 37_super_subscript, 43_within_10pt_x, 45_char_accuracy, 46_text_crossing_rule, 47_margins, 60_text_column_right_edge |
| `eq-matrix-05` | 30/42 | 5.6 | 302.0 | 0.02 | 1 | SPIKE | 04_chars_missing, 05_chars_extra, 17_matched_runs, 23_line_pitch, 26_text_overlap, 34c_span_weight_match, 38_list_markers, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge |
| `script-tamil-01` | 36/47 | 9.3 | 288.9 | 0.03 | 1 | SPIKE | 04_chars_missing, 05_chars_extra, 17_matched_runs, 26_text_overlap, 38_list_markers, 43_within_10pt_x, 47_margins, 53_embedded_faces, 59_shape_anchor, 60_text_column_right_edge |
| `324_loan_amortisation_schedule` | 44/47 | -2.7 | 275.2 | 0.01 | 7 | SPIKE | 27_text_off_page, 59_shape_anchor |
| `601_fillable_admission_form` | 37/42 | 25.9 | 238.3 | 0.11 | 1 | SPIKE | 04_chars_missing, 51_field_values, 53_embedded_faces, 59_shape_anchor |
| `one-page-rotated-180-degrees` | 40/47 | -1.1 | 201.2 | 0.01 | 1 | SPIKE | 04_chars_missing, 27_text_off_page, 43_within_10pt_x, 60_text_column_right_edge, 62_table_columns, 63_table_rows |
| `gst-invoice-multipage-item-table` | 42/47 | -52.2 | 164.6 | 0.32 | 3 | SPIKE | 25_invisible_text, 26_text_overlap, 27_text_off_page, 44_header_footer |
| `form16-part-b` | 44/47 | -0.7 | 160.0 | 0.00 | 1 | SPIKE | 04_chars_missing, 27_text_off_page |
| `balance-sheet-and-profit-loss` | 45/47 | -15.9 | 160.0 | 0.10 | 2 | SPIKE | 27_text_off_page |
| `602_bookmarked_annual_report` | 38/42 | -69.2 | 144.1 | 0.48 | 2 | SPIKE | 04_chars_missing, 27_text_off_page, 52_outline |
| `checkbox-acroform-08` | 38/42 | 33.7 | 124.2 | 0.27 | 1 | SPIKE | 47_margins, 51_field_values, 59_shape_anchor |
| `mutual-fund-statement` | 42/47 | 0.2 | 123.0 | 0.00 | 2 | SPIKE | 25_invisible_text, 27_text_off_page, 59_shape_anchor, 66_table_cell_width |
| `bank-statement-horizontal-rules-only` | 40/42 | 9.3 | 107.3 | 0.09 | 1 | SPIKE | 45_char_accuracy |
| `416_many_tiny_pages` | 40/42 | -89.0 | 89.1 | 1.00 | 299 | BLOCK | 27_text_off_page |
| `330_cad_drawing_sheet` | 43/47 | -30.9 | 82.6 | 0.37 | 1 | SPIKE | 04_chars_missing, 45_char_accuracy, 47_margins |
| `eq-display-02` | 32/42 | 1.7 | 78.2 | 0.02 | 1 | SPIKE | 04_chars_missing, 17_matched_runs, 26_text_overlap, 34c_span_weight_match, 37_super_subscript, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge |
| `legal-pleading-us-02` | 38/42 | 0.9 | 75.3 | 0.01 | 2 | SPIKE | 04_chars_missing, 27_text_off_page, 45_char_accuracy |
| `57_centred_title_page_left_body_pages` | 39/42 | -34.0 | 69.4 | 0.49 | 1 | SPIKE | 27_text_off_page, 44_header_footer |
| `table-inside-two-column-page` | 46/47 | 8.0 | 69.2 | 0.12 | 1 | SPIKE | — |
| `eq-fraction-03` | 33/42 | 2.3 | 65.1 | 0.04 | 1 | SPIKE | 17_matched_runs, 23_line_pitch, 26_text_overlap, 34c_span_weight_match, 37_super_subscript, 43_within_10pt_x, 47_margins, 60_text_column_right_edge |
| `600_reviewed_invoice_with_annotations` | 38/44 | 37.6 | 61.1 | 0.62 | 1 | MIXED | 05_chars_extra, 32_stroke_lines, 50_annotation_text, 59_shape_anchor, 62_table_columns |
| `412_page_labels_roman` | 40/42 | -61.0 | 61.1 | 1.00 | 4 | BLOCK | 27_text_off_page |
| `417_rotate180_and_mirrored` | 38/42 | 0.3 | 60.9 | 0.00 | 1 | SPIKE | 04_chars_missing, 17_matched_runs, 27_text_off_page |
| `academic-paper-ieee-2col-abstract` | 39/47 | -58.4 | 60.0 | 0.97 | 1 | BLOCK | 04_chars_missing, 17_matched_runs, 27_text_off_page, 44_header_footer, 45_char_accuracy, 47_margins, 60_text_column_right_edge |
| `64_newspaper_uneven_columns_ad_boxes` | 39/42 | -23.7 | 58.6 | 0.40 | 1 | SPIKE | 23_line_pitch, 26_text_overlap |
| `58_header_rule_footer_rule` | 38/42 | 0.1 | 47.2 | 0.00 | 1 | SPIKE | 04_chars_missing, 27_text_off_page, 44_header_footer |
| `legal-indian-court-03` | 39/42 | 0.8 | 41.2 | 0.02 | 2 | SPIKE | 27_text_off_page, 44_header_footer |
| `68_journal_wide_table_spanning` | 40/42 | -32.6 | 35.5 | 0.92 | 1 | BLOCK | 59_shape_anchor |
| `77_arabic_rtl_document` | 40/47 | 11.1 | 34.3 | 0.32 | 1 | MIXED | 17_matched_runs, 26_text_overlap, 43_within_10pt_x, 47_margins, 59_shape_anchor, 60_text_column_right_edge |
| `360_restaurant_menu` | 39/42 | -4.1 | 29.1 | 0.14 | 1 | MIXED | 43_within_10pt_x, 47_margins |
| `newsletter-3col-header-footer` | 39/42 | 1.2 | 26.5 | 0.05 | 1 | MIXED | 26_text_overlap, 59_shape_anchor |
| `71_invoice_space_aligned_no_rules` | 41/42 | 2.9 | 26.3 | 0.11 | 1 | MIXED | — |
| `80_gstin_pan_cin_ifsc_table` | 35/42 | -12.3 | 24.6 | 0.50 | 1 | MIXED | 04_chars_missing, 17_matched_runs, 23_line_pitch, 44_header_footer, 45_char_accuracy, 59_shape_anchor |
| `341_shipping_manifest` | 46/47 | 2.4 | 21.4 | 0.11 | 1 | MIXED | — |
| `323_credit_card_statement` | 40/47 | 4.4 | 16.7 | 0.26 | 1 | MIXED | 04_chars_missing, 13_text_colours, 17_matched_runs, 45_char_accuracy, 60_text_column_right_edge, 66_table_cell_width |
| `320_balance_sheet_statutory` | 46/47 | 7.2 | 16.2 | 0.44 | 1 | MIXED | — |
| `322_mutual_fund_factsheet` | 39/47 | 3.9 | 16.1 | 0.24 | 1 | MIXED | 04_chars_missing, 13_text_colours, 17_matched_runs, 26_text_overlap, 44_header_footer, 45_char_accuracy, 60_text_column_right_edge |
| `25_signature_block_underscores_txtpos` | 38/42 | 0.2 | 14.2 | 0.01 | 1 | FLAT-TAIL | 04_chars_missing, 45_char_accuracy, 60_text_column_right_edge |
| `13_stamp_non_english` | 35/42 | -8.6 | 11.7 | 0.74 | 1 | RAMP | 04_chars_missing, 13_text_colours, 17_matched_runs, 35_rotation, 45_char_accuracy, 59_shape_anchor |
| `373_leave_application_form` | 43/47 | -8.4 | 11.3 | 0.74 | 1 | RAMP | 23_line_pitch, 59_shape_anchor, 60_text_column_right_edge |
| `374_org_chart` | 39/42 | 0.1 | 11.0 | 0.01 | 1 | FLAT-TAIL | 26_text_overlap, 59_shape_anchor |
| `403_crossword_puzzle` | 41/42 | -7.7 | 10.6 | 0.73 | 1 | RAMP | — |
| `76_devanagari_table` | 44/47 | 7.4 | 10.2 | 0.73 | 1 | RAMP | 34a_span_size_match, 47_margins |
| `56_table_indented_from_margin` | 40/42 | -7.0 | 9.9 | 0.71 | 1 | RAMP | 59_shape_anchor |
| `eq-inline-01` | 31/42 | 2.6 | 9.7 | 0.27 | 1 | RAMP | 04_chars_missing, 05_chars_extra, 17_matched_runs, 26_text_overlap, 34c_span_weight_match, 37_super_subscript, 43_within_10pt_x, 46_text_crossing_rule, 47_margins, 60_text_column_right_edge |
| `333_datasheet_spec_tables` | 44/47 | 6.7 | 9.6 | 0.70 | 1 | RAMP | 59_shape_anchor, 66_table_cell_width |
| `boq-horizontal-rules-only` | 40/42 | 4.4 | 8.9 | 0.49 | 1 | RAMP | 45_char_accuracy |
| `404_sudoku_grid` | 43/47 | -0.0 | 8.9 | 0.00 | 1 | FLAT-TAIL | 23_line_pitch, 47_margins, 59_shape_anchor |
| `406_passport_mrz_page` | 38/42 | -5.9 | 8.9 | 0.66 | 1 | RAMP | 26_text_overlap, 59_shape_anchor, 60_text_column_right_edge |
| `price-list-2col-dense-right-aligned` | 41/42 | 5.8 | 8.8 | 0.66 | 1 | RAMP | — |
| `301_lab_report_panel` | 45/47 | 1.6 | 8.8 | 0.18 | 1 | FLAT-TAIL | 60_text_column_right_edge |
| `price-list-right-aligned-amounts` | 40/42 | 4.3 | 8.1 | 0.53 | 1 | RAMP | 53_embedded_faces |
| `381_incident_report_timeline` | 43/47 | 3.5 | 8.0 | 0.44 | 1 | RAMP | 04_chars_missing, 59_shape_anchor, 60_text_column_right_edge |
| `78_mixed_english_devanagari_line` | 35/42 | 4.2 | 8.0 | 0.53 | 1 | RAMP | 05_chars_extra, 17_matched_runs, 26_text_overlap, 43_within_10pt_x, 47_margins, 60_text_column_right_edge |
| `325_demat_holdings_statement` | 46/47 | 2.2 | 7.9 | 0.28 | 1 | RAMP | — |
| `326_itr_computation` | 43/47 | 5.8 | 7.9 | 0.73 | 1 | RAMP | 59_shape_anchor, 60_text_column_right_edge, 63_table_rows |
| `75_merged_header_cell_three_columns` | 43/47 | 4.2 | 7.2 | 0.58 | 1 | RAMP | 59_shape_anchor, 64_table_span_across, 65_table_span_down |
| `gst-invoice-horizontal-rules-only` | 36/42 | 4.3 | 6.9 | 0.62 | 1 | RAMP | 04_chars_missing, 26_text_overlap, 44_header_footer, 45_char_accuracy, 60_text_column_right_edge |
| `306_clinical_protocol_synopsis` | 46/47 | -0.4 | 6.6 | 0.06 | 1 | FLAT-TAIL | — |
| `checkbox-ticked-06` | 40/42 | 2.2 | 6.6 | 0.33 | 1 | RAMP | 59_shape_anchor |
| `332_bom_on_drawing` | 42/47 | -6.5 | 6.5 | 1.00 | 1 | BLOCK | 26_text_overlap, 47_margins, 59_shape_anchor, 60_text_column_right_edge |
| `30_mixed_font_sizes_one_baseline_txtpos` | 40/42 | 3.6 | 6.1 | 0.59 | 1 | RAMP | 59_shape_anchor |
| `script-mixed-indian-07` | 37/42 | 4.7 | 6.1 | 0.77 | 1 | RAMP | 04_chars_missing, 05_chars_extra, 17_matched_runs, 44_header_footer |
| `bus-timetable-station-left-times-right` | 41/42 | 4.2 | 5.9 | 0.71 | 1 | RAMP | — |
| `eq-integral-04` | 30/42 | 3.1 | 5.8 | 0.53 | 1 | RAMP | 04_chars_missing, 05_chars_extra, 10_font_sizes, 17_matched_runs, 26_text_overlap, 34c_span_weight_match, 37_super_subscript, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge |
| `script-bengali-02` | 37/42 | 2.3 | 5.7 | 0.40 | 1 | RAMP | 05_chars_extra, 17_matched_runs, 43_within_10pt_x, 47_margins |
| `405_sheet_music_lyrics` | 38/42 | 2.3 | 5.7 | 0.40 | 1 | RAMP | 45_char_accuracy, 46_text_crossing_rule, 60_text_column_right_edge |
| `340_bill_of_lading` | 40/42 | -4.2 | 5.6 | 0.75 | 1 | RAMP | 60_text_column_right_edge |
| `351_omr_answer_sheet` | 40/42 | 3.7 | 5.6 | 0.66 | 1 | RAMP | 59_shape_anchor |
| `353_admit_card` | 42/47 | -3.5 | 5.6 | 0.62 | 1 | RAMP | 04_chars_missing, 26_text_overlap, 44_header_footer, 59_shape_anchor |
| `legal-pleading-us-01` | 41/42 | 2.0 | 5.4 | 0.37 | 2 | RAMP | — |
| `383_api_docs_page` | 41/47 | 2.3 | 5.4 | 0.43 | 1 | RAMP | 04_chars_missing, 47_margins, 59_shape_anchor, 60_text_column_right_edge, 66_table_cell_width |
| `03_stamp_vertical_90deg` | 37/44 | 1.6 | 5.2 | 0.31 | 1 | RAMP | 04_chars_missing, 13_text_colours, 35_rotation, 59_shape_anchor, 62_table_columns, 63_table_rows |
| `22_invoice_four_columns_txtpos` | 40/42 | -1.1 | 5.2 | 0.21 | 1 | RAMP | 46_text_crossing_rule |
| `newspaper-2col-fullwidth-headline` | 38/42 | 4.6 | 5.1 | 0.90 | 1 | RAMP | 04_chars_missing, 26_text_overlap, 45_char_accuracy |
| `04_stamp_180deg_upside_down` | 36/42 | -1.8 | 5.1 | 0.35 | 1 | RAMP | 04_chars_missing, 13_text_colours, 35_rotation, 59_shape_anchor, 60_text_column_right_edge |
| `363_warranty_card` | 40/42 | 0.5 | 5.1 | 0.10 | 1 | FLAT-TAIL | 60_text_column_right_edge |
| `40_devanagari_shaping_font` | 43/47 | 0.8 | 5.0 | 0.16 | 1 | FLAT-TAIL | 34a_span_size_match, 38_list_markers, 47_margins |
| `salary-slip-corporate` | 45/47 | 0.5 | 5.0 | 0.10 | 1 | FLAT-TAIL | 53_embedded_faces |
| `question-paper-marks-right-margin` | 40/42 | 2.6 | 4.9 | 0.53 | 1 | RAMP | 60_text_column_right_edge |
| `script-kannada-05` | 35/42 | 0.9 | 4.9 | 0.18 | 1 | FLAT-TAIL | 04_chars_missing, 05_chars_extra, 17_matched_runs, 45_char_accuracy, 47_margins, 59_shape_anchor |
| `23_timetable_grid_txtpos` | 45/47 | -3.1 | 4.9 | 0.63 | 1 | RAMP | 59_shape_anchor |
| `marksheet-subject-left-marks-right` | 45/47 | -3.2 | 4.8 | 0.67 | 1 | RAMP | 46_text_crossing_rule |
| `311_fir_police_form` | 43/47 | -3.2 | 4.7 | 0.68 | 1 | RAMP | 04_chars_missing, 45_char_accuracy, 60_text_column_right_edge |
| `eway-bill` | 46/47 | -2.7 | 4.7 | 0.57 | 1 | RAMP | — |
| `74_balance_sheet_indented_subitems` | 41/42 | 1.5 | 4.6 | 0.33 | 1 | RAMP | — |
| `boq-tender-bill-of-quantities` | 45/47 | 0.8 | 4.5 | 0.18 | 1 | FLAT-TAIL | 60_text_column_right_edge |
| `300_prescription_rx` | 45/47 | -3.0 | 4.4 | 0.68 | 1 | RAMP | 59_shape_anchor |
| `314_tender_rfp_boq` | 42/47 | 3.9 | 4.4 | 0.89 | 1 | RAMP | 42_justification_edges, 59_shape_anchor, 60_text_column_right_edge, 63_table_rows |
| `344_customs_declaration` | 43/47 | -3.8 | 4.4 | 0.86 | 1 | RAMP | 04_chars_missing, 13_text_colours, 60_text_column_right_edge |
| `01_stamp_rotated_15deg_upright` | 37/42 | 2.1 | 4.3 | 0.49 | 1 | RAMP | 04_chars_missing, 13_text_colours, 35_rotation, 59_shape_anchor |
| `07_stamp_over_table` | 35/42 | -2.2 | 4.3 | 0.51 | 1 | RAMP | 04_chars_missing, 13_text_colours, 26_text_overlap, 35_rotation, 43_within_10pt_x, 47_margins |
| `59_landscape_mixed_portrait` | 40/42 | -1.3 | 4.2 | 0.31 | 1 | RAMP | 59_shape_anchor |
| `brochure-3col-with-sidebar-box` | 40/42 | 0.9 | 4.1 | 0.22 | 1 | RAMP | 59_shape_anchor |
| `42_table_coloured_header_alternating_rows` | 40/42 | 2.1 | 4.1 | 0.51 | 1 | RAMP | 59_shape_anchor |
| `balance-sheet-two-columns-of-figures` | 40/42 | -0.5 | 4.0 | 0.12 | 1 | FLAT-TAIL | 60_text_column_right_edge |
| `table-with-no-header-row` | 46/47 | 0.7 | 4.0 | 0.17 | 1 | FLAT-TAIL | — |
| `375_attendance_register` | 43/47 | -0.2 | 4.0 | 0.05 | 1 | FLAT-TAIL | 43_within_10pt_x, 47_margins, 59_shape_anchor |
| `admit-card` | 43/47 | 1.7 | 3.8 | 0.45 | 1 | RAMP | 04_chars_missing, 13_text_colours, 45_char_accuracy |
| `372_timesheet_grid` | 45/47 | -2.9 | 3.6 | 0.81 | 1 | RAMP | 59_shape_anchor |
| `72_bank_statement_no_rules_right_amounts` | 41/42 | -1.0 | 3.5 | 0.29 | 1 | RAMP | — |
| `52_one_cm_margin_wide_body` | 40/42 | 0.4 | 3.4 | 0.12 | 1 | FLAT-TAIL | 59_shape_anchor |
| `393_spectrum_peak_table` | 45/47 | -1.3 | 3.3 | 0.39 | 1 | RAMP | 59_shape_anchor |
| `35_four_typefaces_one_page` | 40/42 | 1.8 | 3.3 | 0.55 | 1 | RAMP | 59_shape_anchor |
| `364_event_ticket` | 39/42 | -1.3 | 3.2 | 0.41 | 1 | RAMP | 04_chars_missing, 45_char_accuracy |
| `343_air_waybill` | 40/42 | 0.5 | 3.2 | 0.16 | 1 | FLAT-TAIL | 60_text_column_right_edge |
| `303_discharge_summary` | 46/47 | 0.9 | 3.1 | 0.29 | 1 | RAMP | — |
| `landscape-page-inside-portrait-document` | 46/47 | -1.6 | 3.1 | 0.52 | 1 | RAMP | — |
| `70_magazine_drop_cap_photo_caption` | 41/42 | 2.9 | 3.1 | 0.94 | 1 | RAMP | — |
| `335_msds_safety_data_sheet` | 45/47 | 0.5 | 3.1 | 0.16 | 1 | FLAT-TAIL | 60_text_column_right_edge |
| `342_packing_list` | 46/47 | 0.4 | 3.0 | 0.13 | 1 | FLAT-TAIL | — |
| `payslip-label-left-amount-right` | 39/42 | -0.4 | 3.0 | 0.13 | 1 | FLAT-TAIL | 46_text_crossing_rule, 53_embedded_faces |
| `two-tables-stacked-with-no-gap` | 46/47 | -1.2 | 2.9 | 0.41 | 1 | RAMP | — |
| `property-tax-receipt` | 44/47 | 0.1 | 2.9 | 0.03 | 1 | FLAT-TAIL | 04_chars_missing, 13_text_colours |
| `gst-invoice-3line-items` | 46/47 | -1.9 | 2.9 | 0.66 | 1 | RAMP | — |
| `journal-2col-with-footnotes` | 39/42 | 2.6 | 2.8 | 0.93 | 1 | RAMP | 26_text_overlap, 37_super_subscript |
| `delivery-challan` | 43/47 | 0.7 | 2.8 | 0.25 | 1 | RAMP | 04_chars_missing, 13_text_colours, 26_text_overlap |
| `318_court_summons_form` | 39/47 | -2.1 | 2.6 | 0.81 | 1 | RAMP | 04_chars_missing, 13_text_colours, 17_matched_runs, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge |
| `marksheet-university-consolidated` | 46/47 | -0.6 | 2.6 | 0.23 | 1 | RAMP | — |