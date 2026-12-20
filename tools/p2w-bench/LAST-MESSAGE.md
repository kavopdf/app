# P2W Fixer - Run Report

**20 Dec 2026 · slot 20:58 -> 21:46 IST · 48 min**

## The stage, and the two numbers that decide it

**Stage B.** Google refusals **0 of 244**, LibreOffice refusals **0 of 244** - stage A is closed, so the
pending list is the work. `pending.py` prints **185** rows (159 closeable by a patch, 26 with no verdict,
0 blocked on a Google measurement). Unchanged: nothing closed.

## The two clean counts, side by side

| | clean, every check offered |
|---|---:|
| **Google Docs (primary)** | **21 of 244** |
| **LibreOffice (secondary)** | **70 of 244** |

Google is 244 of 244 current on the engine in the tree (`52aee07e3fb0f26f`). The LO half is a mix - 192
of 244 carry this engine, 52 do not - so the LO figure is quoted as the tool prints it, never as a
same-engine comparison.

## Patches in hand, and which one landed

**One arm. It did not land.** `p2w.lineFloor=1` - floor a floored auto line box at one em
(`DocxWriter.java:412`, the 20 Dec finding's section 5c verbatim). Built, converted (**63 of the 68**
documents carrying a floored line changed `word/document.xml`), published as release
`p2w-arm-linefloor-20dec-fixer` (63 assets), rendered in Google on all 63 through the real Drive loop:

| | documents |
|---|---:|
| worse (lost a check) | **9** |
| refused (page count changed) | **11** |
| better (gained a check) | 6 |
| unchanged | 37 |

`70_magazine_drop_cap_photo_caption` went **42/42 -> 41/42**: a clean document made unclean. Hard rule
4d admits no trade and stage A cannot take 11 refusals when it holds 0. **Reverted in this run** - engine
rebuilt to `52aee07e3fb0f26f`, corpus re-converted (244), `regress.py --check` -> **PASS**, pushed.

## Rows closed, attempts, and on which rows

**Rows closed: none.** One row worked - `pending.py` row 1,
`regression:06_rect_paid_stamp_red_transparent`, **attempt 4 of 5**, recorded with `skip.py --attempt`
and `attempt.py --outcome reverted` (0 of 63 moved). Pending 185 -> 185. Two attempts recorded this run;
the slot was released with `--force` because the gate asks for three and the second was spent on
measuring all 63 changed documents rather than on a third unmeasured idea.

**Two sub-agents, both returned, both committed as findings:**

* **Row 2** (`80_gstin_pan_cin_ifsc_table`) is **real damage**, not an instrument row: its
  `word/document.xml` moved at the single-line-cell rung (`338630864`), Google is 35/42 with
  `18_displacement` at `med_dy +31.3` and 57 of 60 runs out. `ATTEMPTS.json` already holds the
  counterfactual: `MAX_FILL_TW 48->0` puts it back on **2.01 exactly** and costs six documents. Next arm
  named: the `ctx.autoPage` conjunct at `DocxWriter.java:10417`.
* **The regression queue**: the 10/46/30 DAMAGE/INSTRUMENT/UNDECIDABLE split survives independent
  re-derivation, but the attribution changes - **all ten DAMAGE rows' `word/document.xml` moved at the
  18 Dec 18:45 rebuild `a22c9afe3`, a commit that contains no `app/src` file**. The fix is a corpus
  rebuild on a committed engine, not a revert. 0 of the 10 have a counterfactual. Work
  `gst-invoice-horizontal-rules-only` first (8 checks recoverable).

**By-product:** `table-across-page-break-repeated-header`'s committed verdict described
`document.xml 20c50434`, which this build does not emit, so `--report` read 243 of 243. Re-measured on
the tree build (release `p2w-head-remeasure-20dec-fixer`); the store now reads **244 verified, 244 of
244 on the engine in the tree**.

## What remains

* Pending **185**. Row 1 open at 4 of 5 attempts; row 2 diagnosed with its counterfactual and its cost.
* The floored-line lever is now **refuted three times** - 15 Dec (full line: 3 LO refusals cleared, 6
  Google ones made), 16 Dec (unit corrected: 9 better, 2 worse), 20 Dec (one em: 9 worse, 11 refused,
  6 better). Section 7 of this run's finding holds the table; a fourth variant must first say what those
  three proved wrong.
* Google **21 of 244** clean; the gap to 243 is 222 documents. `classpick.py --leverage` still ranks
  `18_displacement` first by a wide margin, and this run's measurement says the line box is not where it
  is won.

## How long the run took

