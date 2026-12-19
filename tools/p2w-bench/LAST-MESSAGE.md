# P2W Fixer - Run Report

**19 Dec 2026 · slot 09:59 → running IST · 35 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 44 documents |
| 3 or more | 135 documents |

## Progress

| Check-instances passing | **9680** of 10498 (92.2%) on 241 documents |
| Check-instances still failing | **818** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 218 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; gate snapshot: taken 2026-12-07 17:06 (281 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **241** re-measured on this engine - **0** of the 241 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **3** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 10:20 | **reverted** | None/None | ARM: page-fit on a CORRECTED segment model. The WIP fit read w:line="240" w:lineRule="auto" as 240 twips; with lineRule=auto it is a multiplier and these runs are w:sz=2 (1pt). Corrected (auto -> (lin |
| 10:20 | **reverted** | None/None | ARM: not separately measured this run. Its 9-segment layout is byte-for-byte the same shape as 041122's (same segments, same table heights) and the corrected model gives it the same 11 pages, so the 0 |
| 10:20 | **reverted** | None/None | ARM: same corrected page-fit model applied to Prakashan. Model at the true budget says all 10 segments fit (max 842.0pt on seg9) and predicts 10 pages; Google measured 11, and the page map shows seg8 |
| 10:28 | **reverted** | None/None | ARM 2: the row DECLARATION and the cell LINE BOX are both refuted as the lever on segment 7. (a) the 4630-tw cantSplit row retargeted to 3100 tw (its own measured content): Google 11. (b) that plus 25 |
| 10:30 | **reverted** | 0/3 | mergeRules: fold each page's identical stroke-only rects into one custGeom freeform (2463 -> 12 shapes on the forms). Built, converted, and measured in Google on 041122 via probe-docx.sh: still source |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> No refusal cleared, and the reason is now measured rather than argued.
>
> Segment 7 of `041122-Account_Opening_Form` is the whole refusal. In Google it needs **1,048.6 pt**
> on a sheet of 820: page 7 carries 616 pt of body and page 8 carries 432.6 pt. My corrected model
> says 792. The 256 pt difference is **not text** - it is 155 pt of Verification text plus ~275 pt of
> empty paragraphs and **18 `wp:anchor` shapes** whose absolute y places them past the sheet.
>
> I proved the row declaration is not the lever instead of assuming it. Shaving the 32 rows above the
> `cantSplit` Verification row by a further 40 pt moved page 7's last ink from 667.3 to **673.0** -
> *up*. They are `w:hRule="atLeast"` and render at content height, so twips taken out of the
> declaration change nothing Google lays. Taking 6% off every exact line box in the segment changed
> the page count not at all.
>
> What I did get: the model that yesterday's run could not make work was wrong in one place - it read
> `w:line="240" w:lineRule="auto"` as 240 twips when it is a multiplier, on 1 pt runs - and corrected,
> it reproduces Google's own page count (11) on the tree's bytes where it predicted 14. With it, a
> table-row shave takes the document 11 -> 10 pages with LibreOffice unchanged at 9 and the check
> count unchanged at 24/47.
>
> I did not land that. Ten pages against a source of 9 is still a refusal, and the model is exact on
> this document but 47 pt short on Prakashan, so an engine rule keyed on it would shave tables in
> documents that do not need it. The hard rule is that no document gets worse on any check, and a
> model that misses by 47 pt is not a basis for a corpus-wide byte change. The transform ships as a
> measurement tool (`tools/p2w-bench/19DEC-segfit.py`), not as an engine change.
>
> The next arm is a construct question about those 18 anchors and the empty paragraphs, not a shave.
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
>
>
>
>
>
>
> Accounts share 4% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-19 09:16** |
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
| Slot window | 09:59 → running · 35 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 63 |
| Longest silence | **7.4 min** — from 10:04:11, after `stage A: reproducing the page-fit model on 041122, reading the WIP pat` |
| Silences over 2 min | 5 |
| Time with no tool call | **22 min of 30 = 72%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **20 min** | `################` |
| measure or build - a conversion, screen or compile writes no beacon | **8 min** | `######` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 4c4ab5349244b4f2 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (12 for 9), Account_Opening_Form_Fillable_filled (12 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). MEASURED 19 Dec relay, on the shipped bytes, Google numbers from Google's own export: (1) w:cantSplit IS INERT - stripped from all 88 rows: Google 12 unchanged and the export's text identical page by page on all 12, LibreOffice 9 unchanged. The recorded arm reading 'cantSplit OFF -> 11/12/11, LO 8/8/10' DOES NOT REPRODUCE; do not build on it. (2) THE BLANK LAST PAGE IS A TRAILING SPACER, and the '~2 pt collapse' claim is WRONG: -40 twips (2 pt) leaves Google at 12 with p12 still empty; -120 twips (6 pt) gives 12 -> 11 on BOTH forms with LibreOffice 9 -> 9 and no other page moving (p11 ink 789.6 -> 783.6, exactly the 6 pt). The shortfall is between 2 and 6 pt, above 18_displacement's clamp(0.35*size,1.5,4.5), so the rule must be measured on the other 41 checks and on the full corpus - that is the next arm, and it is worth one page on two documents, never 9. (3) PRAKASHAN IS NOT A PAGE-COUNT ROW: Google's import of our .docx carries 11,693 of its 29,331 characters (60% text loss) and 480 images in place of 1,280 drawings. Do not arm on its page count until that loss is explained; the test is to export the same file with the media parts removed and compare the surviving character count. (4) STILL TRUE from earlier runs: the break-run charge is refuted; the anchor charge buys 11 and costs 8 documents a check; font family names are not the wrap count; nine explicit page breaks lock Prakashan at 10 in LibreOffice. FINDING: FINDINGS/THE-BLANK-LAST-PAGE-IS-A-SPACER-AND-THE-SEGMENTS-ARE-THE-REAL-DEBT-19DEC-relay.md

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## This relay's own contribution, in its own words

Two levers were built, measured in Google through `probe-docx.sh`, and reverted. Neither moved the
page count, and both were reverted in the run that made them.

**1. `mergeRules()` - fold each page's identical stroke-only rectangles into one freeform.** A new pass
after `stampFrames()`, built on the tree engine with the corpus converted. Anchors 2,653 -> 1,395 on
`041122` (2,463 rectangles -> 12 shapes), 2,656 -> 1,398 on the Fillable form. Google: **source=9,
render=11, 24/47 FAIL - unchanged.** Google's own export carries **15** shape anchors out of 1,344, so
it is not laying out thousands of anchors at all and the drawing count is not the mechanism.

**2. The font - every `Effra` run renamed to `Arial`.** Both refused forms are set in a face Google
does not have and the probe reports `10_font_sizes source=10 render=1`. Google: **source=9, render=11,
23/47 FAIL**, with `04_chars_missing = 3349` and `10_font_sizes render = 1` identical under both names.

**The handoff's own number was wrong.** `READ-ME-FIRST-LAST-CHANCE-19DEC-agent.md` prints **5,306**
anchors for `041122`; the document holds **2,653**. The line it prescribes matches `wp:anchor` in the
closing tag as well, so every anchor is counted twice, and its other two figures are doubled the same
way. Both the finding and the correction are in
`FINDINGS/19DEC-THE-ANCHOR-COUNT-IS-REFUTED-IN-GOOGLE-BOTH-LEVERS-MEASURED-19DEC-relay.md`, committed
and pushed.

**Slot.** The `:50` run was dead rather than quiet: claimed 04:29:51Z, wrote its handoff at 04:31:20Z,
and pushed no beat or commit after that while healthy runs here beacon every one to two minutes. It was
force-released on that evidence at 04:56Z and this run worked it until 05:00:47Z, when a sibling run
re-claimed it. **This run does not release the slot - it is live and not this run's any more.**
