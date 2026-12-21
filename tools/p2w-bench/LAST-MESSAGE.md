# P2W Fixer - Run Report

**21 Dec 2026 · slot 07:02 → 07:40 IST · 37 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **3** documents - one class fix finishes each outright |
| 2 checks from clean | 2 documents |
| 3 or more | 13 documents |

## Progress

| Check-instances passing | **9740** of 10590 (92.0%) on 243 documents |
| Check-instances still failing | **850** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify engines: 1 engine over the 1 row(s) that are not this tree's document vs 243 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-18T08:55:19 (65 h ago) vs the oldest verdict in the store is a day or more old |
| Restamp proof | 158 restamped row(s), and 158 of them carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:31 | **reverted** | None/None | attempt 4: the border-aware rung law (laid(d)=round((d+borderTw)/15)*15) built as a law moves 46 docs WORSE 19 / BETTER 20 / SAME 7 in LO; narrowed to unruled rows declared exactly at the page pitch moves 21 docs WORSE 5 / BETTER 13 / SAME 3. Row 6.84 -> 4.21 both legs, but 03_stamp_vertical_90deg 2 |
| 07:39 | **lead** | 0/47 | CLASS SPLIT, measured read-only from benchmarks/gverify/*.json, no engine change: 47 documents fail exactly one Google check and it is 18_displacement, which alone is the whole of the gap between 21 clean documents and the next 47. Of the 47, 35 carry a table and w:trHeight, 0 carry wps:txbx, med_dy |

## Why nothing landed, in this run's own words

**The row rung is a per-renderer trade, and that is a measurement, not a suspicion.**

The rung exists because Google lays a declared `w:trHeight` one 15-twip bucket ABOVE the
declaration, so the writer declares 10 tw less and Google lands on the page's pitch. LibreOffice
lays the declaration exactly, so on every document whose LO layout is already right the rung is a
0.5 pt-per-row cost paid to Google. Attempt 2 (`laidTw → round(d/15)*15`) moved 72 documents and
read WORSE 26 / BETTER 30 / SAME 15; it was reverted and nobody established why.

Attempt 1's three data points say why, and the arithmetic is exact: the bucket above is the row's
own RULE. `laid(d) = round((d + borderTw)/15)*15`, `borderTw` = 15 ruled, 0 unruled — and for a
ruled row that is algebraically HEAD's law. Attempt 2 applied the unruled form to ruled rows too,
lowering every ruled row by one bucket. Built with `t.ruled` threaded to all three `rungRepairs()`
call sites, the law moved **46 of 244** (attempt 2 moved 72) and the row landed on **4.21**,
exactly attempt 1's prediction from Google's own export. **The law is real.** It is also not
landable: the eight unruled documents it broke are identical to the hundredth to the eight
attempt 2 broke (payslip 9.27 → 31.07, 74_balance_sheet 0.23 → 18.15, 71_invoice 11.19 → 23.02,
36_embedded 0.01 → 11.47, 80_gstin 5.41 → 15.95, 52_one_cm 0.01 → 7.68, 42_table_coloured
0.00 → 7.15, 79_inr 2.12 → 8.87). **The border term diagnoses attempt 2 and does not rescue it.**

Narrowed to the one case where withholding the rung is not a trade — an unruled row declared
exactly at the page's pitch, which both renderers lay at the pitch — it moved **21 of 244** and
still read **WORSE 5 / BETTER 13 / SAME 3**. `03_stamp_vertical_90deg` (22.64 → **34.45**) and
`71_invoice_space_aligned_no_rules` (11.19 → **23.02**) block it. The informative one is
`03_stamp_vertical_90deg`: it is worse under the *narrowed* law than under the *wide* one, so the
predicate "declared exactly at the page's pitch" is true on rows that did have an overshoot after
all. The only quantity that decides it is `pitchTwHere`, and it is an estimate read off the page.

**Conclusion for the next run: do not rebuild either form.** What would land is a gate on the
page's pitch being MEASURED rather than estimated.

**And do not expect the rung to close this row even if it lands.** At 4.21 the row is still above
its 3.89 baseline and still fails `04_chars_missing`, `13_text_colours`, `18_displacement`,
`45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` in Google. Its stamp is a
`wps:txbx` at 7 degrees and Google's export of this document contains **no stamp text at all** on
either build — measured on both exports this run.

## What this run changed in the pipeline itself

* **`tools/p2w-bench/docx-moved.py` (new).** `corpus-changed.py --record` answers "what moved" by
  REWRITING `benchmarks/DOCX-HASHES.json`, which destroys the baseline for the build before it.
  This run hit that trap: it took a filesystem snapshot as its "HEAD" baseline after the candidate
  had already been converted into it, compared candidate against candidate, and read **7 documents
  moved where the truth was 46**. `docx-moved.py` writes nothing, hashes `word/document.xml`
  against the committed manifest and prints the difference. It reads **0 of 244** on the restored
  tree, which is also the proof the revert is complete.
* **A bookkeeping error, found and corrected.** The same attempt was recorded twice — once by
  `skip.py --attempt` and once by `attempt.py` — which pushed row 1 to 5 of 5 and SKIPPED it on
  bookkeeping rather than on work. The duplicate entry was removed, the count returned to 4 of 5
  OPEN, and `ATTEMPTS.json` carries a `_correction` field saying so.
* **One finding**, `FINDINGS/21DEC-THE-RUNG-IS-A-PER-RENDERER-TRADE-AND-NO-FORM-OF-IT-LANDS-21DEC-fixer.md`,
  with both builds' full verdict tables.

## The number this run found that is bigger than the row it was given

Read from `benchmarks/gverify/*.json`, 244 verdicts, not from memory:

| | |
|---|---:|
| documents failing **exactly one** Google check, and it is `18_displacement` | **47** |
| documents failing `18_displacement` at all | **157** |
| documents clean in Google today | 21 |
| **so this one check is the whole of the gap between 21 clean documents and the next 47** | |

**46 of those 47 are in `pending.py`'s own list**, so the queue does reach them — but as 46 separate
document rows, each needing the same check fixed. `18_displacement` itself is **SKIPPED**
(`skip.py --status`: "reached 3 attempts without closing (skip.py limit)"; its `ATTEMPTS.json`
record holds 28 attempts, parked 06 Dec on "no progress in the last 12 attempts"). `report.py`'s
own rotation row says `18_displacement` and records that this run took a row by hand instead.

This is stated as a measurement, not as a change of order. Stage B's order is `pending.py`'s order
and this run did not deviate from it. But no other single check is worth 47 documents, and a run
that closes 46 document rows one at a time without the class will spend 46 attempts to learn what
one class attempt learns.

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
| `regr-01` | regrA-02: Google Drive probe of a wide single-cell f | 07:34 | - | - |
| `regr-02` | regrC-01: asked to split the 47 one-check 18_displac | 07:38 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 07:02 → 07:40 · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 75 |
| Longest silence | **14.3 min** — from 07:14:22, after `corpus-slice: 20 of 177 converted` |
| Silences over 2 min | 4 |
| Time with no tool call | **26 min of 37 = 73%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `######` |
| build - compiling the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **22 min** | `##############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage: B — the pending list.** Google refused **0 of 243**, LibreOffice refused **0 of
244**, pending **183**. Both read from the tools this run.

READ FIRST: `FINDINGS/21DEC-THE-RUNG-IS-A-PER-RENDERER-TRADE-AND-NO-FORM-OF-IT-LANDS-21DEC-fixer.md`.
It carries both verdict tables and the conclusion: **the row rung is a per-renderer trade and no
unconditional form of it can satisfy OWNERSHIP 4d.** Do not rebuild `round(d/15)*15` and do not
rebuild the border-aware form.

ROW 1 `regression:14_stamp_chars_positioned_td` is at **4 of 5, OPEN**. One attempt left, and it
must be a different approach from all four already tried: the flat law, the border-aware law, the
narrowed border law, and the floating table (`w:tblpPr`, which this run's predecessor measured
WORSE 7 / BETTER 1 / SAME 18 and reverted). What is left on that row is not the rung — it is the
stamp: a `wps:txbx` at 7 degrees that Google exports with no text layer at all.

Then `pending.py` row 2, `regression:07_stamp_over_table` at 1 of 5 — and this run measured that
the narrowed border law takes it **4.05 → 2.80**, so its rung is the same defect.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
