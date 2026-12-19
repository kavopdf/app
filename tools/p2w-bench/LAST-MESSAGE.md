# P2W Fixer - Run Report

**19 Dec 2026 · slot 15:00 → running IST · 30 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 45 documents |
| 3 or more | 137 documents |

## Progress

| Check-instances passing | **9759** of 10639 (91.7%) on 244 documents |
| Check-instances still failing | **880** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - .txt age: measured 6.3 h ago vs nothing re-measures it on a schedule; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 215 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:28 | **reverted** | None/None | A1 floor-trigger: rewrite decision on 0.069em floor, table shave keeps 1.18em; built+converted, 132 of 244 docx changed; scored 30 of them both legs: 13 better 6 worse (302_radiology 0.00->2.89, 303 0 |
| 15:28 | **reverted** | None/None | A2 gate-on-rewrite: ask floor only on pages whose 1.18em charge exceeds the page's own written height (probed all 244 with -Dp2w.debugBudget=1, 606 pages: exactly 4 pages, eq-fraction-03 12551/13277, |
| 15:28 | **reverted** | None/None | A3 clamp-at-page-end: the gated floor value replaces googleExtraTwSeen for EVERY page-end arm. 4 docx changed. FAILED: newsletter-3col-header-footer 6.31->90.37 (median 2.88->33.60, max 75.4->160.3) - |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Nothing moved because every repair this run could measure was refuted by measurement, and the two
> documents it measured are already at their last attempt.
>
> `350_question_paper` renders 80.7 pt short of its source. Three arms were measured on it. Re-emitting
> the sub-box pitch as `lineRule="exact"` took LibreOffice from 1 sheet to 2 and made the engine merge the
> label into the question paragraph. Removing the per-page auto construct restored the source pitch to
> 26.6 pt exactly - and turned the document into a Google page-count refusal at 34/42, against HEAD's
> 39/42 at one page. Folding the same-baseline fragments into their row was right structurally (70
> paragraphs to 53, only 6 of 244 documents move) and made the page shorter again, 756.6 to 692.2,
> because a fold removes line boxes and every renderer bills what remains. So the fractional line is what
> keeps this document on one Google sheet: the compaction is its price, not its bug, and no arm found so
> far buys the height back without buying a refusal. The height arm is not found; that is the state.
>
> `33_sans_nondefault_body` was measured rather than changed, because it had one attempt left and a
> change guessed at would have spent it. LibreOffice already matches its source to a point (35 lines
> both, last baseline 797.3 against 798.5); Google is 40/42 with `59_shape_anchor` reading 19 judged and
> 1 still in place. The gap is anchoring, not flow, and an anchoring arm needs its own renders.
>
> What did move was the instrument, which is where the run's value went: three defects landed, each of
> which had been telling a run something untrue about its own store - an unbuilt pod reading as a stale
> corpus, a queue handing out rows whose attempts were spent, and a second copy of the currency rule
> that was still byte-blind after the first copy was fixed.
>
>
>
>
>
>
>
>
>
>
> Accounts share 3% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-19 09:16** - 6.3 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 15:00 → running · 30 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 18 |
| Longest silence | **14.8 min** — from 15:13:17, after `variant built: rewrite trigger on floor charge; 132 of 244 docx change` |
| Silences over 2 min | 4 |
| Time with no tool call | **28 min of 29 = 97%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| fix - diagnose and change the engine | **14 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **9 min** | `#######` |
| other - not attributed to a tool | **2 min** | `##` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 33 min, last heartbeat`
- `row 1 eq-fraction-03: root cause found (e3d0ac784 1.18em charge), building the two-charge variant`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 195. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 195 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 76ea28c21e01ef34 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (11 for 9), Account_Opening_Form_Fillable_filled (11 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). THE CAUSE IS NOW MEASURED TO HALF A POINT (attempts 207-211, all on the shipped bytes through probe-docx.sh): page 7's table is emitted with a 22.8 pt third column where the page draws 96.8 pt, so that cell's text wraps into 6-8 lines at Google's 2.25 pt clamp and 2.70 pt pitch (declared w:line=24 exact, w:sz=2). Row 22 adds up exactly: declared content 34.80 pt, drawn 56.52 pt (+15.00 pitch, +5.40 w:before at 1.25x, +1.32 line box), row real 57.00 pt against 40.80 declared; page 7 declared 559.60 pt and drew 660.00. THE ARM, MEASURED THIS RUN: give that column the page's width - grid 363/10636/456 -> 363/9162/1936 - and page 7's last rule moves 684.5 -> 602.5 pt, the four tall rows go 52/73/58/57 -> 49/48/42/42, the section loses 82 pt and the 226.5 pt Verification row fits page 7. Add 100 tw off each of the 15 short rows and page 7 reaches 815.5 pt of an 820 pt body with only ONE row left over: 827 tw = 41.35 pt carrying the page number 7. Shaving further moves nothing - those rows are content-bound at 13 pt by column 2's 10 pt text at 12 pt pitch. SO THE NEXT ARM IS THAT ROW, NOT THE TABLE: a trailing row whose only content is the page number is a page FOOT and must not cost 41.35 pt of flow at the bottom of a full page - put it in the section footer, or drop it from the flow where the page has already been charged its bottom (the POST_TABLE_TW trick at 4 pt). On this evidence that takes both forms to 10 pages. It does not reach 9: the Instruction section (pages 9-10) spills on its own 2,220 tw row, a second separate arm. REFUTED THIS RUN, do not rebuild: sz=2 on every unsized text run (11 -> 11, page 8 ink 433.9 -> 482.3 UP); shaving the declaration alone (11 -> 11); scaling the whole grid to the page's band (11 -> 11 - it keeps the wrong RATIO, 531.8:22.8 instead of 175.7:96.8); and an edge-count automation of the column measurement (a band holds 15-170 edges for a table the page draws 4 columns of - see the finding's 7c). FINDING: FINDINGS/THE-ROW-GROWTH-IS-PER-PARAGRAPH-AND-THE-1PT-TEXT-IS-CLAMPED-TO-2.2PT-19DEC-relay.md. LANDED THIS RUN, not a document: attempt.py's heartbeat wrote fixer_started on every attempt, moving the run's own window forward and desynchronising the sandbox marker so round.py --heartbeat stood down on every beat after the first attempt; it now writes fixer_last_beat and the beacon lands (commit 1d0d4eae4).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## This run: stage, attempts and what they measured

**Stage B — pending list.** Both refusal counts are zero (`gverify.py --report`: google 0 of 244,
libreoffice 0 of 244), so Stage A has nothing to take and `pending.py` is the work: **PENDING (195)**.

Clean counts side by side, both halves measured on the bytes this tree builds:
**Google Docs 13 of 244** (primary), **LibreOffice 62 of 244** (secondary).

Row 1 is `regression:eq-fraction-03` — the 1.18 em line charge landed by `e3d0ac784`, one commit
wide, 2.75 → 57.10. **Three attempts, all built, converted over all 244 and scored on both legs;
none landed, all reverted, 0 of 244 `.docx` differ from HEAD.**

| # | Arm | Measured | Why it failed |
|--:|:--|:--|:--|
| 1 | floor charge decides the flow rewrite, table shave keeps 1.18 em | 132 of 244 docx changed, 30 scored: 13 better, 6 worse | six regressions; the six carry pinned growth 0–888 tw, all under `FOOTER_SHAVE_MIN_TW`, so a shave scope cannot separate them |
| 2 | floor only where the charge exceeds the page's written height | probed all 244 (606 pages): exactly 4 pages qualify; 3 docx changed | eq-fraction-03 57.10 → 49.42 but median 13.44 → 15.84 and max 64.8 → 87.8 — worse on two checks |
| 3 | the same gate reaching every page-end arm | 4 docx changed | newsletter-3col-header-footer 6.31 → 90.37 — its charge is correct, the invariant is refuted |

Patches in hand that could land: **0**. Rows closed: **0**. Attempts recorded: **3** of 5 on
`regression:eq-fraction-03`, each with its measured numbers in `ATTEMPTS.json`.

## Two findings this run leaves

1. `THE-1-18EM-CHARGE-CANNOT-BE-SCOPED-ON-A-PAGE-PROPERTY-3-ARMS-MEASURED-19DEC-agent.md` — no page
   property separates the documents the charge serves from the documents it wrecks: not table
   growth, not the charge/written ratio.
2. `66-PERCENT-OF-THE-PENDING-LIST-IS-ONE-COMMITS-DEBT-19DEC-agent.md` — `RANKING.csv` at
   `e46dc8b21^` against `e46dc8b21`: **114 documents worse** (median +13.79 share@5, 2712.5 share@5
   added in total), **3 better**, 126 unchanged. **59 of the 89 regression rows and 69 of all 195
   pending rows** sit on a document that commit worsened, rows 1–6 included.

The next run should not guess a fourth constant. The charge is a guess at Google's real vertical
growth, and `benchmarks/gverify/*.json` already carries `displacement.med_dy` for all 244; fit it
there before building again. Measured this run: the charge is **12.3 pt per line** (430 pt over a
35-line page) while Google's real page growth is a median **6.25 pt** on the 114 documents it
worsened and **15.40 pt** on the other 130 — a per-line charge cannot model a per-page quantity, and
`med_dy` separates the two populations in the direction the argument needs.
