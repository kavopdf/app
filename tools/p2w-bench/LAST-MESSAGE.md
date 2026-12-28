# P2W Fixer - Run Report

**28 Dec 2026 · slot 17:22 → running IST · 1h 04m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | 2adf93eb9e144e04 |
| Age of that measurement | 792 min |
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
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (25 h ago) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.08%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:51 | **reverted** | None/None | measured the suggested class's document set from txt/RANKING-TXT.csv: 0 rows fail t12_word_invention - the only failing rows are 2 on t01_word_accuracy. The class existed only in the 25 Dec txt/DEFECT-CLASSES-TXT.md (stale since 26 Dec). Root cause: restamp_txt.py --apply writes RANKING-TXT.csv and  |
| 17:58 | **reverted** | None/None | attempt 5 (row reset): hoist v3 (FINDINGS/TXBX-HOIST-V3-28DEC.patch) + anchorBox hoist width clamp + hoist flow-preservation after a zero-gap anchor + merge-baseline-paragraphs indent guard. LO: eq-inline-01 33.09->19.37, policy-2col 6.38 (bytes=HEAD). Google (gcheck release p2w-hoistv4-28dec suffix |
| 18:24 | **reverted** | None/None | attempt 6: hoist v3 + anchorBox hoist width clamp + hoist flow-preservation + merge-baseline-paragraphs _continues threshold 0.75*natural. Google (release p2w-hoistv5-28dec, suffix hoistv5, 13/13 measured, 0 refused): 323_credit_card 36->42, 322_mutual_fund 35->37, academic-paper 38->39, eq-inline-0 |

## Why nothing moved, in this run's own words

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

### The run before this one said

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

Accounts share 17% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-28 14:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `TXT-STRUCTURE-CLEAN-COUNT` |  | - | - | not recorded |
| `GOOGLE-STORE-CURRENCY` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 17:22 → running · 1h 04m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 112 |
| Longest silence | **14.8 min** — from 17:58:24, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **38 min of 62 = 62%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **17 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **39 min** | `###############` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 81 min, last heartbeat`
- `committed the txt class-table staleness fix; picking the class for an attempt`
- `score-slice: slice 1 starting, 243 to go`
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

## Stage, and what this run did

**STAGE C - new document fixing.** Google refused **0 of 244**, LibreOffice refused **0 of 244**;
`snapshot.py`: 68 frozen, **0 still open**, 130 deferred - the gate is CLEAR.

| | |
|---|---:|
| Google clean | **30 of 244** |
| LibreOffice clean | **75 of 244** |
| Google refused (page count) | **0 of 244** |
| LibreOffice refused (page count) | **0 of 244** |
| .txt clean | 242 of 244 (Prakashan and eq-inline-01 fail t01_word_accuracy) |

**Nothing landed this run.** Two attempts on `04_chars_missing` (the textbox-hoist arm), both
measured in Google and in LibreOffice, both reverted because the docx gate refuses them:

| attempt | change | measured | why reverted |
|---|---|---|---|
| 6 | hoist v3 + anchorBox hoist width clamp + hoist flow-preservation + merge-baseline-paragraphs indent-equality guard | LO: eq-inline-01 33.09 -> 19.37, policy-2col 6.38 -> 6.38; Google: 323_credit_card 36->42, eq-inline-01 33->34, **eq-matrix-05 32/42 ok -> page_count_refused** | a page-count refusal reopens Stage A |
| 7 | hoist v3 + the same two DocxWriter fixes + `_continues` threshold `before+line < 0.75 x natural` | Google (gcheck release `p2w-hoistv5-28dec`, suffix `hoistv5`, 13 of 13 measured, 0 refused): 323_credit_card 36->42, 322_mutual_fund 35->37, academic-paper 38->39, eq-inline-01 33->34, policy-2col 32->33, **65_two_col_full_width_figure_caption 34->33 (lost 23_line_pitch)**; LO share@5px all equal or better: eq-inline-01 33.09->20.77, policy-2col 6.38->2.36, 66_two_col 78.06->7.28, 69_two_col 17.71->3.38, 65_two_col 12.16->3.44, 322_mutual_fund 7.04->0.00, 323_credit_card 4.55->0.05, gst-invoice 46.21->41.50 | one Google check lost is a regression; Google is the authority |

Rows closed: **0**. `04_chars_missing` attempt 6 and attempt 7 recorded, row now SKIPPED at its
limit. Engine `2adf93eb9e144e04` unchanged, corpus reconverted 244/244, 0 documents moved,
`regress.py --check` PASS, selfcheck 0 tools broken.

## Sub-agents: 2 deployed, both answered

1. **Hoist LO regression mechanism** - rebuilt the engine with and without the patch, rendered
   both documents: `policy-2col` fails on `anchorBox`'s page clamp of an over-wide hoisted box
   (18 of 59 lines 7.9-58.3 pt left); `eq-inline-01` fails on `merge-baseline-paragraphs.py`
   discarding the fragments' `w:ind` (the merged paragraph wraps, the flow drifts 56.8 pt).
2. **A merge gate that keeps eq-matrix-05** - measured that a "would-wrap" test does NOT separate
   the two documents; found the ratio gate (eq-matrix-05 max continuation 0.683, eq-inline-01
   offending 0.977 and 0.778), and that 9 of 244 documents change merge count at 0.75.

Findings: `FINDINGS/28DEC-HOIST-V4-ALL-THREE-FIXES-MEASURED-EQ-MATRIX-05-BECOMES-A-REFUSAL-28DEC-fixer.md`
and `FINDINGS/28DEC-HOIST-V5-RATIO-GATE-5-GOOGLE-GAINS-LO-ALL-BETTER-ONE-GOOGLE-CHECK-LOST-65-TWO-COL-28DEC-fixer.md`.
