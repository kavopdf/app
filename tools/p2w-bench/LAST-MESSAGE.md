# P2W Fixer — 23 Dec 2026 · slot 19:59 → running IST

**STAGE B.** Both refusal counts read **0**: Google 0 of 244, LibreOffice 0 of 244
(`gverify.py --report`). Stage A is clear, so the gate is the frozen snapshot — and `snapshot.py`
reads 68 frozen, 23 still open, **10 carrying no attempt record**, down from 11 when this run
started. `classpick.py` still answers `refused: PENDING FIRST` on those ten, which is the mechanism
working. The engine is `ded5e02b6021dfbd`, the corpus is 244 documents built on this pod, and
`regress.py --check` PASSes on the full corpus.



## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **0** of 244 |
| Engine the count describes | ded5e02b6021dfbd |
| Age of that measurement | 5 min |
| STALE | 28 row(s) carry a different engine |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 124 documents |


## Progress

| Check-instances passing | **9814** of 10639 (92.2%) on 244 documents |
| Check-instances still failing | **825** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries textA-01, tablB-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       0 clean of 14 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       0 clean of 17 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | gate watermark: 20 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |


## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 20:41** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |


## The `.txt` leg, measured and named

It is the closest of the three measurements: **240 of 244** scored clean, 4 failing
(`report.py`), and each failing document is now named with its number in
`FINDINGS/23DEC-THE-TXT-LEG-IS-THREE-DOCUMENTS-FROM-ITS-TARGET-23DEC-fixer.md` — `script-telugu-03`
by **exactly one** Telugu letter (U+0C32, the `TXT_INDIC_CLUSTER_SPLIT` class, 2 of 3 attempts
spent), `legal-pleading-us-02` by **one** inverted pair out of 18, `eq-inline-01` at 92.3 % word
accuracy against the 99 % floor, and `Prakashan_Print_Fidelity_Handbook` with four checks at once.
Nothing in the tree was changed for this: it is the diagnosis, because that loop costs no Drive call
and no render — rebuild, reconvert, `verify_txt.py` — and it is three documents from its target.


## Timing

| | |
|:--|:--|
| Slot window | 19:59 → running · 59 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 162 |
| Longest silence | **7.9 min** — from 20:10:32, after `pending.py: reading the pending gate` |
| Silences over 2 min | 7 |
| Time with no tool call | **28 min of 54 = 53%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **20 min** | `##########` |
| build - compiling the engine | **16 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `####` |
| record - attempt, handoff, class rows | **2 min** | `#` |



## The two attempts, and the one patch that landed

**1. `defect-group-big:text-position`, attempt 4 — REFUTED, reverted.** The gap is one check:
`18_displacement` fails 208 of 244 in Google and **44 documents fail nothing else**; fifteen of them
are already clean in LibreOffice, so that check is the whole distance between 28 and 72. I rendered
`313_power_of_attorney` through Google and read it span by span against the source: the vertical
error is **+0.50 pt a line, every line, one sign** (-2.34 at the top, +12.88 at the bottom, thirty
lines). It is a renderer difference, not a writer bug — the page is written in the auto construct,
LibreOffice puts back 12.19 pt of line box for that face at 10 pt and Google puts back 12.69. The
arm `-Dp2w.noautopage=1` wrote those pages in the exact construct instead, and **both documents came
back REFUSED, 2 pages for 1** (313 page 2 holds 10 words, 310 page 2 holds 2). The rewrite is what
keeps the sheet at one page; the 0.5 pt a line is its price. Engine reverted, corpus reconverted,
`regress.py --check` PASS.

**2. `defect-group-big:measurement`, attempt 1 — LANDED.** A property arm could not be measured at
all: `gcheck.py` compared the release asset against `/scratch/work/p2w/out` only, so an arm built
into its own directory read as `asset-is-not-this-build` — measured here, `measured 0 of 2 (2 not
measured, 2 refused-or-failed)`. The only way through was to overwrite the corpus build with the
arm's bytes and copy HEAD's back by hand, which is how a store gets a record describing bytes nobody
built. `gcheck.py --build-from DIR` now compares against the arm's own build; verified on the same
asset, refused without the flag and accepted with it.

Committed and pushed: `a57763a66` (the attempt, the instrument fix, the finding), `1bd41f709` (the
two sub-agent readings). `selfcheck.py --save`: 219 tools, 196 start, **0 do not** — the revert leg
is clean. The charter was stale against the stores and has been rewritten (`charter.py --write`).

## Two sub-agents, and what each changed

**Tail-scoping the rewrite — refuted before it was built.** The boundary can only be a block index
and the layout is never re-derived, so it is possible in principle; but the writer's own
`googleLineExcessTw` charges an exact flow line **11.1 pt a line at 10 pt** against the auto line's
0.5, so a head left in exact cannot hold the sheet and would make displacement worse, not better.

**The next class is `59_shape_anchor`, not more displacement.** Over both committed stores,
`18_displacement` is the only check any document fails alone. `59_shape_anchor` fails 75 documents
in Google and **22 of them fail nothing else but it and displacement**, 19 of those already clean in
LibreOffice — the largest co-failure lever in the corpus. Then `23_line_pitch` (7 in that position)
and `60_text_column_right_edge` (6, all six clean in both renderers once cleared).

## What remains

Ten frozen rows still carry no attempt record — `annotation`, `chars-missing`, `column`, `encoding`,
`font`, `ledger`, `audit`, `colour`, `header-footer`, `image` — and 23 more are open. Stage C stays
closed until they are decided. The next run's attempts belong on `59_shape_anchor`.
