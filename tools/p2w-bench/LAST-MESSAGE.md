# P2W Fixer - Run Report

**23 Dec 2026 · slot 21:50 → running IST · 19 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **0** of 244 |
| Engine the count describes | ded5e02b6021dfbd |
| Age of that measurement | 30 min |
| STALE | 28 row(s) carry a different engine |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9815** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **824** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - run window: RUN.json says this run began at 21:50 vs TIMELINE.jsonl records the claim at 21:22, so the window was reset and the duration is short; subagents: 2 deployed vs no FINDINGS filename carries charA-01, eighB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       0 clean of 14 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       0 clean of 29 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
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
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:59 | **reverted** | None/None |  |

## Why nothing moved, in this run's own words

> Nothing moved a document to clean because the two arms this run could land were both measured and
> both were refused by their own numbers.
>
> The first, on `defect-group-big:annotation`, hoisted a sticky note's `/Contents` into the .docx body
> so that check `50_annotation_text` would pass. It did pass - and the document went 38/44 to 37/44 in
> Google and 38/44 to 37/44 in LibreOffice, because `05_chars_extra` and `45_char_accuracy` then
> failed. Two checks of the same 42-check set demand opposite things about the same 39 characters, and
> no engine change can satisfy both. The resolution is not an engine change: it is scoping check 50 to
> the annotation types a page paints, which is what `verify_txt.py`'s source truth already does with
> `if _ty not in (2, 13)`. That is committed (`3bac01c60`) and takes 600 to 39/44 on both renderers
> without losing a check - but it does not make 600 clean, because 600 still fails five other checks.
>
> The second, on `defect-group-big:font`, was today's own finding's "cheapest landable arm": the 22DEC
> drawn-size patch, 40 added lines in one file, applying cleanly. Built and measured, it renders
> `041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` at 12 pages where the source
> has 9. HEAD refuses neither. So the arm does not move two documents from failing to passing; it moves
> them into the refused state, which is worse than any score, and it was reverted.
>
> The reason neither could become a clean document is not effort. `report.py` says 44 documents are one
> check from clean, and none of them is one of the two rows this run worked. The rows the snapshot
> still owes are not the rows that are one check from clean, and that gap is the finding.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 20:41** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `charA-01` | which hypotheses the 33 recorded findings already me | 22:09 | - | - |
| `eighB-01` | is each of the 8 undecided rows already decided, and | 22:09 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 21:50 → running · 19 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 15 |
| Longest silence | **14.0 min** — from 21:51:16, after `corpus-slice: 1 of 1 converted` |
| Silences over 2 min | 2 |
| Time with no tool call | **16 min of 18 = 88%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **14 min** | `##################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 1 distinct beat(s) that matched no phase. They said:

- `writing the run report`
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

## The stage, and the two counts that decide it

| | measured this run |
|:--|--:|
| Google refused (page count) | **0** of 244 |
| LibreOffice refused (page count) | **0** of 244 |

Both zero, so Stage A is clear and no `[page-count]` row was the work. Stage B is **not** clear:
`snapshot.py` reads 68 frozen, 23 still open, **8 carry no attempt record**, and `classpick.py`
answers `refused: PENDING FIRST`. The run opened at 10 undecided and closed at 8.

## Patches in hand, and which landed

| commit | what | state |
|:--|:--|:--|
| `3bac01c60` | `verify_google.py`: `50_annotation_text` grades the `/Contents` of the annotation types a page paints (`FreeText`, `Stamp`), and prints every `/Contents` it does not grade with its subtype | **landed**, pushed |
| `e5af52ee9` | `variant-convert.py`: an argument starting with `-` is refused with a usage line and exit 2, so `--help` can no longer convert 244 PDFs into a directory named `--help` | **landed**, pushed |
| `666d83a3a` | the font arm's measured result, and the attempt record | **landed**, pushed |

Two arms were built, measured and **reverted**, and are recorded as attempts, not as successes:

| row | measured | why it did not land |
|:--|:--|:--|
| `defect-group-big:annotation` | 600 goes **38/44 → 37/44** in Google and 38/44 → 37/44 in LibreOffice when the sticky note is hoisted; `50` clears and `05_chars_extra` + `45_char_accuracy` fail | two checks of the same set demand opposite things; resolved on the instrument instead, and 600 now reads **39/44** on both renderers with the same five checks failing |
| `defect-group-big:font` | `041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` render to **12 pages where the source has 9** — both **REFUSED**, where HEAD refuses neither | a refusal is worse than any score; engine and corpus rebuilt at `ded5e02b6021dfbd` |

Rows closed: **0**. Rows given their first decided attempt: **2** (`annotation` 1 of 10,
`font` 1 of 10).

## What remains

    defect-group-big:chars-missing   defect-group-big:column   defect-group-big:encoding
    defect-group-big:ledger          defect-group:audit        defect-group:colour
    defect-group:header-footer       defect-group:image

The next arm this run would take, and why: `defect-group-big:font` again, with the **emission half
alone** — the 22DEC patch with hunk 1 (`g.size = g.sizePt`) removed — on the same two documents. The
diagnosis in that patch is not wrong; the dose is. `defect-group-big:encoding` is the other candidate,
because four of its named documents fail exactly `t12_word_invention` in the .txt store, which is the
only place in this set where a solo-clean document exists.

## Two things the tools said about this run, kept rather than smoothed over

`report.py`'s own self-check prints: *"run window: RUN.json says this run began at 21:50 vs
TIMELINE.jsonl records the claim at 21:22, so the window was reset and the duration is short."* The
slot was claimed at 21:11 IST and worked until the report was written; the beacon was reset under it
by another cron, so the timing block above under-counts. It also prints: *"the charter every run reads
first is stale; run charter.py --write"* — `FIXER-BRIEF.md` still says "0 clean of 14 scored in
Google" where the store says 29 scored.

And the cost of the landed instrument change, stated where it cannot be missed: `_checks_now()` hashes
`verify_google.py`'s bytes, so `regress.py --check` reports the 244 committed rows as "not compared
for displacement - measured by a check code that is not the one in the tree" until the Google leg is
re-measured. The values are unaffected — a census of all 244 PDFs found exactly one document with
annotation text, so no other verdict can move — but the tag is stale, and the next run should
re-measure rather than carry it.
