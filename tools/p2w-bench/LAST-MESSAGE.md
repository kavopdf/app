# P2W Fixer - Run Report

**20 Dec 2026 · slot 05:55 → 07:23 IST · 1h 28m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 46 documents |
| 3 or more | 136 documents |

## Progress

| Check-instances passing | **9759** of 10638 (91.7%) on 244 documents |
| Check-instances still failing | **879** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 211 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-18T08:55:19 (41 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> Nothing moved a document this run, and the reason is deliberate, not idle.
>
> Both refusal counts are already zero, so the work is Stage B — the 195-row pending list. A sub-agent
> digest of the top 25 rows found that rows 1–14 and 24–25 are `regression` rows whose `share5` is a
> **LibreOffice** measurement, and that a 20 Dec provenance analysis sorted all 86 regression rows by
> whether `word/document.xml` actually changed: only 10 are real damage, 46 are instrument artifacts
> that can only be closed by **re-measuring**, not by changing the engine. Eleven of the top 25
> therefore have no build to do at all.
>
> So the highest-leverage thing available was not a document fix, it was the instrument. And the
> instrument was broken in a way that destroys measurements: `p2w.py`'s isolated retry was handed as
> little as 12 s while `_never_ran()` judged that launch against a 10 s floor, so a document needing
> 24.6 s was charged as a document failure, and two charges retire it permanently with no score. That
> is the starvation that has blocked `patches/18-displacement-PGMAR-TOP-ONE-PAGE-GUARD-07DEC.patch`
> — screened 8 measured / 8 same / 0 worse — and it is why the 07 Dec `CHUNK 12 -> 3` workaround threw
> its own pass away.
>
> That fix landed as `fffc0fd77` with both full-corpus gates passing, and the scoring pass it unblocks
> is running: 56 of 243 scored at the checkpoint, remaining slices are the next run's first job.
>
> The cost is stated plainly: this run closed **0 pending rows** and made **0 documents clean**. It
> fixed the thing that was preventing rows from closing. A run that reports a clean count it did not
> move is the failure mode; a run that says so and fixes the instrument is the work.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 05:43** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Pending top-25 digest` | Explore | 07:23 | - | not recorded |
| `score-slice starvation diagnosis` | general-purpose | 07:23 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 05:55 → 07:23 · 1h 28m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 162 |
| Longest silence | **33.7 min** — from 05:58:47, after `corpus-slice: 40 of 159 converted` |
| Silences over 2 min | 4 |
| Time with no tool call | **46 min of 88 = 52%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#` |
| build - compiling the engine | **6 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 09m** | `##################` |
| other - not attributed to a tool | **5 min** | `#` |

The unattributed row is 10 distinct beat(s) that matched no phase. They said:

- `stage B: pending 194, checking build state`
- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 211 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 195. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 195 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
# What this run changed — in numbers

## The patch: one, and it landed

**`fffc0fd77` — `benchmarks/p2w.py`: judge a launch by the window it was given, not by the 10 s
launch floor.** One file, 26 insertions, 4 deletions, engine source untouched.

`_never_ran()` decided whether a silent conversion was evidence about the document using
`SOFFICE_MIN_LAUNCH_S` (10 s), while `prerender()` hands the isolated retry
`min(end, t_one + PER_DOC)` seconds — as little as 12 s. Its own docstring says a document is only
charged when it was "granted **its full window**", and the full window is `PER_DOC` (90 s).

Measured on this pod, one soffice launch each:

| document | render time | pages | 10 s floor verdict |
|---|---:|---:|---|
| `041122-Account_Opening_Form.docx` | **24.6 s** | 9 | charged as a document failure |
| `Account_Opening_Form_Fillable_filled.docx` | **24.8 s** | 9 | charged as a document failure |
| `Prakashan_Print_Fidelity_Handbook.docx` | 3.6 s | 10 | not charged |

Two charges reach `SOFFICE_FAIL_LIMIT` (2), after which `prerender()` skips the document on every
later call and it never gets a score at all.

Proof by unit case, not argument:

    granted=90 ran=90   -> CHARGED       (a real failure is still detected)
    granted=90 ran=0.2  -> not charged   (wedged launch)
    granted=12 ran=12   -> not charged   (the measured starvation)
    granted=24 ran=24   -> not charged   (under a 24.6 s render)

**No detector was silenced**: a document given its full 90 s window that still writes no PDF is
still charged and still retires at two.

Gates, both full corpus: `regress.py --check` **PASS** (244 docs, debt ratchet 169 frozen, none
joined or deepened) and `txt-gate` **PASS** (244 compared against 244).

## The fix proved itself end to end

`score-slice.py` ran to completion for the first time on engine `76ea28c21e01ef34`:
**243 of 243 scored, 1 exempt, `PRE/.soffice-fail` empty — no document retired.** The two documents
above now carry scores (`041122-Account_Opening_Form.json`,
`Account_Opening_Form_Fillable_filled.json`). That was the test the fix set for itself.

## One regression revealed, and the table was not published

`rank.py` then reported one document above the 15 Nov baseline:
`table-across-page-break-repeated-header` share5 **9.41 → 32.40**, not in `DEBT-SNAPSHOT.json`.
`regress.py --check` refuses that table, so `RANKING.csv`, `STATE.json` and `CENSUS.csv` were
generated and then **reverted**; the gate is back to PASS.

It is not this run's: `fffc0fd77` touched only `benchmarks/p2w.py`, the engine fingerprint
`f592aad2b9dadb2c` was unchanged, and the `.docx` bytes are HEAD's own — the stamp hash
`20c504340336277b…` matches the scored document. The finding records that this contradicts the
previous run, which attributed the same `2.01 → 32.40` signature to a patch it reverted.

## Rows closed: 0

Stated plainly. No pending row was closed and no document became clean this run. The change is an
instrument fix; what it buys is a scorer that can finish, which is the prerequisite for the 46
instrument rows a sub-agent digest found can only close by re-measuring.

## Attempts: two numbers, and they disagree — say both

| tool | attempts this run | what it counts |
|---|---:|---|
| `ATTEMPTS.json` (the ledger) | **1** | the attempt recorded below |
| `round.py` (released the slot) | **0** | `attempts this run: 0` |

The single attempt, recorded in `ATTEMPTS.json` as `INSTRUMENT_score_starvation`:

| row | before → after | outcome | why |
|---|---|---|---|
| `INSTRUMENT_score_starvation` | 0 → 1 | **kept** | measured defect, fixed, gated, committed `fffc0fd77` |

**The disagreement is a defect, not a rounding.** `round.py`'s counter reads only what `attempt.py`
writes, and `attempt.py` refuses any key that is not a class in `benchmarks/DEFECT-CLASSES.md` —
`--force` does not help, it skips the pending-queue check, not the class check. An instrument fix has
no user-visible class, so it can never be counted by the tool that decides whether the slot produced
anything. Written up in `FINDINGS/` and named in `BLOCKERS.md`; not papered over here.

## What remains

- **Pending 195 rows** (168 closeable by a patch, 27 with no verdict).
- The score store is outside the repo (`git ls-files | grep -c dist2` is 0), so a complete pass is
  thrown away unless `RANKING.csv` is committed — and the gate refuses that table while any document
  sits above the five-week-old baseline. Making the store durable is the next run's first job.
- `patches/18-displacement-PGMAR-TOP-ONE-PAGE-GUARD-07DEC.patch` (screened 8 measured / 8 same /
  0 worse) is unblocked by this fix and needs a publishable score slice to land.

## What would prove this run wrong

A scoring pass that reaches its tail with `PER_DOC` left, gives a document its full 90 s, and charges
it anyway. The line to watch is whether `041122-Account_Opening_Form` and
`Account_Opening_Form_Fillable_filled` reappear in `PRE/.soffice-fail`.
