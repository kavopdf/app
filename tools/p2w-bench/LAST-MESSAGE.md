# P2W Fixer - Run Report

**21 Dec 2026 · slot 07:57 → running IST · 43 min**

## Stage, and the two numbers that decide it

| | |
|---|---:|
| **Stage** | **B - pending.** Both refusal counts are 0, so the pending list is the work |
| **Google refused (page count)** | **0 of 244** |
| **LibreOffice refused (page count)** | **0 of 244** |
| Pending | **184** (`pending.py`: 157 closeable by a patch, 0 blocked on a Google measurement, 27 with no verdict) |

## Clean count, both renderers, Google first - and both counts, on this engine and across all engines

`OWNERSHIP.md` 4g, added by the user on 21 Dec: two clean counts, always both, never one.

| | on the engine in the tree | across all engines |
|---|---:|---:|
| **Google clean, every applicable check** | **21 of 244** (244 of 244 records current) | **21 of 244** (no stale row in the store) |
| **LibreOffice clean, every applicable check** | **70 of 244** (244 of 244 records current) | **70 of 244** (no stale row in the store) |

The two pairs are equal because every record is current on this engine - 26 Google and 234 LibreOffice
carry the engine stamp itself, and the rest are current on the byte proof (`word/document.xml` is the
hash this build emits) that `gverify._record_current()` accepts. The LibreOffice side is the weaker
evidence of the two: its 234 rows carry no `docxml` at all, so they are current on the engine stamp
alone and a byte proof for them does not exist yet.

| | |
|---|---:|
| 1 check from clean | **47** documents, and all 47 fail the same check, `18_displacement` |
| 2 checks from clean | 49 documents |
| 3 or more | 127 documents |
| Check-instances passing | **9785 of 10637** (92.0%) on 244 documents |

## Patches in hand, and what landed

| | |
|---|---|
| **Landed** | `c892f1ca9` - `report.py`'s distance-to-clean now imports `gverify._record_current()` instead of re-implementing half of it |
| Attempted, **reverted** | the pre-table spacer arm (attempt 30 on `18_displacement`), 2 documents worse |
| Engine changes | **0** - the tree's engine is still `52aee07e3fb0f26f` |
| Rows closed | 0. `regression:07_stamp_over_table` went 1 attempt → 2 of 5 |
| Attempts recorded | 1 (`regression:07_stamp_over_table`), plus the class attempt written into the finding |

### The patch that landed, and the number it fixes

`gverify.py --report` printed **"244 of 244 current against the engine in the tree
(52aee07e3fb0f26f)"**. `report.py` printed **"1 check from clean: 3 · 2 checks: 2 · 3 or more: 13"**
in the same minute, off the same store. `report.py` compared each record's `engine` string to the
tree's; only 26 of 244 records carry that stamp and 218 are current on the byte proof
(`word/document.xml` is the hash this build emits) that `gverify._record_current()` accepts. So the
47 documents that are one check from clean were **invisible in the one number a run reads to choose
its work**. It now reads **47 / 49 / 127**, and 47 + 49 + 127 = 223 failing + 21 clean = 244.

`regress.py --check`: **PASS**. Debt **170**, unchanged - no document joined or deepened it.

## What was tried, and what it measured

**The measurement that opened the attempt.** Google's own verdicts, not a reading of the code: on
`16_right_aligned_amounts_txtpos` the first data row is already out by a rigid **+11.26 pt** and the
growth after that is only **+0.46 pt per row**; on `22_invoice_four_columns_txtpos`, **+14.83** at the
top and **+20.17** at the bottom. A rigid offset at the top of a table is a line above the table, not
a row height. `11.26 pt` is one line of 9 pt text, and the only construct above those tables that the
page did not draw is the pre-table spacer paragraph (`DocxWriter.java:9184-9200`, gap split 70/30
between `w:before` and `w:line`).

**Three forms, measured in Google through the real Drive loop, on three documents first:**

| form | 16_right | 22_invoice | 73_marksheet |
|:--|--:|--:|--:|
| HEAD | 12.10 | 15.40 | 5.80 |
| a real 1 pt run inside the spacer | 12.10 | 15.40 | 7.90 |
| **`w:line` → 1, `w:before` untouched** | **11.60** | **13.50** | **-0.70, 42/42 CLEAN** |
| `w:line` → 1, the share moved into `w:before` | 13.00 | 15.50 | 4.10 |

The first refutes the paragraph-mark-size hypothesis (no change on two, worse on one). The last
refutes "Google drops the line box" - preserving the gap in the property this writer's own comment
says Google honours 1:1 is worse than doing nothing. The third improves all three.

**The arm, on the whole corpus.** 313 pre-table spacers in **138 of 244** documents, applied as a
`.docx` transform, published as release `arm-spacerline21`, measured on all 244 in Google:

