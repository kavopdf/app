# DejaVuSans / DejaVuSansMono Google line box (r_face) — measured from the stored verdicts

**02 Jan 2027 · read-only analysis · no engine change, nothing committed, nothing pushed**

---

## 0. Answer in one line

**r_face(DejaVuSans) = 1.2153 em, n = 15 independent line-pair measurements over 6 documents,
sd = 0.0008 em (95 % CI on the mean 1.2149–1.2157).** The engine's table value **1.215 is right**
and **attempt 123's 1.2946 is wrong** — it is 100 pair-sds above the measured value. For
DejaVuSansMono the corpus does not carry enough independent pairs for a standalone estimate, but
every Mono datum that exists sits at 1.14–1.22 em, none near 1.2946, and the two cleanest Mono
pairs read **1.2154** and **1.2158** — the same box as DejaVuSans, which is what the engine already
assumes (both faces → 1.215).

---

## 1. What was measured, and how

**Instrument.** The engine's model is that Google lays a `w:lineRule="auto"` line at
`(w:line/240) · r_face · w:sz` and charges `w:before` on top. For two **adjacent body paragraphs**
a and b in the built `.docx`, the Google baseline of b sits `w:before(b) + box(b)` below a's
baseline, where `box(b) = (w:line/240) · r_face · w:sz(b)`. The stored verdict's `dy` is the
baseline difference (`g.roy − s.roy`). So for the pair:

    dy(b) − dy(a) = w:before(b) + box(b) − pitch(source, a→b)

and therefore, with the source pitch measured off the source PDF (PyMuPDF, line origin y):

    r_face = ( pitch + dy(b) − dy(a) − w:before(b)/20 ) / ( (w:line/240) · w:sz(b)/2 )

**The pitch is measured, not assumed.** The engine's declared pitch is never used, so a document
the engine lays wrong is still measured correctly.

**Selection (the "strict" set).** A pair is admitted only when, in the built `.docx`:
both paragraphs are adjacent `w:body` children; each has a single run size and a single font; the
two have **identical `w:before` and identical `w:sz`** (so the `before` term cancels and no
rounding of it can enter); both paragraphs' text matches a **unique** source-PDF line; and both
runs appear in the stored `displacement.out_runs` (the only per-run dy the store carries).

**Data used.** 244 built `.docx` at `/scratch/work/p2w/out` (engine source fingerprint
`2b499e4bd64c16df` — the same engine the brief names; 236 of 244 stored verdicts carry the sha256
of the `word/document.xml` this build produces, and **all 6 documents in the DejaVuSans measurement
set match exactly**). 244 verdict JSONs in `benchmarks/gverify/`. 244 source PDFs.

---

## 2. The result

### 2.1 DejaVuSans, `w:line="240" auto` (the face the brief asks about)

| document | n pairs | median r_face | values |
|---|---:|---:|---|
| 300_prescription_rx | 1 | 1.2150 | 1.2150 |
| 302_radiology_report | 1 | 1.2153 | 1.2153 |
| 326_itr_computation | 1 | 1.2150 | 1.2150 |
| 353_admit_card | 2 | 1.2150 | 1.2143, 1.2157 |
| 394_map_with_legend | 3 | 1.2150 | 1.2150, 1.2150, 1.2167 |
| 403_crossword_puzzle | 7 | 1.2160 | 1.2140 ×2, 1.2160 ×5 |
| **pooled** | **15** | **1.2153** | mean 1.2153, **sd 0.0008**, range 1.2140–1.2167 |

- **n = 15 pairs, 6 documents** (sizes 5, 6, 7, 8, 8.5 pt — the box is proportional to `w:sz`,
  and the residuals are ±0.005 pt, i.e. there is **no additive term** hiding in the box).
- **Estimate 1.2153 em; spread sd 0.0008 em; 95 % CI on the mean [1.2149, 1.2157].**
- `w:line` is 240 in every pair, so the `(w:line/240)` factor is 1 and the number is the box in em.

