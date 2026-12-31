# P2W Fixer - Run Report

**31 Dec 2026 · slot 20:02 -> running IST**

## Which stage, and the two numbers that decide it

**Stage C - new document fixing.** Google refused **0 of 244**, LibreOffice refused **0 of 244**; the
gate snapshot is CLEAR (68 frozen, 0 still open, 107 deferred - the deferred list is not the work
order). Google clean **45 of 244**, LibreOffice clean **79 of 244**, .txt clean **243 of 244**.
Google is the primary number and it is quoted first.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **45** |
| **Clean - every check offered, derived by truthnow.py** | **45** of 244 |
| Engine the count describes | 7e2fef3ec862abd5 |
| Age of that measurement | 465 min |
| Clean across **all** engines | **45** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **79** on the engine in the tree, **79** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9922** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **717** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **45** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **45** of those 45 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 6.8 h ago vs nothing re-measures it on a schedule |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (99 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-114.18%** — mean 6.71 → 14.38 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **45** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## Patches in hand

| | |
|:--|:--|
| landed | **0** this run. One pipeline fix: `HANDOFF.json`'s next-run block cited two `FINDINGS/ATT100-*.md` files that are not in the repository - the block told the next run to trust a measurement it could not read. The measurement is now quoted inline instead of cited by a missing file. report.py self-check: 3 disagreements -> 1 (the standing .txt age row). |
| engine | **unchanged** - `7e2fef3ec862abd5`; nothing built, nothing converted, 0 of 244 `word/document.xml` moved |
| built and measured | **0** - no engine arm was built this run |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 20:12 | **lead** | 0/None | attempt 101 (31 Dec, this run): DIAGNOSIS ONLY - 334_patent_document's single failing run ('Dated this 18th day of March 2024.', 7 pt, dy -25.93) is a gap written 25.0 pt short: docx before+line 5178 tw = 258.9 pt against the source's 283.9 pt top-to-top, and BOTH renderers agree (LO lays it 39.4 pt |

## Why nothing moved

# Why nothing moved: no document became clean this run

**Stage C** (Google refused 0 of 244, LibreOffice refused 0 of 244, gate snapshot CLEAR: 68 frozen,
0 still open, 107 deferred). No engine change was built this run: the slot went to measuring the one
document whose single failing run is a single number.

## What was measured

`334_patent_document` is 41/42, failing only `18_displacement`. Its `n_out` is 2 against a budget of
2, so the clause it fails is clause 3: ONE run, `Dated this 18th day of March 2024.` at 7 pt,
dy **-25.93** pt (tolerance 2.45 pt).

The paragraph is the last in the body and carries `w:before="4938" w:line="240" lineRule="auto"`:
a pitch of 5178 twips = 258.9 pt. The source PDF draws that line 283.9 pt below the previous one.
The docx is **25.0 pt short**.

Both renderers agree, so this is the engine's gap, not a renderer disagreement: LibreOffice lays the
line at 737.2 (39.4 pt above the source's 776.6) and Google at 750.7 (-25.93). LibreOffice also
fails 18_displacement on this document (40/42, re-measured this run with `gverify.py --lo`).

## What it is not

Rendering all 16 of the 47 one-check documents that carry a `w:before` above 1500 twips and comparing
each big gap with the source: 11 of the 16 are within 8 pt of the source's own gap
(`25_signature...` -0.6, `393_spectrum` +0.4, `302_radiology` -2.4, `303_discharge` -3.1,
`payslip-label` -3.7, `374_org_chart` -3.9, `marksheet-university` -4.2, `balance-sheet-and-profit`
-7.6). Only `334` (+25.0), `342_packing_list` (+15.4) and `301_lab_report_panel` (+12.5) are far out.
There is no constant cap and no constant fraction: 334 is an outlier, not a class.

`-Dp2w.debugFlow` on 334: `AUTOPAGE exact=15647 google=20584 extra=4937 budget=16836`, squeeze
f = 0.97146, so `w:before` 5083 -> 4938 (7.25 pt of the 25). The remaining 17.75 pt is the engine's
own placement of the two paragraphs and is not diagnosed yet.

## Why no patch

The diagnosis names a 25 pt gap but not its cause; a change built on a guess would have to be
measured on the whole corpus in Google, and the run had no measurement to justify one. The finding is
written up in `FINDINGS/31DEC-18_DISPLACEMENT-334-GAP-IS-25PT-SHORT-IN-BOTH-RENDERERS-31DEC-fixer.md`.

## Pipeline

`selfcheck.py`: 221 tools, 221 parse clean, 0 broken. One real defect fixed: `HANDOFF.json`'s next-run
block cited two `FINDINGS/ATT100-*.md` files that are not in the repository, so report.py's
self-check read 3 disagreements; after the edit it reads 1 (the standing .txt age row).


## Rows closed, attempts, and what remains

No frozen row is open (snapshot CLEAR) and no class row closed this run. One attempt recorded on
`18_displacement`, outcome **lead**, moved 0: a diagnosis of `334_patent_document`'s single failing
run - the `Dated this 18th day of March 2024.` line (7 pt, dy -25.93 pt, the only run out beyond twice
its tolerance) sits on a `w:before="4938"` paragraph whose pitch, 258.9 pt, is **25.0 pt short** of the
283.9 pt the source PDF draws; LibreOffice lays the line 39.4 pt above the source and Google 25.93 pt
above, so it is the engine's gap and not a renderer disagreement. Of the 16 one-check documents that
carry a `w:before` above 1500 twips, 11 are within 8 pt of their source gap and 334_patent_document is
the worst outlier (+25.0, then 342_packing_list +15.4, 301_lab_report_panel +12.5): no cap, no
constant fraction. `-Dp2w.debugFlow` on it: `AUTOPAGE exact=15647 google=20584 extra=4937
budget=16836`, squeeze f=0.97146 (before 5083 -> 4938, 7.25 pt of the 25); the other 17.75 pt is the
engine's own placement, not yet diagnosed.
What remains: 47 documents one check from clean, all on `18_displacement`; .txt 243 of 244.

## Subagents

None deployed this run. The question the run needed answered (where the 17.75 pt of the 334_patent_document gap goes)
was reached with `-Dp2w.debugFlow` instead.

| | |
|:--|:--|
| Measured | **2026-12-31 13:26** - 6.8 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

| | |
|:--|:--|
| Slot window | 20:02 → running · 13 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 40 |
| Longest silence | **4.6 min** — from 20:06:59, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **4 min of 11 = 41%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `###################` |
| record - attempt, handoff, class rows | **1 min** | `###` |
