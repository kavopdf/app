# Fixer report - 2026-12-22 18:54

```
# P2W Fixer - Run Report

**22 Dec 2026 · slot 18:54 → running IST · 49 min**

## This run, in its own words

**Stage B.** Google refused **0 of 243**, LibreOffice refused **0 of 244** - both read from
`gverify.py --report` in this run, not carried. So `pending.py` is the work: **183 rows**, 153
closeable by a patch, 0 blocked on a Google measurement, 30 with no verdict. `classpick.py` refuses
a new class ("PENDING FIRST: 31 item(s) you can close").

**One patch landed** (`selfcheck.py:64`): a non-zero exit that *answered* is a working tool. The rule
forgave exit 1 and 2 only, and this pipeline's own gates refuse with **exit 3**, so `ratchet.py`
(the regression rule), `classpick.py` (the class gate) and `txt_rank.py` were reported BROKEN on
every run. Measured: rc 3 with 2076 / 187 / 536 bytes of prose on stdout and no traceback. After:
`FIXED classpick.py, ratchet.py, txt_rank.py`, with 22 real tracebacks and timeouts still reported.
`regress.py --check` PASS before the commit. Proven not to be a weakened detector with three
synthetic tools: silent `sys.exit(3)` still BROKEN, a raise still BROKEN, an answered exit 3 working.

**No row closed.** Row 1 `open:balance-sheet-and-profit-loss` is at **attempt 2 of 3**, 45/47 in
Google, failing `18_displacement` and `44_header_footer`. Four arms were built and measured through
`probe.py` against a **kept Google export** (16 s each, reproducing the stored verdict exactly):

| arm | pages | checks | share@5px | median disp | verdict |
|---|---|---|---|---|---|
| HEAD | 2 | 45/47 | 63.39 % | 8.16 pt | - |
| A give the footer its gap back | **3** | 41/47 | **100.00 %** | - | worse - the FOOTERGAP shave is **necessary** |
| B box 1.18 -> 1.43 em, blunt | 2 | 44/47 | 68.26 % | - | worse - loses `23_line_pitch` |
| C double the top gap | 2 | 45/47 | - | - | no effect - the top gap is not the defect |
| D per-row box, clamped, 152 cells | 2 | 45/47 | 69.28 % | **6.72 pt** | better on two axes, share5 up 5.9 - not landable |

Arm A is the one that matters for every later run: the 183 pt footer displacement is the **price**
the engine pays to keep `01_page_count` at 2. Any run that "fixes" the footer by giving the gap back
is a Stage A regression. Arm D is the first that pays the pitch and keeps `23_line_pitch`; the next
run should tune the box **down** from 200 tw, not up from 1.18 em.

**.txt, measured today** (`txt_rank.py --all`): **233 clean of 244, 11 failing**, `t01_word_accuracy`
5, `t07_symbol_counts` 4, `t06_encoding` 2, `t09_page_furniture` 2, `t12_word_invention` 2,
`t03_symbols` 1, `t08_line_order` 1. `RATCHET-TXT.json` is stamped under a different check set
(`6e5ba198cf36` against live `0172190e0a42`, 12 checks) so the .txt ratchet is comparing **nothing**;
`txt_rank.py --ratchet` refuses to replace the marks without a reason, and resetting a guard that
catches .txt regressions without a measurement proving the universe moved would be silencing a
detector, so it was left refused and recorded instead. `restamp_txt.py --report` still works:
"244 scored | 0 newly clean, 0 newly failing, 244 unchanged".

**Subagents: two deployed.** (1) *"Google table row pitch"* found the mechanism and the constant:
Google lays a **10.00 pt** cell line box at `w:sz="14"`/`14.4` where `GOOGLE_LINE_EM = 1.18`
(`DocxWriter.java:254`) predicts 8.5 pt, and `hRule="atLeast"` lets the taller box become the row's
pitch; it also corrected a fact I had wrong (the cell paragraphs are `w:line="10"
w:lineRule="exact"`, a 0.5 pt hairline, not `lineRule="auto"`). (2) *".txt half inventory"* returned
nothing - its sandbox was empty and it said so instead of inventing numbers; I did that inventory
myself with `txt_rank.py --all`.

**Revert leg: no revert, and why.** `selfcheck.py --save` names one `NEW`, `step.py`. It is a clock,
not a break: `step.py --help` answers with a usage line and exit 0 in **29.0 s** against
`TIMEOUT = 25`, and the timeout is raised at `selfcheck.py:48` and returned at `:51`, before any line
the patch touches. Reverting would restore the exit-3 defect to clear a false positive. That
`TIMEOUT` is below the answer time of at least five tools is left as the next run's work.


---

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 125 documents |

## Progress

| Check-instances passing | **9699** of 10543 (92.0%) on 242 documents |
| Check-instances still failing | **844** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - gverify engines: 2 engines over the 2 row(s) that are not this tree's document: a252139c6eb989ca=1, bd92cc904b0c3beb=1 vs those rows are a sum across builds; 242 row(s) are the tree's document (242 by the byte proof, the rest on the engine stamp because the document is not built on this pod); subagents: 2 deployed vs no FINDINGS filename carries openA-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       0 clean of 30 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 31 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Restamp proof | 153 restamped row(s): 153 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (101 h ago); gate watermark: 21 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **242** re-measured on this engine - **2** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 2 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:13 | **reverted** | None/None |  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 19:37** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `openA-02` | which XML construct makes Google lay a taller table  | 19:39 | - | - |
| `txtB-01` | inventory of the 11 failing .txt documents | 19:40 | 19:40 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 18:54 → running · 49 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 127 |
| Longest silence | **8.5 min** — from 19:13:13, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **23 min of 47 = 50%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **17 min** | `#########` |
| build - compiling the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `###########` |
| record - attempt, handoff, class rows | **2 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 182. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 182 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
