# `60_text_column_right_edge` — CENSUS and root cause: 5 documents fail it and nothing else, and the edge they lose is the resolved face's advance, not any indent the engine writes

**29 Nov 2026, 14:43 IST · read-only census · clone `6d118c3d` (engine fingerprint `f4ce54f257d15f1c`, the stamp on the store) · `app/` untouched, instruments untouched, nothing deleted, this file is the only write.**

Engine code read at HEAD in `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`. Every point value below
is labelled with where it came from: **STORE** (`benchmarks/gverify/*.json`), **RECORDED GOOGLE** (a Google export
measured by an earlier run and written into `FINDINGS/` or `ATTEMPTS.json` — read here as data), or **FIRST-HAND**
(measured by this run: the source PDF, or the `.docx` this tree's engine emits). No LibreOffice number appears
anywhere in this file. I did not measure Google myself: `probe-docx.sh` publishes bytes to a public branch, and
this slot may commit one FINDINGS file and nothing else.

## 0. What was already settled, and what this file adds

Thirteen findings already name this check. Read before working, not re-argued here:

`60-text-column-right-edge-ROOTCAUSE-2110-agentA.md` (mechanism M1 = face substitution, XML census),
`60-text-column-right-edge-28NOV.md` (the five solo documents measured against the live Google export),
`c60.md` (table width 1.000× median — no 2.4× table), `60-THE-LINE-OBJECT-IS-A-TABLE-ROW-28NOV-fixer.md`,
`60-302-RIGHT-EDGE-IS-A-FONT-METRIC-NOT-A-TAB-29NOV-fixer.md` (per-line Google diff on 302),
`60-FONT-NAME-IS-THE-LEVER-AND-IT-TRADES-AGAINST-53-29NOV-fixer.md` (three faces through Google),
`60-EMBED-IS-A-NO-OP-IN-GOOGLE-29NOV-fixer.md`, `60_text_column_right_edge-FONT-EMBEDDING-REFUTED-IN-GOOGLE-1945-fixer.md`,
`60-JUSTIFY-PIN-REFUTED-IN-GOOGLE-28NOV-fixer.md`, `60-FONT-NAME-HONOURED-JC-INERT-28NOV-fixer.md`,
`60-RIGHT-TAB-HONOURED-INSTRUMENT-BLIND-27NOV-fixer.md`, `60_text_column_right_edge-B-025500-a3f1.md` (the proxy is
blind to 75 % of the class), `43-AND-60-X-BUCKET-IS-UNSTABLE-AND-DROPS-SHORT-LINES-28NOV-agent.md`.

What this file adds, and nothing else in the record has:

1. The census taken on the **current** store (engine `f4ce54f257d15f1c`, 29 Nov) and set against the previous
   Google store, so "before" and "after" are two Google measurements of the same document, not one measurement
   and one guess.
2. A **first-hand proof that the store is not stale**: `regress.engine_fingerprint("docx")` on this tree returns
   `f4ce54f257d15f1c`, exactly the `engine` field on all five solo rows.
3. A first-hand parse of **all five emitted packages** (the engine in this tree, the corpus PDFs converted here):
   every `w:ind w:right` is `0`, there is no `w:fontTable.xml` and no `odttf` in any of them.
4. The source-side column geometry for all five, computed with the **check's own** `page_lines()` / `columns()` /
   `edge()` arithmetic copied verbatim from `verify_google.py`, so `rs` here is the check's own `rs` and not a
   re-derivation.
5. The one site, and the reason a right-edge pin cannot be the fix (a right indent can only *shorten* a line).

---

## 1. The census

### 1.1 The check, exactly

`tools/p2w-bench/verify_google.py`, check 60 block. Constants: `BAND 0.06`, `RIGHT_OVERRUN 6.0`,
`RIGHT_UNDERRUN 8.0`, `COL_MIN_LINES 3`, `COL_MIN_SHARE 0.05`, `SLACK_CAP 40.0`, `GUTTER 2.0`.
Columns are clusters of **left** edges within 10 pt; a column's right edge is its **widest line**; `slack` is that
column's median word width capped at 40 pt; the verdict is

```python
if rg > rs + RIGHT_OVERRUN + slack: over += 1
if rg < rs - RIGHT_UNDERRUN - slack: under += 1
c["60_text_column_right_edge"] = (over, under, over == 0 and under == 0)
```

so the tolerance on an underrun is `8.0 + slack`. The check never reads a table, a shape, a rule or a margin — only
text-layer bboxes on the source PDF and on Google's PDF export of the `.docx`.

### 1.2 Store census

`benchmarks/gverify/*.json`, 214 files: 206 `ok`, 8 `page_count_refused`. **48 documents carry `60` in `failed`;
5 of them fail `60` and nothing else.**

| | documents | failing `60` | failing `60` only |
|:--|--:|--:|--:|
| previous Google store, `tools/p2w-bench/RATCHET-GOOGLE.json`, engine `b7699196`, 24 Nov | 190 | 56 | 5 |
| **current Google store, `benchmarks/gverify/`, engine `f4ce54f257d15f1c`, 29 Nov** | **206** | **48** | **5** |

The solo set moved: `79_inr_indian_digit_grouping_table` left it (it now fails `18_displacement` alone, 41/42) and
`370_offer_letter` joined it (it lost `18_displacement`, 45/47 → 46/47). `342_packing_list`, which the 27NOV census
named, is not in the class at all any more. Any conclusion drawn from the 27NOV solo set of
`313, 316, 321, 342, 79` is therefore stale; the set below is the one the current store holds.

### 1.3 The five, with their numbers before and after

`store` is the Google verdict. `before` is the 24 Nov store row (engine `b7699196`); `after` is the current row
(engine `f4ce54f257d15f1c`). `charged delta` is the check's own `ren x1 − src x1` on the charged column, from the
live Google export measured in `FINDINGS/60-text-column-right-edge-28NOV.md` (engine `a05b20eb05fe0fc8`); `src x1`,
`slack` and `tolerance` are that same measurement and were re-derived FIRST-HAND here from the source PDF and agree
to 0.01 pt. `excess` = `|delta| − tolerance`.

| # | document | before (24 Nov) | after (29 Nov) | charged column left | src x1 | ren x1 (Google) | charged delta | slack | tolerance | excess | direction |
|--:|---|---|---|---:|---:|---:|---:|---:|---:|---:|:--|
| 1 | `302_radiology_report` | 41/42, `60` | **41/42, `60`** | 28.00 | 543.74 | 475.60 | **−68.13** | 32.68 | 40.68 | **27.45** | UNDER |
| 2 | `313_power_of_attorney` | 41/42, `60` | **41/42, `60`** | 56.69 | 538.63 | 477.66 | **−60.97** | 40.00 | 48.00 | **12.97** | UNDER |
| 3 | `316_contract_with_schedules` | 46/47, `60` | **46/47, `60`** | 56.69 | 538.61 | 475.40 | **−63.21** | 19.27 | 27.27 | **35.94** | UNDER |
| 4 | `321_auditors_report` | 41/42, `60` | **41/42, `60`** | 56.69 | 538.61 | 470.52 | **−68.09** | 28.49 | 36.49 | **31.60** | UNDER |
| 5 | `370_offer_letter` | 45/47, `18`+`60` | **46/47, `60`** | 56.69 | 538.62 | 459.88 | **−78.73** | 22.51 | 30.51 | **48.22** | UNDER |

Read the table this way: **four of the five have not moved a single check in five days of engine work, and the fifth
improved on a different axis** (`18_displacement`, which is vertical). Nothing in this class is a stale verdict and
nothing in it is a regression; it is the same five documents failing the same horizontal measurement.

**Not stale, measured.** `python3 -c "import regress; regress.engine_fingerprint('docx')"` on this clone returns
`f4ce54f257d15f1c`, and that is the `engine` field on all five rows. The verdict is a measurement of the engine in
the tree, so the class cannot be dismissed as one engine behind.

### 1.4 The other 43, and what "largest contributor" can mean here

`60` is a binary check, so it has no per-document magnitude of its own: a document failing `{60, 18}` contributes
`1/2` to `60`'s leverage and `1/2` to `18`'s, and `classpick.py --leverage`'s 17.1 is `sum(1/len(failed))` over the
48, not a document count. **No document in the corpus has `60` as a strictly largest contributor unless `60` is its
only failure.** The nearest measurable reading is "`60` is the only *horizontal* complaint on the page", i.e. no
`43_within_10pt_x`, `47_margins`, `62_table_columns`, `66_table_cell_width`, `27_text_off_page`,
`46_text_crossing_rule` alongside it. **33 of the 48 qualify**, and they are the documents a right-edge change could
clear without a competing geometry complaint:

`04_stamp_180deg_upside_down`, `14_stamp_chars_positioned_td`, `25_signature_block_underscores_txtpos`,
`301_lab_report_panel`, `302_radiology_report`, `311_fir_police_form`, `312_affidavit_stamp_paper`,
`313_power_of_attorney`, `314_tender_rfp_boq`, `316_contract_with_schedules`, `321_auditors_report`,
`322_mutual_fund_factsheet`, `326_itr_computation`, `335_msds_safety_data_sheet`, `340_bill_of_lading`,
`343_air_waybill`, `344_customs_declaration`, `352_certificate_ornate_border`, `363_warranty_card`,
`370_offer_letter`, `371_experience_certificate`, `373_leave_application_form`, `381_incident_report_timeline`,
`38_faux_bold_italic_synthesised`, `406_passport_mrz_page`, `65_two_col_full_width_figure_caption`,
`69_two_col_legal_numbered_clauses`, `balance-sheet-two-columns-of-figures`, `boq-tender-bill-of-quantities`,
`gst-invoice-horizontal-rules-only`, `policy-2col-spanning-section-heading`, `question-paper-marks-right-margin`,
`text-held-twice-shadow-text`.

The remaining 15 carry a second horizontal check and cannot be made CLEAN by anything done to `60` alone. The
co-failure histogram over the 48 is dominated by `18_displacement` (8 documents fail exactly `{18, 60}`, and 20 more
carry it), which is a vertical measurement on a different code path — nothing in `flowFromBox` couples the two.

---

## 2. Three (all five) documents, measured: page, delta, uniform or varies

All five are **one-page** documents (source `page_count = 1`, A4 595.28 × 841.89 pt; the store rows are `/42` or
`/47`, i.e. one page's worth of checks). The charged page is therefore **page 1** in every case. `rs` is the
check's own `edge()` on the source, FIRST-HAND.

### 2.1 `302_radiology_report` — page 1, delta **−59.3 to −70.0 pt**, and it VARIES

Source column: left cluster at `x = 28.00` (23 runs; the body prose sits at `x = 34.00`, a 6 pt hanging indent, so
the 10 pt window files them together). The widest run is `…cerebellum and brainstem are unremarkable. The sella is
partially empty…` at `right = 543.74` (FIRST-HAND, matches the check's `rs`). Recorded Google diff of the export
(`60-302-RIGHT-EDGE-IS-A-FONT-METRIC-NOT-A-TAB-29NOV-fixer.md`, engine `f4ce54f257d15f1c`):

| population | n | dx0 (left) | dx1 (right) |
|:--|--:|--:|--:|
| body prose | 5 | **−0.2** | **−59.3 to −70.0** |
| bold headings / labels | 4 | −0.2 | **+6.2 to +12.1** (wider) |
| all lines | 22 of 33 | −0.2 | ≥ 3 pt out |

Worst line, same words both sides: source `34.0 → 529.0`, render `33.8 → 459.0` — **70.0 pt narrower on a 495 pt
line, 14.1 %**. The left edges are −0.2 pt, so this is not a shift; the ink is short. **Not uniform**: five prose
lines lose 59.3–70.0 pt, proportional to their own length, while the bold headings gain 6–12 pt.

### 2.2 `313_power_of_attorney` — page 1, delta **−60.97 pt** (charged), **−58.48 pt** on the same text

Source column: left `56.69`, 29 runs, and it is **justified** — six or more full lines end at `538.60–538.63`
(FIRST-HAND; the source's own face is `DejaVuSerif` at 10.0 pt, `DejaVuSerif-Bold` at 13.0 pt for the heading).
Google's export puts the column's widest line at `477.66` → **−60.97 pt** against a tolerance of `8.00 + 40.00 =
48.00`, i.e. **12.97 pt past the allowance**. The same-words witness (the widest line's text found on the render)
gives **−58.48 pt**; the two agree within 2.5 pt, which is what makes this an edge that moved and not a cluster
that was mis-filed. **Varies**: the deficit is `(1 − k)·w` with `k = (477.66 − 56.69)/481.93 = 0.8735` for this
face, so a 481.9 pt line loses 60.9 pt and a 250 pt line loses 31.6 pt — there is no constant offset that
reproduces these numbers, and the left edge is unmoved.

### 2.3 `370_offer_letter` — page 1, delta **−78.73 pt** (charged), **−96.03 pt** on the same text

Source column: left `56.69`, 20 runs, justified — four full lines at `538.58–538.62` (FIRST-HAND). Google puts the
column's widest line at `459.88` → **−78.73 pt** against `30.51` of tolerance (**48.22 pt past it**, the worst of
the five). The same-words witness is **−96.03 pt**: the render's widest line is *not* the source's widest line,
because the deficit is proportional to each line's own length, so the two estimators pick different lines. That
17 pt spread between the two estimators is itself the proof that the shortfall varies line to line.

### 2.4 `316_contract_with_schedules` and `321_auditors_report` — page 1

`316`: left `56.69`, 26 runs, `rs = 538.61`; charged render `475.40`, **−63.21** vs tolerance `27.27` (**35.94**
past). Two further columns on the page (left `83.64`, `rs 166.40`; left `382.71`, `rs 421.64`) exist and are not the charged column — the check charges the first over/under column it meets, and the 56.69 body column is it.
`321`: left `56.69`, 33 runs, `rs = 538.61`; charged render `470.52`, **−68.09** vs tolerance `36.49` (**31.60**
past); same-words witness **−95.18** (again: a different line is widest on each side).

**Uniform or varies — the answer, three ways.** (i) Across the five the charged delta runs −60.97 to −78.73 and the
same-words delta −58.48 to −96.03: not one number. (ii) Inside a document it varies line by line: 302's five prose
lines lose 59.3–70.0 pt and its bold headings *gain* 6–12 pt. (iii) It varies in the one way that identifies the
cause: the loss is proportional to the line's own drawn width and zero at the left indent, which is a metric
difference; a margin, an indent or a tab would move every line on the page by the same amount, and none of these do.

---

## 3. The one engine code site, and the mechanism

### 3.1 The site

**`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:4450` — `int rightTw = 0;`** — the value emitted as the
paragraph's right indent at **`:4678`**, inside a section whose right page margin is **`0`** (`:2453-2455`).

```java
4450:  int rightTw = 0;                                    // the default: no right edge is written
4466:      rightTw = …(ctx.pageWidthPt - b.right)…          // raised only for a line CENTRED off the paper
4472:      rightTw = …(ctx.cellRightPt - b.right)…         // raised only for a right-aligned line in a column
4478:      rightTw = …(ctx.pageWidthPt - b.right)…         // raised only for a right-aligned line
4677-4678: .append("<w:ind w:left=\"…\").append("\" w:right=\"").append(rightTw)…
4679-4680: if (p.align == 1) …center…  else if (p.align == 2) …right…   // no w:jc for align == 0
2453-2455: <w:pgSz …/> <w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0" …/>
4723-4735: stretchTw(b)  -> 0 unless b.stretchPt >= 3f    // the only construct that could widen a line
```

For a **left-aligned body line** (`p.align == 0`, not in a column cell) every one of `:4466`, `:4472`, `:4478` is
skipped, so `rightTw` stays `0` and the paragraph is written with `w:ind w:right="0"`, no `w:jc`, and — because
`stretchPt` is the *page's* justification extra, not a face difference — no `w:spacing` either.

**FIRST-HAND confirmation on all five, from the `.docx` this tree's engine emits** (corpus PDFs fetched here, engine
compiled here, `ConvertAll` on the five):

| document | parts | `word/fontTable.xml` | `odttf` parts | `w:tbl` | `w:jc` | every `w:ind w:right` |
|:--|--:|:--:|--:|--:|:--|:--|
| 302_radiology_report | 9 | absent | 0 | 1 | none | `0` × 22 |
| 313_power_of_attorney | 9 | absent | 0 | 0 | `center` × 1 | `0` × 31 |
| 316_contract_with_schedules | 9 | absent | 0 | 1 | none | `0` × 28 |
| 321_auditors_report | 9 | absent | 0 | 0 | `center` × 1 | `0` × 35 |
| 370_offer_letter | 9 | absent | 0 | 1 | none | `0` × 21 |

The one `center` on 313 and 321 is the document's own centred heading (`p.align == 1`), not a body line. So: **the
file carries no right edge for any body line of any of the five.** `w:ind w:right` is not mis-set; it is not set.

### 3.2 The mechanism

Because no right edge is written and the page's right margin is `0`, the only right-hand constraint on a body
paragraph is the paper edge at 595.28 pt — 56.6 pt beyond the source's own column edge, so the container is never
the constraint. And because the engine writes **one source line per paragraph** (`<w:p>` count = the source's line
count: 313 has 30 paragraphs for 29 column lines plus a heading, 302 has 38 for 33 lines plus furniture — FIRST-HAND;
no `w:br`, so nothing re-wraps), the render's right edge for each line is exactly

    ren x1 = w:ind w:left / 20  +  advance of that line's text in the resolved face at w:sz/2

Nothing else can move it. Justification cannot: a one-line paragraph is not justified, and Google normalises
`w:jc="distribute"` to `w:jc="both"` on import (measured 5× `both`, 0× `distribute` in its own export,
`ATTEMPTS.json` 28 Nov 22:39). A right indent cannot either, and this is the part that closes the site question: a
right indent **shortens** the measure, it cannot pull a line's last glyph outward — the engine already writes
`w:right="0"` (the shortest possible measure) and is still 61–79 pt short.

So the quantity that decides the check is the **face named at `:4771-4773`** (`<w:rFonts w:ascii=…>` from
`run.font`, i.e. the source PDF's own family name) as resolved by Google. The five declare `DejaVuSerif` /
`DejaVuSans` — FIRST-HAND from the emitted XML (302: `DejaVuSans` × 27, `DejaVuSerif` × 6; the rest DejaVuSerif) and
FIRST-HAND from the source PDFs (`DejaVuSerif`, `DejaVuSerif-Bold`, `DejaVuSans`). Google has neither face
(`GOOGLE-HAS-NO-DEJAVU-0830-fixer.md`), substitutes one ~12.6 % narrower (`k = 0.8735` derived from 313's own
recorded render), and every line ends `(1 − k)·w` short of where the source drew it.

**One-line mechanism claim.** *For a left-aligned body line the engine writes no right edge at all —
`DocxWriter.java:4450` leaves `rightTw = 0` and `:4678` emits `w:ind w:right="0"` inside a section whose right page
margin is 0 (`:2454`) — and because each source line is its own one-line paragraph nothing (not justification, not a
right indent) can stretch it, so the column's right edge is exactly `left + advance(text)` in the face Google
resolves for the name written at `:4773`; Google has no DejaVu and substitutes a face 12.6 % narrower, so every
body line stops short by `(1 − k)·w` and the widest line — the one the check reads — is the worst.*

---

## 4. What I ruled out, and the measurement that rules it out

| ruled out | how |
|:--|:--|
| **Table / column width** (`w:tblGrid`, `w:tcW`, `w:tblW`) | The check reads text-layer bboxes only — no table object appears anywhere in its path (`verify_google.py` check-60 block). `313` and `321` have **no table at all** in either the source or the emitted `.docx` (FIRST-HAND: `w:tbl` = 0 in both) and both fail. `c60.md` measured the produced table width against the source over the 39 class documents with a table on both sides: median **1.000×**, max **1.342×** — no 2.4× table exists. `302/316/370` do carry one table each, but the charged column is body prose at left 28/56.69, not a cell. |
| **The paragraph right indent being *wrong*** | It is not wrong, it is absent: FIRST-HAND, `w:ind w:right="0"` on every paragraph of all five packages (22/31/28/35/21 occurrences). `:4450` never leaves `0` on the `align == 0` path. |
| **A right-edge pin as the fix** (so the site is not where the *quantity* lives) | Measured through Google twice. 26 Nov: 302 with `w:jc=distribute` + `w:ind w:right` → **41/42 → 39/42**, `60` unchanged, `17` 33→21, `26` wrap 2→28; reverted. 28 Nov: 313 pinned with `w:ind right=1133` → **40/42**, `60` still FAIL, under-run 60.97 → **57.92** pt against a 48 pt tolerance. Mechanism reason in §3.2: an indent shortens a measure, it cannot lengthen a line. |
| **The page margin as the edge** | `w:pgMar w:right="0"` (`:2454`), FIRST-HAND in all five; text area = the whole 595.28 pt sheet, i.e. 56.6 pt of headroom past the source's own 538.6 edge. A margin cannot be the shortfall. |
| **Character stretch (`w:spacing`)** | `stretchTw` (`:4723-4735`) returns 0 unless `b.stretchPt >= 3f`, and `stretchPt` is the page's own justification extra, not a face difference. FIRST-HAND: `w:spacing` runs = 0 in all five packages. Direction would also be *over*, not 61–79 pt under. |
| **The instrument (left-edge re-bucketing)** | The `columns()` artefact was real and is closed (`render_columns()`, kept 28 Nov 14:57, +3). It produced OVER charges on documents whose ink had not moved; all five here fire UNDER, and the independent same-words witness agrees with the charged delta to within 2.5 pt on 302/313/316 and within 17–27 pt on 321/370 (where the widest line simply differs). An artefact does not survive a text-matched witness. |
| **A stale store** | FIRST-HAND: `regress.engine_fingerprint("docx")` on this clone = `f4ce54f257d15f1c` = the `engine` field on all five rows. |
| **Font embedding as the fix** | Closed in Google, both directions: a verified-valid `DejaVu Serif` embed and the control both draw at **480.14 pt** (313), and Google's own `.docx` export of the imported Doc contains **no** `odttf` part — it deletes the embed at import. `60-EMBED-IS-A-NO-OP-IN-GOOGLE-29NOV-fixer.md` reproduces it on 302 with three arms. |
| **A face rename as the fix** (the face *is* the quantity — this confirms rather than rules out) | Measured through Google: `Noto Sans` makes 302 **pass** `60` but fail `53_embedded_faces` (−24.4 to −32.2 pt residual); `Verdana` is the one place the record disagrees with itself — 28 Nov measured it PASSING `60` on 5 of 5 (302, 313, 316, 321, 370) at the cost of `53_embedded_faces` on 12 of 12, while 29 Nov measured it **worse** on 302 (39/42, `60` still FAIL); both are Google measurements on different engines, so treat "Verdana passes 60" as unconfirmed at HEAD; `Arial`/`Calibri` are 12–20 % narrow. No name Google has reproduces DejaVu's advances, so the lever exists and is unlandable — an exemption decision, not a fix. |
| **Size inflation (~12 %)** | Not a candidate: it changes every glyph's size, so it trades `10_font_sizes` and `34a_span_size_match` for `60`, and `google_safe.py` refuses the class of cheat. Not measured to PASS by anyone, and I did not measure it. |

---

## 5. What would prove this wrong, and the single cheapest measurement

**The claim has two halves, and each has its own falsifier.**

1. *The site*: no right edge is written for a left-aligned body line, so `:4450`/`:4678` is where the edge is left
   undecided. **Falsified by** any of the five whose emitted `document.xml` carries a non-zero `w:ind w:right` (or a
   `w:jc` other than none/centre, or a `w:spacing`) on the charged paragraph. I checked all five by hand: none does.
2. *The mechanism*: the edge is the resolved face's advance, with one ratio `k` per (declared face, substitute).
   **Falsified by** a Google render in which the charged column's widest line lands within `8 + slack` of `rs`
   while the `.docx` still declares `DejaVuSerif`/`DejaVuSans` at the source's own size and carries
   `w:ind w:right="0"` on every body paragraph — that would leave the face with no role and the "no edge is written"
   claim as the only remaining suspect.

**The cheapest measurement that tests the mechanism quantitatively, and that nobody has run: rename the family, do
not re-convert.** Take the `313_power_of_attorney.docx` this tree's engine emits, change only
`w:rFonts w:ascii/hAnsi/cs` from `DejaVuSerif` to **`Times New Roman`** — a face Google *has*, whose metrics my
first-hand advance arithmetic reproduces with Liberation Serif at `k = 0.780–0.812` on these exact strings — and put
it through `probe-docx.sh` (one upload, one export, ~17 s per arm).

* **Prediction under my mechanism:** the column's widest line lands at `56.69 + 0.780 × 481.93 = 431.9 pt`, i.e.
  **−106.7 pt**, *worse* than the current `477.66` (−60.97) and still FAIL. Confirmation would be the edge moving to
  a value predicted in advance from a face's metrics, which is the strongest form of this claim.
* **Refutation:** the edge stays at `477.66` (the name is inert, so the shortfall is something else), or lands at
  `538.6` (the edge is not the advance at all).

That one round trip also settles the last open question in the record — whether *any* name can be both wide enough
for `60` and honest for `53` — because `Times New Roman` is a face `53` would accept on documents whose source
declares it, and 313's source does not.

**Second-cheapest, and it needs no Drive:** run the check's own arithmetic (`page_lines` / `columns` / `edge`) on
the source PDFs of the five and confirm `rs` (this file, §2) — if any `rs` disagreed with the store's charged `src
x1`, the class would be an instrument question again. All five agree to 0.01 pt.

---

## 6. What I did not do

- **No Google measurement of my own.** Every "ren x1" and every per-line delta above is a Google export measured by
  an earlier run and recorded in `FINDINGS/` or `ATTEMPTS.json`; it is labelled RECORDED GOOGLE wherever it appears.
  The 5-store/48-store counts and both before/after rows are read from `benchmarks/gverify/` and
  `RATCHET-GOOGLE.json` — the Google-measured stores — and from nothing else.
- **No LibreOffice number**, by instruction: the proxy is blind to 75 % of this class
  (`60_text_column_right_edge-B-025500-a3f1.md`), so it would have been a number that describes nothing.
- **No engine change, no instrument change, no patch.** `app/` is untouched; the corpus, the JDK and the compiled
  engine live under `/scratch/work` and are not committed.
- **No probe `.docx` pushed** (`probe-docx.sh` publishes to a public branch; this slot may commit one file).
- **The 43 co-failing documents were not re-measured.** Their `60` is not their blocker, and this file says so
  rather than implying the class is 48 worth of clean documents. It is 5 clean documents and 17.1 of fractional
  leverage.
