# P2W Fixer - Run Report

**25 Dec 2026 · slot 10:56 → running IST · 34 min**

## Stage, and what this run did

**STAGE B.** Google refused **0 of 243** and LibreOffice refused **0 of 244** (`gverify.py --report`),
so no page-count row is the work. The gate is the frozen snapshot: **68 frozen, 17 still open, 0
undecided** at the start; `classpick.py` refused with PENDING FIRST. Google clean **28**, LibreOffice
clean **74** - read from the tools, not carried forward.

**1. `defect-group-big:ledger`, attempt 10 of 10 - LANDED, ROW CLOSED (`7b6713a56`).**
The gate was a property of the pod, not of the repository. Two clones of ONE commit
(engine `f909929be1cbc03c`) disagree: on a built pod `_record_current` reads 244 of 244 Google
records current, `pending.py` 153 rows / 66 regression rows, snapshot **17** open; on a fresh clone
with no corpus `.docx` (measured by pointing `gverify.OUT` at an empty dir) 212 of 244, 154 rows /
75 regression rows, snapshot **19** open. The two extra frozen rows are
`regression:332_bom_on_drawing` and `regression:333_datasheet_spec_tables`, whose store `docxml`
(ec9c1c63..., ccb75243...) IS the hash this pod's build emits - proxy rows on a built pod, fresh
regressions on a cold one, because `_record_current` fell back to the engine string when
`_docxml_sha` answered None. Patch: `gverify._manifest_docxml(name)` reads the committed build
manifest `benchmarks/DOCX-HASHES.json` (sha256 of word/document.xml per document - the same
quantity `_docxml_sha` hashes) and `_record_current` uses it before the engine string; freshness
fails closed (manifest trusted only when its `at` >= the newest commit touching `app/src`). After:
cold pod 244 of 244 current, 153 rows / 66 regression rows - identical to the built pod; warm pod
unchanged. The 10th attempt closes the row: **snapshot open 17 -> 16**.

**2. `defect-group-big:measurement`, attempt 7 of 10 - LANDED (`16dd460c1`).**
`_fit_costs` re-derives the page-fit decision with two LibreOffice renders on every conversion and
never writes it down. The committed store for `table-across-page-break-repeated-header` alternated
`52181ee5` (restored, 44/47) <-> `dab66ccb` (kept, 45/47) for **50 consecutive measurements across 8
engine stamps**, one-for-one with the score, with no commit touching the pass. Patch: the decision
is recorded under sha256(word/document.xml) of the unfitted bytes in `PAGE-FIT-DECISIONS.jsonl` and
reused. Measured with `_share5` stubbed, same docx: HEAD first=True second=False (4 render calls);
patched first=True second=True (2 calls). Inert today - no decisions file in the tree, no document
byte moves; `regress.py --check` PASS.

Patches in hand: 2. Landed: 2. Rows closed: **1** (the ledger row, at its limit). Attempts this run:
**2**, on 2 frozen rows. No engine change; corpus untouched; `selfcheck.py --save` exit 0 (219
parse, 5 start, 0 broken); `regress.py --check` PASS after each commit.

**Subagents: 2 deployed, both returned inside this run, neither edited a file.**

* `frozen-row evidence audit` - none of the 17 frozen rows is held by stale evidence: 16 name
  documents that still fail a check their own files name. One exception: `defect-group:txt-structure`
  has earned closure for the defect its own files name (its `t16_columns` check now passes; the 4
  documents still failing t16 are named in the `column` and `gate` groups, not in this one).
* `measurement determinism` - the page-fit keep branch is still open after 697cd21c3: the
  `a is None or b is None` branch is logged, the `b <= a + 0.05` branch and the `_keep is None` path
  are not; the 50-alternation is not a rare 280 s timeout. Named the bounded patch attempt 7 landed.

## What remains

**16 frozen rows still open** (was 17). Closest to closing: `defect-group-big:text-position` (8/10,
two attempts from its limit) and `defect-group-big:measurement` (7/10). Next run should take
`defect-group-big:text-position`. The measurement arm to measure next: a full conversion with
`PAGE-FIT-DECISIONS.jsonl` populated - two consecutive conversions of
`table-across-page-break-repeated-header` must give the same word/document.xml.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 115 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **40** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9771** of 10592 (92.2%) on 243 documents |
| Check-instances still failing | **821** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-23T01:03:17 (53 h ago); gate watermark: 16 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 09:35** |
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
| Slot window | 10:56 → running · 33 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 24 |
| Longest silence | **18.0 min** — from 11:09:25, after `corpus-slice: 7 of 7 converted` |
| Silences over 2 min | 3 |
| Time with no tool call | **23 min of 30 = 77%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `#####` |
| build - compiling the engine | **4 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `#############` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `Stage B; snapshot 17 open; taking defect-group-big:ledger attempt 10; 2 subagents`
- `landed gverify manifest fallback (commit 7b6713a56); defect-group-big:ledger attempt 10/10 -> row SKIPPED, sna`
