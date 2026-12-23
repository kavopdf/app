# Fixer report - 2026-12-24 03:23

```
# P2W Fixer - Run Report

**24 Dec 2026 · slot 03:23 → running IST · 29 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 19 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9770** of 10592 (92.2%) on 243 documents |
| Check-instances still failing | **822** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 28 were scored on the full 47-check set; the other 28 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       0 clean of 14 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       28 clean of 211 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); gate watermark: 20 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:49 | **reverted** | 3/244 | ATTEMPT 2 (24 Dec, this run) - THE GOOGLE LEG THE LAST ATTEMPT COULD NOT TAKE, TAKEN: THE COLUMN PATCH DOES NOT LAND. Applied FINDINGS/TXT-RESIDUAL-REBASED-05DEC-fixer.patch (81 lines, PdfToWord.mergeRaisedFragments) to HEAD, built engine ccade969f338f0fb, corpus-converted 244/244, corpus-changed -- |

## Why nothing moved, in this run's own words

> The one attempt this run was the question the previous run left open, and it now has an answer:
> the column patch does not land, and the measurement that says so is Google's.
>
> Attempt 1 on `defect-group-big:column` (23 Dec 00:46) applied `TXT-RESIDUAL-REBASED-05DEC-fixer.patch`
> and measured the .txt leg: .txt clean 240 -> 241, `legal-pleading-us-02` t08_line_order fail -> pass,
> 0 documents worse. It reverted because "landing needs a Google re-measure of the 22 changed documents,
> which this run could not do." That was the whole of the open question.
>
> This run took that leg. Patch applied to HEAD, engine `ccade969f338f0fb` built, corpus converted
> 244/244, `corpus-changed --record` named **25** documents whose word/document.xml moved. All 25 were
> measured in GOOGLE through the release-asset path (release `p2w-col-ccade96-24dec`, `gcheck.py
> --suffix colccade96 --jobs 4`, 25 of 25 measured, every verdict stamped on the arm engine) and in
> LibreOffice in the same pass. Against the committed HEAD verdicts: 3 gained a check, 15 unchanged,
> **7 LOST a check**, and **two documents that were clean in Google became unclean** -
> `70_magazine_drop_cap_photo_caption` 0f -> 1f and `checkbox-mixed-07` 0f -> 1f, both on
> `18_displacement`. 0 documents became clean.
>
> So the patch is not a fix that was blocked on a measurement; it is a fix that the measurement
> refutes. Google is primary, and a .txt gain that costs 7 Google checks and two clean documents is a
> loss. Reverted: engine back at HEAD `f909929be1cbc03c`, corpus re-converted 244/244, all 244
> word/document.xml byte-identical to the HEAD manifest, the 25 verdicts restored from HEAD (the same
> bytes, the same measurement), `regress.py --check` PASS and the txt gate PASS.
>
> Two things this leaves the next run:
>
> 1. The `column` row is now at 2 of 10 with a real Google measurement behind each. The patch is
>    refuted at the docx level and should not be rebuilt in this form.
> 2. The gate is still shut for the same reason it was: 5 frozen rows still carry no attempt record
>    (`defect-group-big:encoding`, `defect-group-big:ledger`, `defect-group:audit`,
>    `defect-group:colour`, `defect-group:header-footer`) and 23 frozen rows are still open. A landed
>    fix does not close a defect-group row - the group stays in the pending queue until its kind's
>    attempt limit skips it - so the frozen queue closes by attempt, not by landing.

### The run before this one said

> Nothing moved a document clean this run, and the reason is a measurement, not a shortage of tries.
>
> The one arm I built and measured on all 244 in Google does the thing it predicted and still cannot
> land. `-Dp2w.autoEm=1.20` sets the reader's own single-line height to 1.20 em instead of the 1.15 the
> engine assumes. Three documents reach 42/42 on it - 313_power_of_attorney, 310_court_judgment,
> 321_auditors_report - and the 0.5 pt per line residual disappears exactly as the arithmetic says
> (w:before 70 -> 60 twips at 10 pt). Corpus-wide it loses 20 documents that were clean and adds 4
> page-count refusals: Google clean 28 -> 12.
>
> So the constant is a per-face quantity and one global value cannot serve the corpus. Read from the
> new per-check detail on the 244 records: 44 documents fail 18_displacement and nothing else; 16 of
> them drift by a constant per-line step whose residual in em clusters at 0.017, 0.029, 0.039 and
> 0.050, and the 0.050 cluster spans run sizes 6.8 to 10.5 pt at a 3.4 % coefficient of variation.
> At 10.0 pt alone the corpus produces 0.0170, 0.0500, 0.0500 and 0.0700 em - four answers at one
> size, so no size-keyed rule can produce it either. The other 25 are not a drift: whole blocks are
> displaced, with dy jumps of 0.38 to 190 pt.
>
> That is the whole of the run's movement, and it is a refutation with its next step named: a per-face
> table, keyed on the PDF face, starting from the four measured clusters. AUTO_LINE_EM is read in code
> in one place (DocxWriter.java:371, inside spacing()), the face is reachable at all four call sites,
> loFaceEm at :1042 is the same shape, and PATCHES/pair-line-box-15DEC-relay.patch already carries the
> overload.
>
> The rest of the time went to the thing the gate reads and could not trust: the Google store read 0
> of 244 rows measured on the engine in the tree, so every class table and the 243-of-244 target were
> steering on bytes this tree does not emit. All 244 are now measured in Google on f909929be1cbc03c
> and the LibreOffice half with --lo-stale; the counts (Google 28, LibreOffice 74, 0 refused both) did
> not move, they are now measured rather than inherited.
>
>
>
>
> Nothing moved a document this run, and here is the diagnosis rather than a table.
>
> The frozen queue is not 5 pieces of pending engineering. Two of them are provably not fixable by
> engine work: `defect-group-big:ledger` and `defect-group:audit` are infrastructure groups that own no
> Google check, so no document can go clean from them however many attempts they get. A third,
> `defect-group-big:encoding`, was audited this run and holds no live defect at all - its "leverage 4"
> came from `RANKING-TXT.csv`, a file whose own README says it is stale, and the one live solo-t12
> document is charged for writing the letter the page actually draws.
>
> The two rows I could move, I did. `defect-group:image` landed a real pipeline fix (zip-clock
> determinism) that moved no document because the group owns no check - it is recorded as a lead, not a
> fix, because the ledger is right that nothing became usable. `defect-group-big:column` produced the
> one genuine document improvement available this run - .txt clean 240 -> 241, zero characters lost,
> zero invented - and it was REFUSED by the docx gate: the same line-merge that fixes the .txt triples
> `w:drawing` on `eq-mixed-06` from 12 to 36. Landing it needs a Google re-measure of the 22 documents
> it moves, and Google is primary, so I would not certify it blind.
>
> So the honest answer to "why did nothing move" is: the queue's own composition. Four of the five
> undecided rows cannot produce a clean document, and the one that can needs a renderer I cannot
> measure from here in the time left.
>
> Accounts share 10% of their significant words - a different account (the cut is 50%).

Accounts share 18% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 03:32** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 03:23 → running · 29 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 78 |
| Longest silence | **14.2 min** — from 03:35:23, after `Stage B: applying TXT-RESIDUAL-REBASED for defect-group-big:column, th` |
| Silences over 2 min | 2 |
| Time with no tool call | **16 min of 28 = 59%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **13 min** | `###########` |
| fix - diagnose and change the engine | **13 min** | `##########` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 1 distinct beat(s) that matched no phase. They said:

- `Stage B: applying TXT-RESIDUAL-REBASED for defect-group-big:column, then build`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 160. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 160 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