| | |
|---|---:|
| documents carrying a fresh Google verdict from this arm | 144 of the corpus |
| **WORSE** | **2** |
| **BETTER** | **5** |
| SAME | 137 |
| clean, over the 144 measured | 17 → **18** |
| page-count changes | **0** |

`73_marksheet_subject_marks_grade` 41/42 → **42/42** (a document clean). `payslip-label-left-amount-right`
38 → 40. `80_gstin_pan_cin_ifsc_table` 35 → 36. `salary-slip-corporate` 44 → 45.
`gst-invoice-multipage-item-table` 43 → 44. **Worse: `newsletter-3col-header-footer` 40 → 39 and
`314_tender_rfp_boq` 44 → 43, both gaining `59_shape_anchor`.**

**Reverted under OWNERSHIP 4d.** Two documents worse is two too many. The Google and LibreOffice
stores were restored from the byte-identical backup taken before the arm; the tree carries no engine
change and no arm record.

**And the gate I named for the next run does not exist - measured, not assumed.** A second agent was
set on exactly that question and came back negative
(`FINDINGS/21DEC-NO-ANCHORED-DRAWING-PROPERTY-SEPARATES-THE-TWO-59-LOSSES-21DEC-explore.md`). Every
`wp:anchor` in this corpus is `wp:positionV relativeFrom="page"` with an absolute offset - there are
**zero** paragraph-relative vertical anchors, so "an anchored drawing on the table's page" is true on
**127 of the 133** documents that carry a pre-table spacer and cannot separate anything. The two
losses are opposite in geometry: `newsletter-3col-header-footer` has **no pre-table spacer at all**
(six page-fixed shapes below both tables), and `314_tender_rfp_boq` has three spacers with 79 anchors
above the tables. `gst-invoice-multipage-item-table` has the configuration the gate would have
refused and it **dropped** `59_shape_anchor` (43 -> 44). So the arm needs a **per-document
measurement gate**, not a construct predicate - which is what this run's own numbers already said:
safe on 137 of the 144 measured, worth one check on 5.

## The disagreements in this report, and what this run did about them

`OWNERSHIP.md` 4f: a disagreement the report prints is a defect the run resolves, not a line it prints.

| disagreement, as printed | verified from the file | what this run did |
|:--|:--|:--|
| `gate snapshot: taken 2026-12-07 17:06 (327 h ago)` | `GATE-SNAPSHOT.json` holds **68 frozen ids, 29 still in `pending.py`, 39 closed**. It is a WATERMARK, not a cache - `snapshot.py` freezes ids so the gate cannot be outrun, and age is the design working. The age test was the wrong test. | **Fixed.** `report.py` now prints **"29 of 68 frozen row(s) still open"** - the number that actually blocks a new class. |
| `1 check from clean: 3 · 2 checks: 2 · 3 or more: 13` against `gverify --report`'s "244 of 244 current" | `report.py` compared the record's `engine` string to the tree's; only 26 of 244 Google records carry it and 218 are current on the byte proof | **Fixed.** It imports `gverify._record_current()` now: **47 / 49 / 127**, which sums to 223 failing + 21 clean = 244 |
| `gverify-lo engines: 1 engine over the 234 rows that are not this tree's document` | 234 LibreOffice records carry the tree's engine and **no `docxml`**; 10 carry an older engine (`7cef7b3b4a2`) with a `docxml` | **Stated, not fixed.** A byte proof for the LibreOffice half does not exist yet; the 10 stale rows are on an older engine and none of them is clean, so the 70 is not a mix. Writing `docxml` into LO records is what would fix it. |
| `oldest Google stamp: 2026-12-18T08:55:19 (66 h ago)` | the record is current: its `docxml` is the hash this build emits | **Stated, not fixed.** Refreshing the stamp means re-rendering 244 documents in Drive (about 1000 calls) to re-learn what the byte proof already establishes. `gcheck.py` is the tool that would do it, and this run used it for the arm below. |

## What remains, and the honest limits

* **184 pending rows.** 47 of them are the documents that fail only `18_displacement`, and the arm
  above is the closest any attempt has come to them: one clean, five better, two worse.
* **The LibreOffice leg was NOT measured for the arm.** `gcheck.py` drives `collect()`, not
  `collect_lo()`, so the 144 LO records are the verdicts they already had - unchanged, not re-measured.
  The honest statement is "LO not measured for this arm".
* **`very-long-single-column-table` is now the third document whose `word/document.xml` differs
  across two builds of the SAME engine** (`2dde22b3…` at 20 Dec 22:56, `1ac641e8…` at 21 Dec 02:32),
  alongside `330` and `itr`. Every rebuild retires its verdict for no reason.
