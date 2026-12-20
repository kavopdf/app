# Fixer run · 20 Dec 2026, 19:01 → 21:01 IST · 120 minutes

## The numbers, copied from the tools that own them

| | |
|:--|:--|
| Stage | **B** — both refusal counts read zero, so the pending list is the work |
| Google refused (page count) | **0 of 243** — `gverify.py --report` |
| LibreOffice refused (page count) | **0 of 244** — `gverify.py --report` |
| Google clean (every check offered) | **21 of 244** |
| LibreOffice clean (every check offered) | **70 of 244** |
| Pending rows | **185**, of which 159 are closeable by a patch |
| `regress.py --check` | **PASS**, full corpus |
| `txt-gate/regress-txt-gate.sh` | **PASS**, 244 of 244 |

Google is the number that matters and it is unchanged at 21. LibreOffice is 70. Both quoted, Google
first.

## What landed

**One measured change, committed: `page-fit-restore-cost.json`'s single entry retired.**

`table-across-page-break-repeated-header` was the one document allowed to keep the `_page_fit`
post-pass even though the pass costs it 31.86 share5, on a 19 Dec measurement that undoing the fit
would cost it `59_shape_anchor` in Google (45/47 → 44/47). That document's Google row was also **the
one row in the store not current on the engine in the tree** (`a252139c6eb989ca`, a document.xml this
build does not emit), so the figure had never been re-tested.

Re-measured this run on the engine in the tree `52aee07e3fb0f26f`, both byte states, one Drive round
trip each:

| bytes | size | Google | LibreOffice | share5 |
|:--|--:|:--|:--|--:|
| un-fitted | 13042 | **44/47** — 18_displacement, 44_header_footer, **59_shape_anchor** | 45/47 | **2.01** |
| fitted | 12990 | **44/47** — the same three | 45/47 | 32.40 |

`59_shape_anchor` fails on **both**, so the fit buys no Google check and costs 31.86 on the pixel
score. The entry came out on that measurement, and its numbers are kept in the file's `_history`.
`convert_shard` now emits 13042 / share5 2.01 for the document. No check is worse on either
renderer and the pixel score improves 32.40 → 2.01.

## What did not land, and why

Recording the true 44/47 in `benchmarks/gverify/` was **refused by the commit gate**:

    table-across-page-break-repeated-header  2 -> 3 failing
    REFUSED. This commit would land a regression or an unmeasured engine.

The gate compares the store against the **committed** value for that row, which is 45/47 on an engine
this build does not emit. So a stale row is compared against its own stale value and the honest
re-measurement reads as a regression. In the same run the docx leg prints the opposite about the same
document — "the new number is the first true one, not a regression". One of the two is wrong and it is
the Google leg. The store row is left exactly as it was; the true number is in
`FINDINGS/20DEC-THE-FIT-BUYS-NOTHING-AND-A-STALE-GOOGLE-ROW-CANNOT-BE-CORRECTED-20DEC-fixer.md`.
That row is now the only one in the store not current on the tree engine.

## Rows closed

**0.** The row this work touched, `regression:table-across-page-break-repeated-header`, has spent its
five attempts and `skip.py` will not hand it out; `skip.py --attempt` on it was refused
("PENDING FIRST — not one of the 43 rows the gate is waiting on"). The change was recorded in
`ATTEMPTS.json` under `00_page_count` (the class the page-fit pass belongs to) as **attempt 217,
`kept`, moved 1, best drop 31.86**.

## Agents

**One deployed, not the two the brief requires.** `general-purpose`, "Scan transcript
bisect", 20:05: it returned inside the turn rather than as a background deployment. Its finding is
real and is in `RUN.json` - the four documents `regress.py` names as regressed by `6179d975b` are four
of the eight that commit made clean, they are 41/41 and lose no check, the whole movement is on
`share5`, so no narrowing exists and the trade is the run's to take. The second agent was not
deployed and that shortfall is recorded in `BLOCKERS.md` rather than explained away.

## Attempts

One, and it landed. The next row in `pending.py`'s order, `regression:06_rect_paid_stamp_red_transparent`
(attempt 3 of 5), was **not reached**. Its diagnosis stands unchanged and is still the starting point:
the `PAID` run sits in a `wps:wsp` whose `a:xfrm` carries `a:off` and `a:ext` and **no `rot`**, with
the −8° expressed as an `a:custGeom` parallelogram, so the outline tilts and the text does not. The
repair is to factor that rotation into the shape's `a:xfrm` and pre-rotate the freeform points by the
negative angle, so the text turns with the outline. I confirmed the XML is exactly as diagnosed (the
long edges of the parallelogram run at −8.0°), and did not build it: it is a placement change on the
shape path every stamp document shares, and it needs a full-corpus scoring pass before it can land.

## What remains

* 185 pending rows; 159 of them closeable by a patch. Nothing new starts until that list prints zero.
* 222 of 243 documents fail at least one check in Google; 174 of 244 in LibreOffice.
* The Google leg's `g_before` for a row whose committed record is on a **different engine** is the
  next run's decision — a decision, not a measurement.
* `out/` did not hold what `convert_shard` emits for one document; re-converted, and the byte-level
  disagreement between `pod-prep.sh`'s conversion and the corpus path is recorded in `BLOCKERS.md`.

## Duration

Claimed 19:01, released 21:01 — **120 minutes**, one attempt, one landed change, zero rows closed. `round.py` printed "releasing after 17 minute(s)" - the run-window restamp recorded in FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md, still unfixed; the real window is the two timestamps.
A run that lands a measured change and corrects a false trade has done work even though no document
became clean; it did not move the clean count, and that is the honest headline.


---

## What `report.py` prints, copied verbatim

These three sections are `report.py`'s own output for this slot, copied so the message can be checked
against the tool that owns the numbers. **Its slot clock is wrong and is not mine to retype:** it reads
`19:01 -> 19:19 - 17 min` because `round.py` restamps a run's start when it inherits a dead record
(`FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`, still open). The real window is
the two timestamps in this report's title: claimed 19:01, released 21:01, **120 minutes**.

## Progress

| Check-instances passing | **9741** of 10591 (92.0%) on 243 documents |
| Check-instances still failing | **850** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify engines: 1 engine over the 1 row(s) that are not this tree's document vs 243 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; restamped rows: 172 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree |
| Document-moves this run | **0** — 0 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **36** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-124.41%** — mean 6.71 → 15.07 |
| Regressions | **144** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **26** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 18:05** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 19:01 → 19:19 · 17 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 8 |
| Longest silence | **17.2 min** — from 19:01:30, after `corpus-slice: 2 of 2 converted` |
| Silences over 2 min | 1 |
| Time with no tool call | **17 min of 17 = 96%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **17 min** | `######################` |
