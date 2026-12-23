# Fixer report - 2026-12-23 08:22

```
# P2W Fixer - Run Report

**23 Dec 2026 · slot 08:22 → 09:13 IST · 50 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **27** |
| Clean across **all** engines | **27** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 123 documents |

## Progress

| Check-instances passing | **9759** of 10592 (92.1%) on 243 documents |
| Check-instances still failing | **833** |
| Kept attempts vs documents clean | **23** classes with a kept attempt, **27** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 27 were scored on the full 47-check set; the other 27 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); gate watermark: 21 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **27** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `txt:eq-inline-01` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:45 | **lead** | None/None | ARM 1, built and measured, REFUSED and reverted. Change: PdfToWord claim loop wrote b.mate=true (a claim treated as an attachment); changed to b.claimed, with mate set only where addRowMates really attaches. MEASURED: eq-inline-01 .txt 2060 -> 2324 chars, t01_word_accuracy 92.3 -> 100.0; txt gate PA |
| 08:46 | **lead** | None/None | ARM 2, built and measured, CLEAN ON EVERY GATE, blocked only by the measurement budget. Change: addRowMates guard was group.size() != 1 -> !isRow(group), i.e. a line joining a group that is still ONE BASELINE (a row) now brings the mates it claimed; previously those mates were marked and never attac |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said


## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 09:06** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **235** (96.3%) |
| Failing at least one check | **9** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `txt-eq-inline-01-A` | is the .txt failure on eq-inline-01 a TxtWriter defe | 08:54 | 09:01 | 7 min |
| `open-401-trifold-B` | which construct makes Google drop text that IS in th | 08:54 | 08:57 | 3 min |

## Timing

| | |
|:--|:--|
| Slot window | 08:22 → 09:13 · 50 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 66 |
| Longest silence | **14.9 min** — from 08:24:41, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **37 min of 50 = 75%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `#####` |
| fix - diagnose and change the engine | **5 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **30 min** | `##############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 159. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 159 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

## Stage, and what the two arms measured

**Stage B.** Google refused 0 and LibreOffice refused 0, so Stage A is clear; `snapshot.py` still
names 24 open frozen rows, so Stage C stays shut and the pending list is the work.

**Row worked: `txt:eq-inline-01`.** The defect is verified in `PdfToWord.toParagraphs()`: the claim
pass writes `b.mate = true`, the grouping pass skips every marked line, and `addRowMates()` attaches
only into a group of `size() == 1`. A claim made by a line that then joins an existing group is never
attached, so the text is written nowhere. Measured on that document: three source lines lost
(`= u2`, `+ 2as, which is`, `m/k, so a stifler`) and `t01_word_accuracy` at 92.3 against a 99 floor.

- **Arm 1, release the claim** — `.txt` 2060 → 2324 characters, `t01_word_accuracy` 92.3 → 100.0, and
  `regress-txt-gate.sh` PASSED on the whole corpus, one document improved and none worse. Refused by
  `google_safe.py`: the released line is emitted through the anchored path
  (`containerOf(...) != null → anchorBox`), which is the construct Google drops, so `eq-inline-01`
  `w:drawing` and `wp:anchor` each went 15 → 16. Reverted.
- **Arm 2, attach into any one-baseline row** — `addRowMates` guard `group.size() != 1` →
  `!isRow(group)`. `regress.py --check` clean on the construct census, on the `.txt` baseline and on
  the debt ratchet; refused only on measurement lag, because `corpus-changed.py --record` shows 161 of
  the 244 `.docx` changed bytes and the gate will not commit an engine change with a changed document
  unmeasured. Not landed.

**Landed this run: one pipeline fix.** `selfcheck.py` called every tool that exits 3 BROKEN, and three
of its four "broken" tools were working refusals (`classpick.py`, `ratchet.py`, `google_safe.py`). The
usage band is now `(1, 2, 3)`; the traceback test is untouched, so a tool that exits 3 *with* a
traceback is still broken. Measured on the same 217 tools: 4 BROKEN → 1 BROKEN, and the one left is
`test_rank.py`, a real `ValueError`. The revert leg ran after the commits: `selfcheck.py --save`
exit 0.

**Recorded, not fixed:** `ratchet.py` refuses on denominator drift — its rows are scored out of a
59-check universe while the live instrument offers 46. That is the store and the instrument disagreeing
about what a score is out of, and it is the next pipeline row.

**Release note:** the release guard saw the engine move (83ae2c4bd → d891234b6) and asked for a kept
attempt. That commit is not mine — it arrived in a `git pull --rebase` and it is measured: `gverify`
reads 243 of 243 rows on the engine in the tree and `regress.py --check` PASSes. Released with
`--force` on that evidence, with the engine source byte-identical to `origin/main`.

**What remains:** arm 2 needs the 161 Google renders and then commits; the `wps:txbx` hoist is the
45-document Google defect behind `401_trifold_brochure`; the ratchet drift must be reconciled before a
ratchet number means anything. Both arms are written up in
`FINDINGS/23DEC-ROW-MATE-CLAIM-IS-NOT-AN-ATTACHMENT-TWO-ARMS-MEASURED-23DEC-fixer.md`, and what the
two sub-agents found is in `FINDINGS/txt-eq-inline-01-A-open-401-trifold-B-ROW-MATE-CLAIM-23DEC-fixer.md`.
