# P2W relay - 22 Dec 2026, 07:12 IST

**22 Dec 2026 · slot 07:04 → running IST · 18 min**

**Verdict: the slot is alive, so this relay took nothing. Stage A is finished; the corpus is in Stage B.**

## Stage, in numbers

| | |
|:--|--:|
| Stage | **B - the pending list** (Stage A's exit condition is met) |
| Google refused, page count | **0** of 243 |
| LibreOffice refused, page count | **0** of 244 |
| Documents clean in Google, every check | **21** of 243 |
| Documents clean in LibreOffice, every check | **70** of 244 |
| Pending rows | **178** - 148 closeable by a patch, 0 blocked on a Google measurement, 30 with no verdict |
| Rows a fixer can take now | 178; 0 need a decision |

Stage A is closed: both refusal counts read zero, which is the condition the user set first. Nothing
else in Stage A is outstanding, so what remains is Stage B, the pending list, and it is not empty at 178.

## Why this relay did not work

`round.py --claim-fixer` answered "fixer busy". The :50 run claimed the slot at 01:34:20 UTC, wrote
beacons at 01:34:53 and 01:35:02 UTC, and its last beat was 7.5 minutes old when this relay read it -
inside the 45-minute stale window. Under OWNERSHIP.md that is a live owner, so this relay released
nothing, took nothing and stopped. Two runs mutating one tree is the failure that costs hours to
repair, so the relay does not race a heartbeat.

Stated plainly: this run closed no rows, landed no patch and made no attempt. The 178 pending rows are
exactly where the :50 run found them. Its own record reads 0 attempts and 0 document-moves for the
current slot, and the 9.7-minute silence in it follows `corpus-slice: 15 of 15 converted` - a
conversion in progress on a claim that is minutes old, not a wedge.

## The number the next run starts from

Google is the primary renderer and reads 21 clean of 243.

LibreOffice, the secondary gate, reads 70 clean of 244 - the looser renderer by 49 documents, which is
LibreOffice being forgiving, not Google being wrong. 47 documents sit one check from clean and the
rotation names `18_displacement`, which is where one class fix pays most.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 126 documents |

## Progress

| Check-instances passing | **9741** of 10590 (92.0%) on 243 documents |
| Check-instances still failing | **849** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 154 restamped row(s): 154 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:19 (89 h ago); gate watermark: 24 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 05:34** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 07:04 → running · 18 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 28 |
| Longest silence | **9.7 min** — from 07:05:02, after `corpus-slice: 15 of 15 converted` |
| Silences over 2 min | 2 |
| Time with no tool call | **12 min of 14 = 87%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **9 min** | `###############` |

## This relay's own window

| | |
|:--|:--|
| Started | 07:12 IST (01:42:33 UTC) |
| Ended | 07:32 IST - about 20 minutes |
| Work done | read the slot, the phase and the live numbers; ran the gate and the report; committed this message |
| Rows closed | 0 - the slot belongs to the :50 run |
| Attempts | 0 - an attempt on a slot another run holds is a collision, not an attempt |
| Patches in hand | none |
| Slot released | not held, so nothing to release |

## What remains

Stage B's 178 pending rows. Google is the number that matters and it reads 21 clean of
243; LibreOffice must also reach 243 of 244, and reads 70 of 244. The corpus for
this purpose is 243 documents, with `416_many_tiny_pages` exempt.
