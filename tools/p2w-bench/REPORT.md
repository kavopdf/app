# Fixer report - 2026-12-28 23:00

```
# P2W Fixer - Run Report

**28 Dec 2026 · slot 23:00 → 23:41 IST · 40 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | d18f7d0f42813e8d |
| Age of that measurement | 246 min |
| Clean across **all** engines | **30** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **53** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9873** of 10639 (92.8%) on 244 documents |
| Check-instances still failing | **766** |
| Kept attempts vs documents clean | **49** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 0 were scored on the check code in the tree (sha1:7f52ee3e2); the other -30 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (31 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **34** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.44%** — mean 6.71 → 14.67 |
| Regressions | **142** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:33 | **reverted** | 0/244 | attempt 47: arm15 in the ENGINE as a paragraph-level w:pBdr/w:bottom on each cell's last paragraph, every row but the last, with tblBorders/insideH set to nil - SCOPED by row slack (applied only where a majority of rows hold their measured cell baseline within 20 pt of the row's bottom rule; 402_cal |
| 23:46 | **reverted** | 4/244 | attempt 48 (same run as the unscoped arm; the ledger's attempt 47 was the row-slack-scoped arm from the 23:00 slot): arm15 as paragraph-level w:pBdr/w:bottom (sz 4, 9B9B9B, space 0) on every cell's last paragraph, every row but the last, wherever tblBorders/insideH is drawn, insideH LEFT DRAWN (atte |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> The refusal gate is clear on both renderers (0 refused of 244 on Google, 0 of 244 on LibreOffice) and the frozen snapshot is clear (68 frozen, 0 still open), so this run was in Stage C. The one class with leverage is `18_displacement`: 206 documents fail it, 100.3 clean documents of leverage, and every other check's leverage is 0 - the ceiling is 38 of 244 while it is skipped.
>
> The previous run refuted the cell-border form of the arm (attempt 46: insideH -> per-cell w:tcBorders, inert on all 82 documents) and named the paragraph-level form as the next arm. This run built that in the engine: tblBorders/insideH written nil, and a w:pBdr/w:bottom on the last paragraph of every cell in every row but the last, at the table's own insideH weight and colour. It also built the scope the first sub-agent's measurement demanded: the arm fires only where a majority of a table's rows hold their measured cell baseline within 20 pt of the row's bottom rule. 402_calendar_month_grid (median slack 32.56 pt, the largest in the insideH population) was skipped exactly as designed and keeps its 59_shape_anchor; table-with-no-header-row (6.14 pt) took the arm.
>
> It does not work. Engine 166db4d8d5a8bc38, 244 of 244 reconverted, 84 of 244 word/document.xml moved. Ten of the 25 changed solo-18 documents were measured in Google (release p2w-att47b-28dec, suffix att47b-28dec): 0 gained, 3 LOST a check - 320_balance_sheet_statutory gained 25_invisible_text, 325_demat_holdings_statement gained 59_shape_anchor, 381_incident_report_timeline gained 25_invisible_text. The displacement itself barely moved (301 n_out 86 -> 79, 303 37 -> 37, 320 72 -> 72, 325 82 -> 80) and no document became clean. Because the scope worked and the cost stayed, the cost is not the row geometry: the paragraph-border form is not a free replacement for insideH in the engine at this scope. Recorded as attempt 47, reverted, 0 of 244 moved; the class is skipped again at 47 attempts of 10.
>
> The second sub-agent measured what the 26 solo-18 documents' failure actually is, which is the number that says how much is left in this class: 949 of the 988 stored out-runs are table-body drift, 9 of the 26 also carry a page-footer tail no table-border change touches, and only 6 have all out-runs under 30 pt. So even a perfect drift arm clears at most a handful of the 26, and the footer tail is a separate owner.
>
> Nothing was reverted wholesale and no detector was touched. The engine source is back at HEAD, the engine rebuilt (d18f7d0f42813e8d), the corpus reconverted 244 of 244 to it, both measurement stores restored to HEAD, and regress.py --check passes on the tree. The post-commit gate undid the attempt commit at 18:03Z while the arm's store records were in the tree; the stores were restored and the record re-committed, and the gate passes.
>
>
>
>
> This run changed no engine code that stayed, so no document became clean: Google 30 of 244, LibreOffice 77 of 244, refused 0 of 244 on both - the same numbers the run opened on.
>
> What it did land is a pipeline defect that was holding the ceiling down. skip.py cmd_attempt parked a row on its lifetime attempt tally without ever reading the outcome: the previous run recorded `04_chars_missing` as KEPT (hoist v6 landed, 13 documents moved, 5 Google checks gained) and the same call set state "skipped" and left the old "reached 3 attempts without closing" reason on it. Twenty-four minutes later classpick read that ledger and printed "ceiling 32 of 244, 212 documents held back by a skipped class" and told the next run the only work left was to reopen a skipped class - which was the class that had just landed. The fix: a kept attempt leaves the row open (the tally is unchanged, and the next non-kept attempt at the limit parks it as before). With `04_chars_missing` reset, classpick's ceiling reads 38 of 244, not 32.
>
> The attempt was 18_displacement attempt 46, and it is a refutation with a number on it. arm15 was measured as a byte edit on one .docx: insideH -> a per-cell bottom border took table-with-no-header-row's 18_displacement from n_out 196 / med_dy 11.1 to n_out 4 / med_dy -1.2. This run built that in the engine - insideH written nil and the writer's existing per-cell path (w:tcBorders/w:bottom) on every cell of every row but the last - and measured ALL 82 documents that carry a drawn insideH in Google (release p2w-arm15cells-28dec, suffix arm15cells, 82 scored, 0 refused): 0 gained a check, 0 lost, 82 identical. table-with-no-header-row's displacement detail is identical to HEAD to the digit (n_out 196, med_dy 11.1, worst_over_tolerance 143.52). So Google lays w:tcBorders as nothing; arm15's effect belongs to the PARAGRAPH-level w:pBdr on the cell's last paragraph. That is the next arm, and the finding names the line it goes in (DocxWriter.java:11345, the cell's w:pPr).
>
> The blast radius that makes the next arm worth taking comes from a sub-agent: 82 of 244 built .docx carry a drawn insideH, ALL 82 fail 18_displacement, and 26 of them fail it ALONE - Google clean 30 -> 56 if the paragraph-border form lands on all of them. No construct separates the one document it hurt (402_calendar_month_grid, 59_shape_anchor) from the one it helped, so it has to be measured on all 82. A second sub-agent refuted the gate I proposed from my own zip listing ("no word/footer1.xml"): six of the seven packages in question have a footer part; the one without is table-with-no-header-row itself. It also found that the five documents earlier recorded as "unchanged" under arm15 are not in the 82 at all (their insideH is already nil), so that null result was never evidence of inertness.
>
> Nothing was reverted wholesale and no detector was touched. The engine is back at HEAD (d18f7d0f42813e8d), the corpus is reconverted 244/244 at it, both measurement stores are restored to HEAD, and regress.py --check passes.
>
>
>
>
> Nothing became clean this run because the arm that does make a document clean on both renderers
> needs two engine changes and only the byte-level pair was measured.
>
> The re-measure the previous run asked for was taken first: 18_displacement attempt 15
> (`insideH` -> `w:pBdr/w:bottom` on every cell's last paragraph plus the table-top spacer
> `w:before 172 -> 55`) on today's engine 2adf93eb9e144e04, through a live Google render. It
> reproduces the 22 Dec numbers exactly on `table-with-no-header-row` - n_out 196 -> 4 of budget
> 11, med_dy 11.1 -> -1.2 - and the check still fails on its tail clause: the four remaining
> out-runs are the page footer at -216 pt. On five more solo-18 ruled-table documents the arm
> changes nothing, and on `402_calendar_month_grid` it LOSES `59_shape_anchor` (46/47 -> 45/47).
> So arm 15 alone is a regression on one document and a gain on none: attempt 44, reverted.
>
> The footer is the whole remainder, and the engine put it there: `DocxWriter.java:2932` FOOTERGAP
> shaves the footer's `w:before` by `cellGrowTw` 4264 tw (26 rows x 164 tw of Google cell line
> box), leaving 98. Un-shaved (4362) the footer lands 21.7 pt too low and the page is still one
> page; shaved it lands 213.2 pt too high - the measured -191.5 -> +21.7. So the correct shave for
> this document is ~434 tw, not 4264.
>
> With both edits on the HEAD .docx the document is clean on BOTH renderers: Google 47/47
> (n_out 0, med_dy -1.2) and LibreOffice 47/47 (n_out 2 of budget 11, worst 2.47 pt) - attempt 45,
> recorded reverted because nothing landed in the engine.
>
> Why it was not landed in the engine this run: the table half alone loses 59_shape_anchor on 402
> and clears nothing; and the FOOTERGAP half has no construct-based skip that keeps the four
> landed wins (320, 341, 360, 390 all declare the cell box Google already lays, so charging only
> the box difference would take their shave away). Shaving the pinned amount (1086) or the band
> bound (508) both put the footer outside LibreOffice's passing window (4322-4500 tw); only "no
> shave" passes both. A second sub-agent measured the LO leg to confirm the pair really is 47/47
> there, and the first named the exact lines and the arithmetic.
>
>
> The clean count did not move because this run changed no engine code, and that was the decision the
> measurement forced.
>
> The number this run found is the one the pipeline has never printed: **the ceiling is 32 of 244**.
> 30 documents are clean; 206 fail `18_displacement` (skipped in ATTEMPTS.json since 23 Dec) and 61
> fail `04_chars_missing` (skipped at 5 attempts). A document that fails a skipped check cannot become
> clean by any class classpick will hand out, so no class the gate offers can raise the clean count
> above 32 against a goal of 243. Nothing said so: snapshot.py was CLEAR, and classpick printed
> `18_displacement 100.2` under the header "worth, in CLEAN documents" and then suggested
> `51_field_values`, a class one document wide whose own failure is displacement.
>
> Both defects are fixed in classpick.py and committed: the leverage table now prints the share and
> the count clearing the check alone produces (18_displacement: share 100.2, alone -> clean 53; every
> other check: 0), and both the --leverage branch and the plain rotation path print the ceiling block.
>
> With the ceiling measured, the run reset `18_displacement` (skip.py --reset; the 43 attempts are
> kept) because attempt.py refuses an attempt on a skipped class and the class is the ceiling. The
> rotation now hands it out again.
>
> No engine attempt was recorded: a sub-agent found that all 14 refuted arms on this class were
> measured on an engine older than the one in the tree (14 docx-changing commits landed since the last
> attempt; 37 of the 53 solo documents' .docx have changed since), and a second sub-agent proved the
> check itself is right on its three thinnest documents (the page's whole text is two spans, displaced
> 9.82 and 21.82 pt against a 3.85 pt tolerance; the same .docx is 42/42 in LibreOffice). A third
> measurement located the mechanism behind the .txt half's remaining document: Prakashan's 5 lost
> characters are glyphs with no /ToUnicode, and the obvious fix - resolving the glyph through the
> font's own cmap - is refuted because that cmap maps gid 52 to U+0A3F, not to the `4` the source
> says.
>
>
> Nothing became clean this run because the one arm worth taking - the textbox hoist, which the
> previous run had narrowed to two LibreOffice regressions - is now measured to the last detail and
> still refused by the docx gate.
>
> Both regressions were diagnosed by sub-agents and fixed, and the fixes were built and measured:
> a hoisted line's anchored box is clamped to the page (policy-2col 13.80 -> 6.38) and a hoisted
> line anchored at its own y no longer moves the writer's flow (eq-inline-01's flow drift). The
> third fix - the merge-baseline-paragraphs gate at 0.75 x natural - stops the merge that wraps
> eq-inline-01's paragraph and drifts the flow 56.8 pt, and leaves eq-matrix-05 byte-identical
> (its largest continuation is 0.683).
>
> With all three the Google measurement came back with five gains (323_credit_card 36->42,
> 322_mutual_fund 35->37, academic-paper 38->39, eq-inline-01 33->34, policy-2col 32->33), zero
> refusals and every moved document's LibreOffice share@5px equal or better. It is still refused
> for one document and one check: 65_two_col_full_width_figure_caption 34->33, 23_line_pitch,
> because its 0.944 continuation is dropped by the same gate. The threshold cannot be raised to
> keep it - at 0.96 eq-inline-01 is back at 48.2 share@5px.
>
> The earlier form of the same arm (indent-equality guard instead of the ratio gate) turned
> eq-matrix-05 into a page_count_refused, which reopens Stage A.
>
> Both attempts were reverted, the findings are filed, and the next run has the exact numbers:
> the usable threshold window is (0.683, 0.778) and 65_two_col's 0.944 continuation sits above it.
>
>
>
>
>
>
>
>
> Nothing became clean this run because the one arm I built was refused by a gate, not by Google.
>
> The arm was the textbox hoist - the 12:58 run's own lead - given the two things that run said it
> needed: a page-level fit rule (a page that does not fit with its hoists is rewritten with every box
> left anchored) and, after two sub-agents read the code, the run's own face and colour preserved and
> Google's line excess charged for a hoisted line. With those in, the measurement came back clean on
> the primary renderer: two documents gained Google checks, none lost one, no page went to a second
> sheet, and both losses and both refusals of the earlier form disappeared. What stopped it was the
> LibreOffice pixel proxy: two of the moved documents scored worse there, and the docx gate refuses a
> table that got worse, whatever Google did. That is the gate doing its job and I reverted.
>
> The next run should take the same arm and ask the one question this run could not answer: why does
> a hoisted line score worse on the LibreOffice proxy on those two documents. The hoisted line is
> placed by the flow's own pitch to the previous line rather than by the box's own top, which is the
> most likely reason and is checkable on the two documents alone.
>
>
> Nothing moved in the clean count because this run's patch is a pipeline one (the gate was
> pointing at a class skip.py had closed) and it touched no engine code. The run that follows
> now gets an honest suggestion: `51_field_values` on the .docx half and `t12_word_invention` on
> the .txt half, instead of two rows the ledger had already closed. The blocker on the clean
> count is unchanged and is named above: 18_displacement, skipped, holds all 53 one-check-away
> documents.
>
> Accounts share 6% of their significant words - a different account (the cut is 50%).
>
> Accounts share 17% of their significant words - a different account (the cut is 50%).
>
> Accounts share 13% of their significant words - a different account (the cut is 50%).
>
> Accounts share 14% of their significant words - a different account (the cut is 50%).
>
> Accounts share 24% of their significant words - a different account (the cut is 50%).
>
> Accounts share 22% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-28 21:23** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-04` | why the paragraph-level w:pBdr arm loses 59_shape_an | 23:39 | - | - |
| `18_dB-04` | what the 18_displacement failure consists of across  | 23:39 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 23:00 → 23:41 · 40 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 59 |
| Longest silence | **27.8 min** — from 23:05:12, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **32 min of 40 = 81%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `####` |
| fix - diagnose and change the engine | **27 min** | `################` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `18_displacement -> reverted`
- `attempt 47 reverted, committing the record`
- `fixer released`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 130. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 130 item(s) you can close - run pending.py and take them in its order before the class below. STAGE C: new document fixing, target 243 of 244 clean on Google and LibreOffice and .txt. Google clean 30 of 244. The sub-agent census of benchmarks/gverify/*.json (FINDINGS/28DEC-AGENT-STAGE-C-TARGETS-18_DISPLACEMENT-SOLE-FAILURE-ON-53-OF-244-28DEC-agent.md): 18_displacement fails 206 of 244 and is the ONLY failing check on 53 documents (Google clean 30 -> 83 if cleared); no other check is the sole failure on even one document. 51 documents fail exactly two checks. 18_displacement is PARKED at 43 attempts (state skipped) and the second sub-agent found NO untried google-safe lever on the 53 (all construct families measured and refused; w:position is on google_safe IGNORED). classpick.py suggests 04_chars_missing (open lead). PENDING FIRST is still the live list: 133 rows, deferred, not blocking. Also open: the ratchet row for 51_field_values (kept, 2/243 moved, never ratcheted at corpus scale).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