**Worked example (403_crossword_puzzle, 5 pt, `w:before="302"`).** Source pitch 22.00 pt;
stored `dy` steps −0.82 / −0.83 pt per line (runs `5,6,7,8,9,10,11` — the only out-runs of that
document, and they are in document order in the store's `out_runs` because it sorts by |dy|).
`box = 22.00 − 0.82 − 15.10 = 6.08 pt = 1.216 em at 5 pt`.
**If the box were 1.2946 em** the advance would be `15.10 + 6.473 = 21.573` against the 22.00 pt
pitch → the `dy` step would be **−0.43 pt**, not −0.82. The 1.2946 hypothesis is out by a factor of
two on the per-line slope.

### 2.2 The same estimator on the four control faces (validates the instrument)

| face | n pairs | docs | median measured | engine's table |
|---|---:|---:|---:|---:|
| Times New Roman | 38 | 10 | **1.1499** | 1.1499 |
| Arial | 24 | 5 | **1.1500** | 1.1499 |
| Courier New | 17 | 1 | **1.1329** | 1.1328 |
| DejaVuSerif | 10 | 5 | **1.1997** | 1.2002 |
| DejaVuSans | 15 | 6 | **1.2153** | 1.215 |

(Medians are quoted because a handful of pairs in the Arial and TNR sets are contaminated by the
same ±0.3 pt additive term of §2.4 — one Arial pair reads 2.57 and pulls that set's sd to 0.28;
the TNR/Courier/DejaVuSerif sets are tight, sd 0.011 / 0.0011 / 0.0006.)

The estimator reproduces the engine's already-accepted constants to 3–4 decimals on four faces it
was not tuned on. The DejaVuSans value is therefore on the same footing as the Arial/TNR/Courier/
DejaVuSerif values, and it lands on the table's 1.215, not on 1.2946.

### 2.3 DejaVuSansMono — what the data can and cannot support

Only **10 `w:lineRule="auto"` DejaVuSansMono paragraphs exist in the whole 244-document corpus**
(301, 340, 342 ×3, 343, 351, 353, 406 ×2). They are single, isolated lines whose position is set
by a large `w:before`, so **no strict pair exists** — the strict criterion yields n = 0.

What Mono evidence there is:

| document | w:line / rule | size | n | r_face | note |
|---|---|---:|---:|---:|---|
| 383_api_docs_page | 158 exact | 6.5 | 2 | **1.2154** | code lines, `dy` step 0.000 (Google advance = pitch = 9.00 pt exactly) |
| 406_passport_mrz_page | 240 auto | 9.5 | 1 | **1.2158** | MRZ line 1→2, `w:before` 222→31 |
| 353_admit_card | 240 auto | 7.0 | 1 | 1.2171 | |
| 340_bill_of_lading | 240 auto | 6.5 | 1 | 1.1992 | |
| 351_omr_answer_sheet | 240 auto | 7.0 | 1 | 1.1857 | |
| 406_passport_mrz_page | 240 auto | 9.5 | 1 | 1.1379 | noisy (its `w:before` 222 vs 31, a ±0.3 pt additive term at 9.5 pt) |

n = 7 pairs, 5 documents, **median 1.2154**, full range 1.138–1.217. No Mono datum anywhere near
1.2946: the largest is 1.2171, and the two cleanest (383's exact code lines, 406's MRZ) are 1.2154
and 1.2158. **Confidence for Mono: moderate on "1.215 ± 0.01", high on "not 1.2946"** — the
383 code block alone excludes 1.2946 (it would put the advance 0.515 pt/line long over the block
and show up as a growing `dy`; the stored `dy` step is 0.00).

*Caveat on 383*: its `w:line="158"` equals 1.215 × 6.5 pt, so that pair reads 1.2154 only because
Google ignores `lineRule="exact"` and lays its own box (the premise recorded in
`31DEC-...-FRACTIONAL-AUTO-FLOOR...` and `02JAN-GOOGLE-HONOURS-W-LINE-UNDER-AUTO`). 406's MRZ pair
is independent of that premise — it is `w:line="240" auto`.

### 2.4 Where the noise is, and why it is not a second face

The estimator was also run without the "identical `w:before` / identical `w:sz`" filter
(79 pairs, 22 documents, same face). That set has median **1.2154** but sd 0.0345. The residuals
`box − 1.215·sz` are not proportional to size: they are a small **additive** constant per
paragraph transition, clustering at **±0.31 pt** (and ±0.2 pt on 342). Dividing a 0.3 pt additive
term by a 5.5 pt size is what manufactures an apparent "1.29 em" reading. The strict set removes
exactly that term and its spread collapses to 0.0008 em.

---

## 3. Why attempt 123 got 1.2946, and why it is an artifact

`tools/p2w-bench/FINDINGS/18_dA-342offset-01-342-OFFSET-DECOMPOSITION-agent.md` §2 obtains 1.2946
by **dividing a block total by the sum of the type sizes**: Google's six-paragraph flow block on
342_packing_list was 104.47 pt, minus Σ`w:before` 37.80 = 66.67 pt of line box over 51.5 pt of type
→ 1.2946 em.

Three things are wrong with that division, and all three are visible in it:

1. **It is a block total, not a per-line measurement.** It cannot separate a size-proportional box
   from any additive term. Our strict pairs (which do separate them) find the additive term is
   ~0–0.3 pt and the proportional part is 1.2153 em. The 4.1 pt the finding itself flags as
   "box, not advance" (`66.67 − 1.215·51.5 = 4.1 pt`) is 0.68 pt per paragraph — the additive
   family our broader set measures at ±0.3 pt, not an extra 0.08 em of line box.
2. **The block includes an `exact`-rule spacer paragraph** (`w:line="47" exact`, `w:sz 2`) whose
   laid height Google inflated to 10.83 pt against the 7.80 pt declared — a separate +3.03 pt
   construct that the same finding scores as its own term (§2 term 3) and that has nothing to do
   with a face box. Any em ratio computed from that block inherits it.
3. **It is a 31 December build.** The docx in the store at HEAD for 342 is
   `183a2be94afde8…` and its six flow paragraphs above the table are **not among the stored
   `out_runs` at all** (n_out 50, the 40 stored runs all ≥ 11.28 pt, the smallest being the table
   header `Carton nos.` at 11.28). So the +7.47 pt flow-block term that the 1.2946 came from is not
   observable on the current build; what is left of 342 is the table (row staircase + the bold
   header row).

A single block-total ratio cannot refute a per-line measurement 100 standard deviations away;
here it is the block total that is contaminated.

---

## 4. Counterfactual: what the constant 1.215 → 1.2946 would actually move

Built twice from the same HEAD tree, once with the three `1.215f` sites in `DocxWriter.java`
(`boxExactExactEm` :745-746, `boxExactCellEm` :804, `autoBoxFaceEm` :929-930) replaced by
`1.2946f`, and diffed `word/document.xml` element-by-element over all 244 documents.
(The patched tree was a **copy**; `/scratch/work/CS` was never modified.)

| | documents |
|---|---:|
| any `.docx` byte changed | **22 / 244** |
| **a `w:line` value changed** | **19 / 244** |
| changed only in `w:before` (the `autoBoxFaceEm` site, `w:line` stays 240) | 3 — 315_gazette_notification, 361_product_catalogue_grid, 363_warranty_card |
| **of the 43 documents whose only failing Google check is `18_displacement`: a `w:line` changed** | **4 / 43** — 306_clinical_protocol_synopsis, 335_msds_safety_data_sheet, 374_org_chart, 393_spectrum_peak_table |

The 19 documents with a `w:line` change (paragraphs whose `w:line` changes, in brackets):

1. 324_loan_amortisation_schedule (1490) — 316→337
2. 306_clinical_protocol_synopsis (75) — 316→13 (pitch cap)
3. 372_timesheet_grid (67) — 182→194
4. 311_fir_police_form (65) — 292→311
5. 322_mutual_fund_factsheet (59) — 316→337
6. 383_api_docs_page (50) — 182→194
7. 304_package_insert_small_print (34) — 243→259
8. 335_msds_safety_data_sheet (28) — 316→337
9. 393_spectrum_peak_table (24) — 243→259
10. 392_statistical_console_output (21) — 243→259
11. 380_runbook_terminal_output (19) — 182→194
12. 364_event_ticket (18) — 243→259
13. 401_trifold_brochure (16) — 486→518
14. 407_id_card_front_back (15) — 219→233
15. 382_architecture_diagram (12) — 79→80
16. 374_org_chart (3) — 170→181
17. 404_sudoku_grid (3) — 340→362
18. 331_pid_diagram (1) — 194→207
19. 400_comic_page_speech_bubbles (1) — 170→181

(3 more documents — 315_gazette_notification, 361_product_catalogue_grid, 363_warranty_card —
change only `w:before`, never `w:line`, because that constant feeds `w:line` only through the
`exact` box-exact arms and the cell arm.)

Every one of those 19 moves a paragraph's line box **longer** by 0.0796 em × size (e.g. 7 pt:
170 → 181 tw), on documents that are currently measured at 1.2153. It would push their lines
apart by 0.4–0.6 pt per line, i.e. the wrong way, on 19 documents and 4 of the 43 solo-18
documents, for no gain.