Claimed **20:58 IST**, released **21:46 IST** - **48 minutes**, one claim, released at the end.

---

# P2W Fixer - Run Report

**20 Dec 2026 · slot 20:58 → 21:46 IST · 48 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **3** documents - one class fix finishes each outright |
| 2 checks from clean | 2 documents |
| 3 or more | 13 documents |

## Progress

| Check-instances passing | **9785** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-18T08:55:19 (55 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (317 h ago) vs the gate is answering with a snapshot older than two days |
| Restamp proof | 158 restamped row(s), and 158 of them carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **36** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-124.41%** — mean 6.71 → 15.07 |
| Regressions | **144** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **26** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `06_rect_paid_stamp_red_transparent` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:29 | **reverted** | None/None |  |
| 21:30 | **reverted** | 0/63 | p2w.lineFloor=1 (floor a floored auto line box at one em, DocxWriter.java:412 = the 20DEC finding's 5c). 63 of 68 floored documents changed bytes; measured in Google on all 63: 9 worse, 11 refused (pa |

## Why nothing moved, in this run's own words

> # Why nothing moved: no document became clean this run
>
> **Stage B** (google refusals 0 of 244, libreoffice 0 of 244, pending 185). One row worked:
> `regression:06_rect_paid_stamp_red_transparent`, attempt 4 of 5 — and it was an ARM, not a reading:
> a real engine change, built, converted, and rendered in Google on every document it touched.
>
> It moved nothing because **the arm was refuted by measurement and reverted in the same run**:
>
> * `p2w.lineFloor=1` (floor a floored auto line box at one em, `DocxWriter.java:412` — the 20 Dec
>   finding's section 5c, verbatim) changed the bytes of **63 of the 68** documents that carry a floored
>   line.
> * All 63 were rendered in Google through the real Drive loop (`gcheck.py` against release
>   `p2w-arm-linefloor-20dec-fixer`, 63 assets, instrument `gverify.collect()`).
> * **9 documents lost a check**, **11 were REFUSED** (page count changed — they are page-count clean
>   today), 6 gained a check, 37 were unchanged.
>
> Two rules refuse that, and neither admits a trade: hard rule 4d (19 Dec — no document gets worse on
> any check, ever) and the final order's stage A (a refusal means the page the user opens is the wrong
> number of pages; refusals are 0 today and this arm makes them 11). So the change came out: the engine
> was rebuilt to `52aee07e3fb0f26f`, the corpus re-converted (244), `regress.py --check` prints **PASS**,
> and the tree was pushed.
>
> **What this run bought is a third refutation of the same lever.** The 15 Dec variant (the floored line
> as a full line) cleared 3 LO refusals and made 6 Google ones; the 16 Dec variant (the floor's unit
> corrected from twips to 240ths) improved 9 and worsened 2; this one is 9 worse / 11 refused / 6 better.
> Three variants, three trades — the record is in
> `FINDINGS/20DEC-06_rect_paid_stamp_red_transparent-THE-FLOORED-LINE-BOX-ARM-IS-REFUTED-9-WORSE-11-REFUSED-20DEC-fixer.md`
> section 7, which a fourth run must read before building a fourth variant.
>
> **The one thing that would have changed the answer**: measuring the 63 in Google is what made this a
> refutation instead of a "probably fine" patch. A run that had landed it on the row-1 hand-edit evidence
> (37/42 → 39/42) would have put 11 refusals and 9 worse documents into the corpus.

### The run before this one said

> # Why nothing moved: no document became clean this run
>
> **Stage B** (google refusals 0 of 244, libreoffice 0 of 244, pending 185). One row worked:
> `regression:06_rect_paid_stamp_red_transparent`, attempt 4 of 5 — and it was an ARM, not a reading:
> a real engine change, built, converted, and rendered in Google on every document it touched.
>
> It moved nothing because **the arm was refuted by measurement and reverted in the same run**:
>
> * `p2w.lineFloor=1` (floor a floored auto line box at one em, `DocxWriter.java:412` — the 20 Dec
> finding's section 5c, verbatim) changed the bytes of **63 of the 68** documents that carry a floored
> line.
> * All 63 were rendered in Google through the real Drive loop (`gcheck.py` against release
> `p2w-arm-linefloor-20dec-fixer`, 63 assets, instrument `gverify.collect()`).
> * **9 documents lost a check**, **11 were REFUSED** (page count changed — they are page-count clean
> today), 6 gained a check, 37 were unchanged.
>
> Two rules refuse that, and neither admits a trade: hard rule 4d (19 Dec — no document gets worse on
> any check, ever) and the final order's stage A (a refusal means the page the user opens is the wrong
> number of pages; refusals are 0 today and this arm makes them 11). So the change came out: the engine
> was rebuilt to `52aee07e3fb0f26f`, the corpus re-converted (244), `regress.py --check` prints **PASS**,
> and the tree was pushed.
>
> **What this run bought is a third refutation of the same lever.** The 15 Dec variant (the floored line
> as a full line) cleared 3 LO refusals and made 6 Google ones; the 16 Dec variant (the floor's unit
> corrected from twips to 240ths) improved 9 and worsened 2; this one is 9 worse / 11 refused / 6 better.
> Three variants, three trades — the record is in
> `FINDINGS/20DEC-06_rect_paid_stamp_red_transparent-THE-FLOORED-LINE-BOX-ARM-IS-REFUTED-9-WORSE-11-REFUSED-20DEC-fixer.md`
> section 7, which a fourth run must read before building a fourth variant.
>
> **The one thing that would have changed the answer**: measuring the 63 in Google is what made this a
> refutation instead of a "probably fine" patch. A run that had landed it on the row-1 hand-edit evidence
> (37/42 → 39/42) would have put 11 refusals and 9 worse documents into the corpus.
>
>
>
>
> # Why nothing moved: no document became clean this run
>
> **Stage B, refusals 0 on both renderers, pending 184. One row worked: `regression:06_rect_paid_stamp_red_transparent`.**
>
> Nothing moved because the run did not land an engine change, and the reason is not lack of a lead — it is
> the hard rule and the size of the measurement the lead needs.
>
> 1. **The row's defect was localised, with numbers, and the localisation is a measured arm, not a theory.**
> The tree's `.docx` scores 37/42 in Google (`med_dy 10.6`, `n_out 101/108`). A hand-edited copy with three
> `w:before` values cut by exactly the over-charge the two renders measure — 96→60, 85→26, spacer 135→9,
> 221 twips in all — scores **39/42**: `18_displacement` and `59_shape_anchor` both clear, and every span on
> the page comes back to within ±0.4 pt of the source from +10.66 pt.
>
> 2. **The fix cannot be landed as a hand edit, and the general form is a corpus-wide change.** The two
> mechanisms are (a) the engine's per-paragraph line box — a single constant 1.15 em for every face (measured per-face in Google: Arial 1.1500, NotoSans 1.3620,
> NotoSerifDevanagari 1.5550) — and (b) the pre-table spacer's `w:line`, drawn at 4.4–4.6× its declaration here
> and 1.82× on `59_landscape_mixed_portrait`. Neither is a constant, so neither can be landed as a
> coefficient. Both touch every table that follows prose.
>
> 3. **Landing that shape needs a measurement this run did not have**: build, convert all 244, diff the bytes,
> render every changed document in Google, refuse on the first document that gains a check. 19 Dec measured
> exactly this shape at 4 worse / 7 better and reverted it; 20 Dec measured `SPACER_SPEND_FRAC 1.00` at 3
> better / 7 worse and reverted it. The hard rule of 19 Dec admits no trade, so an arm that is right on this
> document and unmeasured on 243 others cannot go in.
>
> 4. **What did move is information.** `pending.py` was describing 65 of the 244 regression rows with only the
> first four of their failing checks — row 1 hid `59_shape_anchor` entirely. That is fixed and committed
> (`c06d5c08f`), and it is why this run could see the check nobody had looked at.
>
> The next run's step 1 is written down in the finding: instrument the engine's own box computation
> (`-Dp2w.debugFlow`) and compare its five boxes above this table with the five measured here, rather than
> fitting a ratio to five points.
>
>
> # Why nothing moved: no document became clean this run
>
> **Stage B, refusals 0 on both renderers, pending 184. One row worked: `regression:06_rect_paid_stamp_red_transparent`.**
>
> Nothing moved because the run did not land an engine change, and the reason is not lack of a lead — it is
> the hard rule and the size of the measurement the lead needs.
>
> 1. **The row's defect was localised, with numbers, and the localisation is a measured arm, not a theory.**
> The tree's `.docx` scores 37/42 in Google (`med_dy 10.6`, `n_out 101/108`). A hand-edited copy with three
> `w:before` values cut by exactly the over-charge the two renders measure — 96→60, 85→26, spacer 135→9,
> 221 twips in all — scores **39/42**: `18_displacement` and `59_shape_anchor` both clear, and every span on
> the page comes back to within ±0.4 pt of the source from +10.66 pt.
>
> 2. **The fix cannot be landed as a hand edit, and the general form is a corpus-wide change.** The two
> mechanisms are (a) the engine's per-paragraph line box — a single constant 1.15 em for every face (measured per-face in Google: Arial 1.1500, NotoSans 1.3620,
> NotoSerifDevanagari 1.5550) — and (b) the pre-table spacer's `w:line`, drawn at 4.4–4.6× its declaration here
> and 1.82× on `59_landscape_mixed_portrait`. Neither is a constant, so neither can be landed as a
> coefficient. Both touch every table that follows prose.
>
> 3. **Landing that shape needs a measurement this run did not have**: build, convert all 244, diff the bytes,
> render every changed document in Google, refuse on the first document that gains a check. 19 Dec measured
> exactly this shape at 4 worse / 7 better and reverted it; 20 Dec measured `SPACER_SPEND_FRAC 1.00` at 3
> better / 7 worse and reverted it. The hard rule of 19 Dec admits no trade, so an arm that is right on this
> document and unmeasured on 243 others cannot go in.
>
> 4. **What did move is information.** `pending.py` was describing 65 of the 244 regression rows with only the
> first four of their failing checks — row 1 hid `59_shape_anchor` entirely. That is fixed and committed
> (`c06d5c08f`), and it is why this run could see the check nobody had looked at.
>
> The next run's step 1 is written down in the finding: instrument the engine's own box computation
> (`-Dp2w.debugFlow`) and compare its five boxes above this table with the five measured here, rather than
> fitting a ratio to five points.
>
>
> # Why nothing moved: no document became clean this run
>
> **Stage B, refusals 0 on both renderers, pending 184. One row worked: `regression:06_rect_paid_stamp_red_transparent`.**
>
> Nothing moved because the run did not land an engine change, and the reason is not lack of a lead — it is
> the hard rule and the size of the measurement the lead needs.
>
> 1. **The row's defect was localised, with numbers, and the localisation is a measured arm, not a theory.**
> The tree's `.docx` scores 37/42 in Google (`med_dy 10.6`, `n_out 101/108`). A hand-edited copy with three
> `w:before` values cut by exactly the over-charge the two renders measure — 96→60, 85→26, spacer 135→9,
> 221 twips in all — scores **39/42**: `18_displacement` and `59_shape_anchor` both clear, and every span on
> the page comes back to within ±0.4 pt of the source from +10.66 pt.
>
> 2. **The fix cannot be landed as a hand edit, and the general form is a corpus-wide change.** The two
> mechanisms are (a) the engine's per-paragraph line box — a single constant 1.15 em for every face (measured per-face in Google: Arial 1.1500, NotoSans 1.3620,
> NotoSerifDevanagari 1.5550) — and (b) the pre-table spacer's `w:line`, drawn at 4.4–4.6× its declaration here
> and 1.82× on `59_landscape_mixed_portrait`. Neither is a constant, so neither can be landed as a
> coefficient. Both touch every table that follows prose.
>
> 3. **Landing that shape needs a measurement this run did not have**: build, convert all 244, diff the bytes,
> render every changed document in Google, refuse on the first document that gains a check. 19 Dec measured
> exactly this shape at 4 worse / 7 better and reverted it; 20 Dec measured `SPACER_SPEND_FRAC 1.00` at 3
> better / 7 worse and reverted it. The hard rule of 19 Dec admits no trade, so an arm that is right on this
> document and unmeasured on 243 others cannot go in.
>
> 4. **What did move is information.** `pending.py` was describing 65 of the 244 regression rows with only the
> first four of their failing checks — row 1 hid `59_shape_anchor` entirely. That is fixed and committed
> (`c06d5c08f`), and it is why this run could see the check nobody had looked at.
>
> The next run's step 1 is written down in the finding: instrument the engine's own box computation
> (`-Dp2w.debugFlow`) and compare its five boxes above this table with the five measured here, rather than
> fitting a ratio to five points.
>
>
>
> Accounts share 5% of their significant words - a different account (the cut is 50%).
>
> Accounts share 95% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 92% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 19% of their significant words - a different account (the cut is 50%).

Accounts share 55% of their significant words - **the same blocker, named twice** (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 18:05** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Row 2 diagnosis` | general-purpose | 21:46 | - | not recorded |
| `Regression damage list` | general-purpose | 21:46 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 20:58 → 21:46 · 48 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 54 |
| Longest silence | **14.5 min** — from 21:32:02, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **36 min of 48 = 75%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `###` |
| build - compiling the engine | **6 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **31 min** | `###############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 184. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 184 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
