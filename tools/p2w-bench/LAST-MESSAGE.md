
# P2W Fixer - Run Report

**25 Dec 2026 · slot 21:59 → running IST · 33 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **0** of 244 |
| Engine the count describes | 108b18688a15b3fc |
| Age of that measurement | 3 min |
| STALE | 28 row(s) carry a different engine |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9818** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **821** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 0 were scored on the check code in the tree (sha1:a0450d9e7); the other -28 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | oldest Google verdict 2026-12-23T20:42:18 (44 h ago); gate watermark: 13 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.70%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 22:20 | **reverted** | None/None | ATTEMPT 4/10 (25 Dec, fixer slot 21:0x IST) - THE DECLARATION INSIDE THE 12.75 PT BUCKET (247 tw), THE ONE BUCKET NEVER REQUESTED, IS REAL AND CLEARS NOTHING. Arm -Dp2w.belowBucket=1 in DocxWriter: on a uniform w:trHeight grid longer than ROW_RUNG_MAX_ROWS that Google lays one bucket too tall (laidT |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 21:25** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeT-25` |  | - | - | not recorded |
| `gateC-25` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 21:59 → running · 33 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 28 |
| Longest silence | **16.5 min** — from 22:04:18, after `Stage B: reading the row-height code for the 247-tw below-bucket arm o` |
| Silences over 2 min | 4 |
| Time with no tool call | **27 min of 33 = 84%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `#########` |
| measure or build - a conversion, screen or compile writes no beacon | **16 min** | `#############` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 1 distinct beat(s) that matched no phase. They said:

- `closing out: report committed, 13 frozen rows still owed so the slot stays held`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 148. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 148 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

---

## This run - STAGE B

Google refused **0 of 244**, LibreOffice refused **0 of 244** -> Stage A is closed.
`snapshot.py`: 68 frozen, **13 still open**, 135 deferred. `classpick.py` answers
`PENDING FIRST: 13 frozen row(s) still open` -> **Stage C is not open**.

| | |
|:--|:--|
| Rows worked | `defect-group-big:table`, attempt **4/10** |
| Rows closed | **0** - the snapshot still reads 13 open |
| Patches in hand | **0** landed; the one arm built this run was measured in Google and reverted |
| Attempts | **1** real attempt (below) |
| Sub-agents | **2** deployed, both read-only, both answered |
| Pipeline fix | **1** (stage D): the `collect()` engine-stamp refusal now names the property-arm remedy |

### Attempt - `defect-group-big:table` 4/10: the declaration inside the 12.75 pt bucket (247 tw) - reverted

The 23 Dec sub-agent read named one untested gap: every `w:trHeight` this writer emits on a
pitch-bound grid (260, 250, 262) rounds to the same laid height, `laidTw = 270 = 13.5 pt`; the
bucket below (`laidTw = 255 = 12.75 pt`) had never been requested.

Change: `DocxWriter` property `-Dp2w.belowBucket=1` (default OFF, HEAD byte-identical) -
`declForLaidTw(B) = 15*(B/15-1)+7`, and on a uniform grid longer than `ROW_RUNG_MAX_ROWS` that
Google lays one bucket too tall, each row takes the bucket below or above the page pitch, whichever
keeps the running laid sum on the page's own pitch. Built (7 s), corpus converted 244/244,
**18 of 244** `word/document.xml` moved. `341_shipping_manifest`: 17 rows 247 + 8 rows 262.

Google, all 18 measured (release `p2w-belowbucket-25dec`, `gcheck --suffix bb25`, 18 of 18 scored):

| | HEAD | arm |
|---|---:|---:|
| Google clean | 28 | **28** |
| documents gained a check | - | **0** |
| documents LOST a check | - | **3** |
| failing check-instances on the 18 | 66 | **69** |
| page-count refusals | 0 | 0 |

The bucket is REAL - the laid pitch moved (341 med_dy 20.8 -> 17.3, 06_rect 7.0 -> 1.7,
351 7.6 -> 2.6, 320 18.3 -> 11.3). The alternation is refuted as a fix: 0 gained, 3 lost.
Reverted; corpus rebuilt at HEAD; all 18 re-measured at HEAD (`p2w-belowbucket-25dec-head`);
store 244 verified, 28 clean, 75 LO, 0 refused; `regress.py --check` PASS.

### Sub-agents

| Agent | Question | Found |
|---|---|---|
| `defeT-25` | next construct on this row after attempt 4 | the `w:sz` rule-width probe (`tblBorders` sz 1/6 vs 341's sz 3) - and a contradiction: DocxWriter.java:9510 says a trHeight-driven row is 13.0 pt either way, which `laidTw(260)=270` contradicts |
| `gateC-25` | which frozen rows can close by proof | none - `skip.py` has only limit-reached or zero-limit exits; `defect-group-big:field` (2/10) is NOT LANDABLE by its own 24 Dec finding and must spend its 8 |

## What remains

13 frozen rows open, all `defect-group` rows: annotation 1/10, chars-missing 2/10, column 2/10,
encoding 1/10, field 2/10, font 1/10, table 4/10, header-footer 8/10, margin 3/10, stamp 1/10,
colour 3/6, image 2/6, audit 3/6.


### Also this run - the displacement comparison was blind on 24 documents

`regress.py --check` listed 24 rows "not compared for displacement - measured by a check code that
is not the one in the tree" (they carried `sha1:ece2ca30`, the tree's `verify_google.py` hashes
`sha1:a0450d9e`). Re-measured the 12 stale Google records in one pass (release
`p2w-checkstale-25dec`, suffix `ck25`, 12 of 12 scored): every failed list identical, so no verdict
moved, and the store is now **244 of 244 on the current check code** - `regress --check` PASS with
no cross-stamp rows.

### Charter refreshed

`charter.py --check` reported FIXER-BRIEF stale (226 scored vs the stores); `charter.py --write`
rewrote it and `--check` now answers: charter agrees with the stores - 244 PDFs, 0 of 38 in Google,
240 of 244 in txt.
