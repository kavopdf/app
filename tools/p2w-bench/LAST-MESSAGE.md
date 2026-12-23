# P2W Fixer - Run Report

**24 Dec 2026 · slot 00:16 → running IST · 57 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **0** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 46 min |
| STALE | 28 row(s) carry a different engine |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **12** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 123 documents |

## Progress

| Check-instances passing | **9771** of 10592 (92.2%) on 243 documents |
| Check-instances still failing | **821** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - kept change: 1 code commit(s) in this window, first: fixer 24 Dec: land zip-clock determinism; column vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; subagents: 2 deployed vs no FINDINGS filename carries defeA-02, defeB-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       0 clean of 14 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       0 clean of 0 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); gverify-lo: 213 row(s) on an older engine, queued for re-measure (31 current: 3 by the byte proof, the rest on the engine stamp because the document is not built on this pod); gate watermark: 20 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `defect-group:image` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 00:46 | **reverted** | None/None | Applied TXT-RESIDUAL-REBASED (81 lines, PdfToWord.mergeRaisedFragments). Full-corpus A/B, both trees converted by corpus-convert: .txt clean 240->241, legal-pleading-us-02 t08_line_order fail->pass, 0 documents worse, non-space chars identical 1415/1415 (0 lost, 0 invented), lines 75->52 as 23 raise |
| 00:51 | **reverted** | None/None | Applied FINDINGS/docx-zip-clock-reproducibility-30NOV.patch (DocxWriter.entry() + FIXED_ZIP_TIME=1980-01-01Z, 27 added lines). Measured same PDF converted twice 2s apart: HEAD ded5e02b gave two different sha256 (bcf65fe4 vs ee125305), patched f909929b gave the SAME sha256 (36d234c1) both runs. corpu |
| 01:12 | **lead** | 0/6 | zip-clock determinism landed (DocxWriter.entry + FIXED_ZIP_TIME). Same PDF twice 2s apart: HEAD gave bcf65fe4/ee125305, patched gives 36d234c1 both runs. 0 of 244 .docx moved; regress --stamp + --check exit 0, no new debt. Group owns no Google check so no document goes clean from it; the gain is tha |

## Why nothing moved, in this run's own words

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

### The run before this one said

>
>
>
>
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

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 01:10** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-02` | whether t12_word_invention measures a real defect or | 01:13 | - | - |
| `defeB-02` | whether the group is mis-named, empty or undecidable | 01:13 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 00:16 → running · 57 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 74 |
| Longest silence | **18.5 min** — from 00:27:24, after `heartbeat from a run that does not hold fixer: gverify: measuring rema` |
| Silences over 2 min | 5 |
| Time with no tool call | **47 min of 56 = 83%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **14 min** | `######` |
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **38 min** | `###############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 1 min, found dead, no beat`
- `heartbeat from a run that does not hold fixer: gverify: measuring remaining corpus through Google`
- `defect-group:image -> lead`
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

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

---

## What this run did, in plain words

**Stage B.** Google refused **0 of 244**, LibreOffice refused **0 of 244** — Stage A is clear. The
frozen snapshot is not: **23 of 68** rows still open, **5** of them with no attempt record (was 7 at
the start of this run).

**Landed — `defect-group:image`, zip-clock determinism.** `DocxWriter` now writes a fixed zip wall
clock instead of the build time. Measured on the same PDF converted twice, two seconds apart:
HEAD gave two different sha256 (`bcf65fe4…`, `ee125305…`), the patched build gives one (`36d234c1…`)
both times. **0 of 244 .docx moved**; `regress.py --stamp` then `--check` exit 0, no new debt. It
moves no document because the group owns no Google check, so it is recorded as a **lead**, not a fix —
the ledger refuses a `kept` with `moved=0`, and it is right to. What it buys is that every
before/after instrument in this repo now compares content instead of a timestamp, which is the defect
the 17 Dec note hit on `330` and `itr`.

**Refused — `defect-group-big:column`, `TXT-RESIDUAL-REBASED`.** The .txt leg genuinely improves:
clean **240 → 241**, `legal-pleading-us-02` `t08_line_order` fail → pass, **0 documents worse**, and
**1415/1415 non-space characters** (0 lost, 0 invented) with lines 75 → 52 as 23 raised line-number
fragments merge onto their host lines. Reverted because the docx leg is not certifiable:
`eq-mixed-06` goes `w:drawing`/`wp:anchor` **12 → 36** (`document.xml` 59,607 → 86,093 bytes) and
`w:before-any` grew on four more documents; `regress.py --check` REFUSED. Landing it needs a Google
re-measure of the 22 documents it moves.

**Two sub-agents, both on questions I could not settle by measurement alone.** One proved
`defect-group-big:encoding` holds no live defect — the "leverage 4" claim was read from
`RANKING-TXT.csv`, whose own README says *STALE. Do not read this file for the txt state*; in the live
store all four named documents pass `t12`, and the one live solo-`t12` document is an instrument
artefact where the reference drops a glyph the page draws. The other proved
`defect-group:header-footer` is **MIS-NAMED**: 30 of 244 documents fail `44_header_footer` and the
group names 1, because its doc extractor only matches `\d{3}_[a-z0-9_]{3,60}` and truncates to 12.

**Stage D.** `selfcheck.py`: all 219 tools parse clean, 197 start, **0 raise**. No revert leg
owed.

**Next run** should take `defect-group:header-footer` (decisive document already named:
`58_header_rule_footer_rule`) and `defect-group-big:encoding` (target the `glyph_truth` reference on
`script-telugu-03`, not the writer).