---

## 5. Confidence, and what would settle it further

- **r_face(DejaVuSans) = 1.2153 em, n = 15 pairs over 6 documents, sd 0.0008, 95 % CI
  [1.2149, 1.2157].** Confidence: **high**. The instrument reproduces four accepted face
  constants to 3–4 decimals; the 6 documents' stored verdicts are byte-identical to this build's
  `document.xml`; the spread is 0.07 % of the value; 1.2946 is 100 sd away.
- **r_face(DejaVuSansMono):** no strict pair exists in the corpus (10 auto Mono paragraphs, all
  isolated). Best evidence: 7 pairs over 5 documents, median 1.2154, range 1.138–1.217; the two
  cleanest (383 code block, 406 MRZ) read 1.2154 and 1.2158. Confidence: **moderate that Mono is
  1.215 ± 0.01; high that it is not 1.2946**. To settle it properly: one Google render of a
  document carrying 4+ consecutive Mono lines at one size with `w:line="240"` and a common
  `w:before` (e.g. a rebuilt 406 MRZ block, or 383's code block re-emitted as `auto`), or any
  corpus addition with a multi-line Mono paragraph.
- **What would overturn this**: a stored verdict whose `out_runs` contain a size-different pair
  with `dy` steps matching 1.2946·sz. None does.

**Reproduce:** scripts are in `/scratch/work/` (`scan.py` → `paras.json`; `fit3.py` → the strict
pair set `est3.json`; `fit4.py` → the control faces; `cmp.py` → the 1.215/1.2946 docx diff
against `/scratch/work/p2w/out2946`).
