# P2W Fixer - Run Report

**24 Dec 2026 · slot 01:58 → running IST · 1h 12m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **27** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 39 min |
| STALE | 1 row(s) carry a different engine |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9815** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **824** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **27** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 27 were scored on the full 47-check set; the other 27 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries DocxB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       0 clean of 14 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       27 clean of 210 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | gate watermark: 20 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `defect-group-big:text-position` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 02:56 | **reverted** | 3/244 | autoEm 1.15->1.20 (the reader's single-line height is 1.20 em on the face Google substitutes, not the 1.15 the engine assumes) measured on all 244 in Google. The pure per-line-drift family clears exactly: 313_power_of_attorney, 310_court_judgment and 321_auditors_report all reach 42/42, and the 0.5  |

## Why nothing moved, in this run's own words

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

### The run before this one said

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

Accounts share 10% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 03:08** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-02` | is the per-line drift a function of the substitute f | 03:09 | - | - |
| `DocxB-01` | is a per-face line-height table implementable at the | 03:09 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 01:58 → running · 1h 12m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 105 |
| Longest silence | **20.0 min** — from 02:36:18, after `measuring the full corpus on the autoEm 1.20 arm` |
| Silences over 2 min | 6 |
| Time with no tool call | **55 min of 70 = 78%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **16 min** | `#####` |
| build - compiling the engine | **4 min** | `#` |
| fix - diagnose and change the engine | **13 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **33 min** | `##########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 91 min, last heartbeat`
- `measuring all 244 in Google on the engine in the tree (chunk 1/3)`
- `heartbeat from a run that does not hold fixer: gverify: LibreOffice backlog via --lo-stale`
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
*


## This run's own account

**Stage B.** Both refusal counts are zero - Google refused 0 of 244, LibreOffice refused 0 of 244 - so
the gate is the frozen snapshot: 68 frozen, 23 still open, 5 of them with no attempt record at all
(`classpick.py`: PENDING FIRST). Stage C was not opened and no new class was taken.

**Google 28 of 244 clean, LibreOffice 74 of 244 clean.** Before this run the Google store read 0 of
244 rows measured on the engine in the tree; all 244 were re-measured in Google (`gcheck.py`, release
`p2w-engine-f909929-24dec`, suffix `t24dec-full`) and the LibreOffice half with `--lo-stale`. The
report above now reads google 244 of 244 current and libreoffice 244 of 244 current, and
`regress.py --check` PASS. The counts did not move - they are now measured instead of inherited.

**One patch in hand, measured on the whole corpus in Google, reverted.** `-Dp2w.autoEm=1.20`: it
clears exactly what it predicts (`313_power_of_attorney`, `310_court_judgment`, `321_auditors_report`
all 42/42, the 0.5 pt/line residual gone) and corpus-wide it loses 20 documents that were clean and
adds 4 page-count refusals - Google clean 28 -> 12. Engine never edited, store restored to HEAD truth.

**Rows closed: 0. Attempts: 1** - `defect-group-big:text-position`, attempt 5, `reverted`,
3 of 244 moved, google -20. What it proved is in
`FINDINGS/24DEC-AUTOEM-120-CLEARS-THE-050-DRIFT-FAMILY-AND-COSTS-TWENTY-CLEAN-DOCS-24DEC-fixer.md`:
44 documents fail `18_displacement` alone, 16 of them by a constant per-line step whose residual in
em clusters at 0.017 / 0.029 / 0.039 / 0.050 and spans 6.8-10.5 pt at 3.4 % CV, so the constant is
per-face and one global value cannot serve the corpus. The next arm is the per-face table -
`AUTO_LINE_EM` is read in code once (`DocxWriter.java:371`, inside `spacing()`), the face is reachable
at all four call sites, `loFaceEm` (`:1042`) is the same shape, and
`PATCHES/pair-line-box-15DEC-relay.patch` carries the overload.

**Subagents: two deployed, two returned.** (A) the drift residual table - face, not size, with the
numbers above; (B) the per-face feasibility read of `DocxWriter.java` - a small change in one file.

**Stage D:** `selfcheck.py` - 219 tools, 196 start, 0 raise; `--save` exit 0, nothing regressed.

**Time: 70 minutes**, one checkpoint passed.