* **Two sub-agents** ran this slot, and it is in `HANDOFF.json` as `debtA-01`: the debt-attribution
  read, which found the eleven debt rows were *published* at `f8e22bf28`, not caused by it - the
  corpus was rebuilt at `a22c9afe3` and only 2 documents moved into it. The rest of the run is this
  run's own measurement.

## Numbers this report is written against

| | |
|---|---:|
| Google clean / LibreOffice clean | 21 / 70 of 244 |
| Google refused / LibreOffice refused | 0 / 0 of 244 |
| Pending | 184 |
| Debt frozen | 170 |
| Engine in the tree | `52aee07e3fb0f26f` |
| Commits this run | 1 (`c892f1ca9`) |
| `regress.py --check` | PASS |

---

## The tool's own report, verbatim

`python3 tools/p2w-bench/report.py`, run after both fixes above. Every row this run's tables quote is in here.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 127 documents |

## Progress

| Check-instances passing | **9785** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-18T08:55:19 (66 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: 29 of 68 frozen row(s) still open (taken 2026-12-07 17:06) vs the watermark is what blocks a new class, and it is not clear |
| Restamp proof | 158 restamped row(s), and 158 of them carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:30 | **reverted** | None/None | attempt 2: went at 18_displacement from ABOVE the table, not from the row height. Google's own verdict on 16_right_aligned shows the first data row already out by a rigid +11.26 pt and only +0.46/row after - a line above the table, not a row. The pre-table spacer (DocxWriter.java:9184-9200, before+l |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>
>
> **The row rung is a per-renderer trade, and that is a measurement, not a suspicion.**
>
> The rung exists because Google lays a declared `w:trHeight` one 15-twip bucket ABOVE the
> declaration, so the writer declares 10 tw less and Google lands on the page's pitch. LibreOffice
> lays the declaration exactly, so on every document whose LO layout is already right the rung is a
> 0.5 pt-per-row cost paid to Google. Attempt 2 (`laidTw → round(d/15)*15`) moved 72 documents and
> read WORSE 26 / BETTER 30 / SAME 15; it was reverted and nobody established why.
>
> Attempt 1's three data points say why, and the arithmetic is exact: the bucket above is the row's
> own RULE. `laid(d) = round((d + borderTw)/15)*15`, `borderTw` = 15 ruled, 0 unruled — and for a
> ruled row that is algebraically HEAD's law. Attempt 2 applied the unruled form to ruled rows too,
> lowering every ruled row by one bucket. Built with `t.ruled` threaded to all three `rungRepairs()`
> call sites, the law moved **46 of 244** (attempt 2 moved 72) and the row landed on **4.21**,
> exactly attempt 1's prediction from Google's own export. **The law is real.** It is also not
> landable: the eight unruled documents it broke are identical to the hundredth to the eight
> attempt 2 broke (payslip 9.27 → 31.07, 74_balance_sheet 0.23 → 18.15, 71_invoice 11.19 → 23.02,
> 36_embedded 0.01 → 11.47, 80_gstin 5.41 → 15.95, 52_one_cm 0.01 → 7.68, 42_table_coloured
> 0.00 → 7.15, 79_inr 2.12 → 8.87). **The border term diagnoses attempt 2 and does not rescue it.**
>
> Narrowed to the one case where withholding the rung is not a trade — an unruled row declared
> exactly at the page's pitch, which both renderers lay at the pitch — it moved **21 of 244** and
> still read **WORSE 5 / BETTER 13 / SAME 3**. `03_stamp_vertical_90deg` (22.64 → **34.45**) and
> `71_invoice_space_aligned_no_rules` (11.19 → **23.02**) block it. The informative one is
> `03_stamp_vertical_90deg`: it is worse under the *narrowed* law than under the *wide* one, so the
> predicate "declared exactly at the page's pitch" is true on rows that did have an overshoot after
> all. The only quantity that decides it is `pitchTwHere`, and it is an estimate read off the page.
>
> **Conclusion for the next run: do not rebuild either form.** What would land is a gate on the
> page's pitch being MEASURED rather than estimated.
>
> **And do not expect the rung to close this row even if it lands.** At 4.21 the row is still above
> its 3.89 baseline and still fails `04_chars_missing`, `13_text_colours`, `18_displacement`,
> `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` in Google. Its stamp is a
> `wps:txbx` at 7 degrees and Google's export of this document contains **no stamp text at all** on
> either build — measured on both exports this run.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 07:34** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `debtA-01` | read the 20DEC debt finding and bisect which of a0fb | 08:31 | - | - |
| `18_dB-01` | asked for the construct gate the reverted spacer arm | 08:40 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 07:57 → running · 43 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 23 |
| Longest silence | **24.5 min** — from 08:05:24, after `measuring the 18_displacement rigid offset above tables; testing the o` |
| Silences over 2 min | 4 |
| Time with no tool call | **38 min of 43 = 90%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `######` |
| fix - diagnose and change the engine | **24 min** | `#############` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `###` |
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
