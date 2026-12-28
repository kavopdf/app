# P2W Fixer - Run Report

**28 Dec 2026 · slot 20:12 → running IST · 15 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | 2adf93eb9e144e04 |
| Age of that measurement | 914 min |
| Clean across **all** engines | **30** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **53** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9862** of 10639 (92.7%) on 244 documents |
| Check-instances still failing | **777** |
| Kept attempts vs documents clean | **48** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 0 were scored on the check code in the tree (sha1:7f52ee3e2); the other -30 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 3 deployed vs no FINDINGS filename carries --he-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (27 h ago) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.08%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 20:16 | **reverted** | 0/244 | attempt 44 (re-measure of 22 Dec attempt 15 on engine 2adf93eb9e144e04): insideH->w:pBdr/w:bottom on every cell's last paragraph + table-top spacer w:before 172->55, applied as a byte edit to the HEAD .docx and measured in Google through gcheck (release p2w-att15-28dec, suffix att15-28dec). table-wi |
| 20:25 | **reverted** | 1/244 | attempt 45: arm 15 (insideH->w:pBdr + spacer before 172->55) PLUS the footer gap un-shaved (w:before 98 -> 4362) on table-with-no-header-row, byte-edited from the HEAD .docx, engine 2adf93eb9e144e04. GOOGLE 47/47 PASS (n_out 0, med_dy -1.2, pages 1, release p2w-att15d-28dec suffix att15d-28dec) and  |

## Why nothing moved, in this run's own words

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

### The run before this one said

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

Accounts share 14% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-28 18:54** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `--he-01` | --help | 20:20 | - | - |
| `18_dA-02` | is the FOOTERGAP shave of cellGrowTw wrong on table- | 20:26 | 20:26 | not recorded |
| `18_dB-02` | what is the LibreOffice displacement of the combined | 20:26 | 20:26 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 20:12 → running · 15 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 33 |
| Longest silence | **5.0 min** — from 20:20:29, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **11 min of 13 = 84%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `####` |
| fix - diagnose and change the engine | **7 min** | `############` |
| record - attempt, handoff, class rows | **3 min** | `######` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 131. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 131 item(s) you can close - run pending.py and take them in its order before the class below. STAGE C: new document fixing, target 243 of 244 clean on Google and LibreOffice and .txt. Google clean 30 of 244. The sub-agent census of benchmarks/gverify/*.json (FINDINGS/28DEC-AGENT-STAGE-C-TARGETS-18_DISPLACEMENT-SOLE-FAILURE-ON-53-OF-244-28DEC-agent.md): 18_displacement fails 206 of 244 and is the ONLY failing check on 53 documents (Google clean 30 -> 83 if cleared); no other check is the sole failure on even one document. 51 documents fail exactly two checks. 18_displacement is PARKED at 43 attempts (state skipped) and the second sub-agent found NO untried google-safe lever on the 53 (all construct families measured and refused; w:position is on google_safe IGNORED). classpick.py suggests 04_chars_missing (open lead). PENDING FIRST is still the live list: 133 rows, deferred, not blocking. Also open: the ratchet row for 51_field_values (kept, 2/243 moved, never ratcheted at corpus scale).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## Stage, patches in hand, attempts (this run's own words)

**Stage C.** snapshot.py CLEAR (68 frozen, 0 still open). Refused (page count): **Google 0 of 244,
LibreOffice 0 of 244**. Google clean **30 of 244**, LibreOffice clean **75 of 244**. Engine
2adf93eb9e144e04 unchanged; no engine file differs from HEAD.

**Patches in hand: none landed.** Two byte-level arms measured and recorded with their exact edits.

- **Attempt 44 - 18_displacement, reverted, 0 of 244 moved.** Re-measure of 22 Dec attempt 15 on
  today's engine (release `p2w-att15-28dec`): `table-with-no-header-row` n_out 196 -> 4 of budget
  11, med_dy 11.1 -> -1.2, still fails on the tail clause (worst_over_tolerance 96.5, the footer at
  -216 pt); five more solo-18 ruled-table documents unchanged; `402_calendar_month_grid` loses
  `59_shape_anchor` (46/47 -> 45/47).
- **Attempt 45 - 18_displacement, reverted, 1 of 244 moved.** Same arm plus the footer gap
  un-shaved (`w:before 98 -> 4362`, release `p2w-att15d-28dec`, suffix `att15d-28dec`): Google
  47/47 PASS (n_out 0, med_dy -1.2) and LibreOffice 47/47 PASS (n_out 2 of budget 11, worst 2.47).
- **Rows closed 0.** Frozen snapshot rows open: 0.

**Sub-agents: 2 deployed (the cap).** A: the FOOTERGAP shave is sized to `cellGrowTw` (4264) and
not to the growth the renderer applies (`cellGrowPinnedTw` 1086); SHAVECAP at :2904 does not fire
because it tests the strict complement (4344 >= 4264). B: LibreOffice leg measured with soffice +
verify_google.py - HEAD 46/47, arm 1 only 46/47, arm 1+2 47/47; LO's passing window for the footer
`w:before` is 4322-4500 tw.

**What remains:** Stage C to 243 of 244 on Google and LibreOffice; `18_displacement` fails 206 of
244 and is the sole failure on 53. Next run: implement both engine halves together and measure the
moved set in both renderers.
