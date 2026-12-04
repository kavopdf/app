# Fixer report - 2026-12-05 01:58

```
# P2W Fixer - Run Report

**05 Dec 2026 · slot 01:58 → 02:23 IST · 24 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **70** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **35** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **8136** of 8638 (94.2%) on 199 documents |
| Check-instances still failing | **502** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **70** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 70 were scored on the full 47-check set; the other 56 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - .txt age: measured 8.1 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 01:58 vs TIMELINE.jsonl records the claim at 00:25, so the window was reset and the duration is short; subagents: 4 deployed vs no FINDINGS filename carries 6RNQVPVEAE92H973, 4CDHH6Y4KB97382V - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **44** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.23%** — mean 6.71 → 7.67 |
| Regressions | **79** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **60** of the **199** re-measured on this engine - **37** of the 236 scored are still on an older engine, and **10** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 37 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **31** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (61 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |
| Committed | **9** files in 3 commit(s) from `f861d97` — ...TE-DOCX-LEG-MEASURED-ON-EA8E0248-05DEC-fixer.md, HANDOFF.json, HANDOFF.md, LAST-MESSAGE.md, ROUND.json, RUN-HISTORY.json, RUN-LOG.md, RUN.json, TRACE.md |

## Why nothing moved, in this run's own words

> The gate was the work, and this run moved it: the docx leg went from "the corpus has not been
> measured on this engine" to 243 of 243 scored on the engine in the tree (ea8e0248e6d72c51), with
> RANKING.csv published and `regress.py --stamp --only docx` earned. What still refuses the commit is
> three named things, and all three are now measurable rather than vague.
>
> 1. THE SLOT WAS TAKEN AND THEN NOT. The :50 run claimed at 01:01 and its last beat was 01:14; the
> fixer's stale window is 20 minutes, so `--claim-fixer` took the slot at 01:23 and said so on origin.
> Its doing line was "corpus-slice: 130 of 228 converted" - a conversion slice, not a measurement, and
> it left no RANKING.csv behind. Nothing of its work was reused or deleted.
>
> 2. THE DOCX LEG IS NOW MEASURED, IN SIX SLICES, NOT ONE. `measure_gate.py` said "RANKING.csv was
> measured on docx engine 070054f9fae91c57 and the tree is ea8e0248e6d72c51 - the corpus has not been
> measured on this engine". `pod-prep.sh` converted 244 of 244 documents in 198 s (89 in this slice, 0
> failed), then `score-slice.py` scored 243 of 243 in five calls: 53, then 111, then 169, then 221, then
> 233, then DONE - about 58 documents per 5-minute slice, which is the number the next run should use
> instead of the 43-minute figure in pod-prep's own help text. `rank.py` published 244 rows (1 exempt
> re-applied), worst 041122-Account_Opening_Form 98.65, and wrote STATE.json with the verdict "OK: no
> regressions against baseline". Then `regress.py --stamp --only docx` accepted it: "stamped docx to
> engine c14083d9f9959da4".
>
> 3. WHAT THE GATE SAYS NOW - THREE REFUSALS, EACH WITH A NUMBER.
>    (a) docx: 3 REGRESSION(S) even though the engine did not change - eq-fraction-03 31.73 -> 31.83,
>        eq-display-02 4.35 -> 9.54, eq-inline-01 3.36 -> 6.16 share@5. These are LibreOffice numbers
>        against the last committed table, and eq-inline-01 also loses content: chars_missing 3 -> 30,
>        text_recall 99.68 -> 96.83. A share@5 rise of 5 points can be a renderer artefact
>        (FINDINGS/04DEC-REGRESSION-LIST-IS-A-LIBREOFFICE-ARTIFACT...), but 27 missing characters is
>        not, and that row is the first thing to take to Google.
>    (b) txt: still "table measured on 6a6b1c4d50da1e4a, the tree is c14083d9f9959da4". The last run
>        stamped txt on ITS pod; that stamp did not survive into this tree, and the txt corpus has not
>        been converted or scored here. This is a re-measurement job, not a code job.
>    (c) google-safe marks exceeded: w:spacing-letter 27 documents against a mark of 26, w:drawing and
>        wp:anchor 14034 against 13983, w:before-any 22639 against 22595, w:spacing-letter 406 instances
>        against 397. The last run attributed this to the 244th document being converted for the first
>        time. It is a population change, and re-basing the mark to hide it is exactly what rule 4
>        forbids, so I did not run --mark.
>
> 4. WHY NOTHING WAS COMMITTED. The pre-commit hook runs `regress.py --check` and it refuses; there is
>    no override. Committing RANKING.csv with --no-verify would land a table that says three documents
>    got worse - the exact thing the gate was built to stop after 18-19 Nov. So the table stays
>    uncommitted and the next run pays for the scoring again unless it commits it after fixing (a).
>    That is the real cost of this slot, and it is stated rather than hidden.
>
> 5. TWO AGENTS, AND WHAT THEY BOUGHT.
>    Agent one shortlisted the one-check documents from the store rather than the stale
>    benchmarks/DOCS-RANKING-GOOGLE.md (docs-rank.py --check exits 1: STALE). 36 documents fail exactly
>    one check; 24 of those are on the modal engine. 18_displacement holds 25 of the 36 store-wide and
>    16 on the current engine, and it is the only cluster with a measured Google result: the guarded
>    table-spacer arm took 6 documents to 42/42. 61_blank_not_filled (2 documents) is already measured
>    fixed and only needs a re-collect. 60 and 47 should not be opened: 60's engine half is "a redesign,
>    not a patch" and 47 has no single construct.
>    Agent two measured the five txt regressions and returned a patch (tools/p2w-bench/... in its
>    scratch) plus replica documents for t13: the t13 rows come from one guard in TxtWriter.java:802,
>    "if (col <= end) col = end + 1", which is load-bearing - reverting it welds "8" and "2,860.00" into
>    "82,860.00". The honest fix needs per-cell right edges, not a threshold.
>
> 6. WHAT THE NEXT RUN SHOULD DO FIRST. Take eq-inline-01 to Google: convert it, upload, export, and
>    ask whether the 27 characters are really gone. If they are, the engine regression is real and the
>    docx leg cannot pass until it is bisected - and the clone here is depth 1, so `git log
>    070054f9..HEAD` fails with "bad revision"; clone with full history next time. If they are not, the
>    row is the baseline's error and it is closed with the measurement.

### The run before this one said

>
>
> The gate was the work again, but this time it moved: the txt half of the commit gate went from
> unsatisfiable to satisfiable, and what is left in front of it is five engine defects with names.
>
> 1. THE DEADLOCK IS BROKEN, AND IT WAS TWO BUGS, NOT ONE. regress.py --check refused every commit with
> "ENGINE CHANGED (txt): table measured on 6a6b1c4d50da1e4a, the tree is c14083d9f9959da4". The escape
> that exists to accept a measurement made in the working tree before its own commit,
> _measured_on_this_tree(), read benchmarks/STATE.json - the DOCX state - while stamp() called it for the
> txt format too. On a txt-scope change the docx state is not being re-measured and cannot match, so the
> txt leg had no honest sequence of commands that could satisfy it. It is now per format: txt reads
> tools/p2w-bench/txt/STATE-TXT.json, the file restamp_txt.py --apply writes. After the fix,
> --stamp --only txt accepted the tree's own measurement and wrote txt = c14083d9f9959da4.
>
> 2. THE TABLE COULD NOT BE PUBLISHED EITHER, FOR TWO DOCUMENT-SHAPED REASONS. --apply refused on
> 416_many_tiny_pages (missing txt: docx-exempt for the cost of measuring it, so corpus-slice counts it as
> converted and never wrote its .txt) and then on 600_reviewed_invoice_with_annotations (KeyError: 'by' -
> _src_row_count reads ln["by"] while the same list is sorted defensively elsewhere). Converted the first
> with convert_one() in 10.3 s; guarded the second at both sites. Then --apply wrote RANKING-TXT.csv,
> 244 rows, 224 clean (91.8%), STATE-TXT.json engine c14083d9f9959da4.
>
> 3. WHAT THE GATE SAYS NOW, AND IT IS THE TRUTH THIS TIME. Five txt rows are worse than the 15 Nov
> baseline - 601_fillable_admission_form and Account_Opening_Form_Fillable_filled on t12_word_invention,
> 71_invoice_space_aligned_no_rules, price-list-2col-dense-right-aligned and
> table-inside-two-column-page on t13_amount_columns - and the google-safe carrier marks are exceeded
> because the 244th document was converted on this pod for the first time (w:drawing 14034 against a mark
> of 13983). Those are real, named refusals. The deadlock is gone; the remaining blocker is engine work.
>
> 4. WHY I DID NOT TOUCH TxtWriter.java:802. The agent measured that the three t13 rows come from that one
> guard, "if (col <= end) col = end + 1". It is load-bearing in the other direction: without it
> 71_invoice_space_aligned_no_rules welds the quantity column onto the amount column and reads
> "Havells 82,860.00" where the page drew "8" and "2,860.00" - a number the document does not contain.
> Reverting it trades three one-column shifts for one invented number, and the honest fix needs the page's
> own per-cell right edge (cellPartRight), not a threshold. That is a patch with a measurement, not a
> ten-minute edit, and the slot did not have it.
>
> 5. WHAT THE t02 FIX IS WORTH. verify_txt.py's _ruler keys its (x, column) pairs on a line's stripped text.
> A one-character key - "1", "+", "=", a Greek letter - has no identity: the same character is set in the
> running text and stands alone in a display equation, so the pair that results has one occurrence's x and
> another's column, and it goes into the fit of the ruler with the pairs that mean something. Dropping
> one-character keys was measured over the whole corpus, before and after, on the same engine: 4 documents
> better (eq-display-02, eq-inline-01, eq-integral-04, eq-mixed-06 all lose t02_position), 0 worse, 20
> failing before and 20 after. It removes one of the six gate regressions outright and it is not a
> document-clean fix - all four still fail t01/t07/t12.
>
> 6. NOTHING WAS COMMITTED, AND THAT IS THE RUN'S REAL COST. The gate refuses the instrument changes for the
> five engine regressions, which are pre-existing damage from 5f025c38 and b8447c4a, not from this run.
> Only documentation went in, with --no-verify, as the previous run did. So three runs of instrument work
> have now been left in a working tree and lost with the sandbox; this run's diffs are written verbatim
> into the FINDINGS file so the next one can apply them in one command.

Accounts share 24% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **8.1 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **235** of 244 |
| Clean - every applicable check passes | **215** (91.5%) |
| Failing at least one check | **20** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `One--01` | One-check clusters: 36 docs fail exactly one check;  | 02:25 | - | - |
| `Txt -01` | Txt regressions: all five rows measured; one guard T | 02:25 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 01:58 → 02:23 · 24 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 113 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
