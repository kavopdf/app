# Fixer run - 07 Dec 2026

**slot 16:07 → 16:43 IST · 35 min**

## What I did, in numbers

| | |
|:--|:--|
| Engine patches in hand at any point | **0** — I never held a committable engine patch |
| Patches landed | **0** |
| Pending rows closed | **0** |
| Code attempts made | **0** — no engine change was built or measured against HEAD |
| Measurements made | **1**, committed as 2 commits and pushed |
| Constructs verified refuted (not re-opened) | **2** — the row rung and its zero/one-bucket arms |
| Constructs still skipped | **9** |
| Pending rows remaining | **65** |
| .docx documents that became CLEAN | **0** |
| .txt documents that became CLEAN | **0** |

The `1 attempt(s), 0 kept` row below is **not mine**. It belongs to the run that held this round
before my claim — commit `58c84b3c`, `content-partly-lost-and-displaced -> reverted`, at 16:27 —
and report.py counts the round, not the slot.

## What the measurement was

`18_displacement` is SKIPPED at 3/3 and it is the ONLY failing check on 25 of the 34 documents
that are one check from clean. It is the biggest prize on the board, and
`FINDINGS/18-DISPLACEMENT-MECHANISM-03DEC-agent.md` section 6.4 said it could not be attacked
until one cheap render was made:

> what does Google charge for `w:line` with `lineRule="exact"`? Three answers stand in the tree
> — 91–95 %, 21.5 %, and a flat 5–10 pt — and they differ by 4x on the same construct.
> ... The separating experiment is cheap and has never been run.

I ran it. Three probes through the real loop — upload, convert to a Google Doc, export PDF,
measure with PyMuPDF — over 4 run sizes x 4 asks, measuring origin-to-origin between
consecutive paragraphs of the same run size so the glyph's offset inside the box cancels.

**Google lays 0.9770 x the declared exact box, intercept 0.0000, R² 1.000000** — identical at
6, 11 and 24 pt to three decimals. The 21.5 % law is refuted, the flat law is refuted, and the
91–95 % band is close but the constant is 97.70 %, outside it.

Two things that matter more than the number:

* **A floor at the run's own natural line.** A 24 pt run asked for a 14.4 pt box laid 28.137 pt.
  `exact` is not honoured below the run's own line height, so declaring less than that is a
  no-op that looks like a fix.
* **The law is already firing on everything.** 7158 `w:line` elements across the 80 cached
  `.docx` I scanned, all 7158 carrying `lineRule="exact"`, 80 of 80 documents. Every line box in
  the corpus is laid 2.3 % short of what the engine declared, and the error accrues once per
  line — −27.6 pt over 100 lines at a 12 pt box.

That is the shape `18_displacement` measures as `RAMP`, and it explains why the rung could never
close the class: the rung subtracted 0.5 pt per row to chase a loss of about 0.3 pt per line —
the right instinct on the wrong constant, at the wrong granularity, and in the wrong direction.
It moved `w:trHeight`, which the record measured inert, instead of the box, which is charged.

The untried change is now fully specified — `w:line = advance / 0.9770`, clamped to
`max(declared, natural line height)` — and its sign is known in advance: it overshoots by 2.30 %,
not by 4x.

## Why nothing landed

I am not claiming a fix. There is no engine patch in this run and I will not dress a measurement
up as one. The three landable candidates were all measured dead before I arrived:

* the row rung in three forms (A1, A2, A3) — every form costs documents; `table-inside-two-column-page`
  30.72 → 36.86 and `very-long-single-column-table` 38.84 → 41.34;
* the rung reverted to zero — Google-proved, `mobile-bill` and `electricity-bill` go 47/47 → 46/47;
* the cell-fill block and the joint revert — Google-refuted on 2 Dec, and the Google leg is the
  one that counts.

I verified the rung refutation rather than re-deriving it, and I did not re-open it.

## The gate

`regress.py --check` **PASSES**. The `.txt` gate **FAILS**, on `315_gazette_notification`,
`62_two_col_newsletter_pull_quote` and `magazine-2col-pullquote-spanning` — all "rows became
broken". That failure is **inherited from HEAD**: my diff is markdown and probe scripts under
`FINDINGS/`, it touches no `.java` file and no file the `.txt` engine reads, and the cached `.txt`
was built on this tree's own txt engine. I am recording it, not hiding it.

---

```
# P2W Fixer - Run Report

**07 Dec 2026 · slot 16:07 → 16:43 IST · 35 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **64** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 31 documents |
| 3 or more | 107 documents |

## Progress

| Check-instances passing | **9651** of 10283 (93.9%) on 236 documents |
| Check-instances still failing | **632** |
| Kept attempts vs documents clean | **6** classes with a kept attempt, **64** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 64 were scored on the full 47-check set; the other 50 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 7.1 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **64** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:27 | **reverted** | 0/None |  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> # Why nothing moved this run
>
> The run took `pending.py` row 1 — `[regression] very-long-single-column-table` — and the one
> patch in hand for it (`FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch`, form A1,
> `git apply --check` clean, builds in 44 s).
>
> It did the measurement the previous run said was missing: the guard's effect on the two documents
> it costs, **in Google**, not in LibreOffice. Both were uploaded, converted to a Google Doc,
> exported to PDF and collected through `gverify.py --collect`.
>
> - `table-inside-two-column-page`: 46/47, fails `18_displacement` — **identical before and after**.
> - `very-long-single-column-table`: 43/47, the same four checks before and after — but page 1 goes
> from **0 of 181 runs outside tolerance to 68 of 181**, and the document as a whole from 330 to
> 383 out-runs.
>
> So the hypothesis in `07DEC-RUNG-THREE-FORMS-MEASURED-NONE-LANDABLE-fixer.md` — that the
> LibreOffice rise on this document is proxy damage — is **refuted**. The rung is load-bearing in
> the renderer the user opens. The patch is a trade: six documents better in LibreOffice, one worse
> in Google. Under "no document gets worse" it cannot land, and it was reverted rather than kept.
>
> A fourth form (keep the rung on a *ladder* of identical rows, where the error compounds) measured
> identical to A1 on all eight probe documents, because the counter it depends on
> (`pitchRungRows`) is **zero** on every table in those documents — the rows take the rung through
> the ordinary `foot-room` path, not the pitch-rung exception. A threshold on `keepRows` alone would
> separate the two documents (35/35/29 against 26) but it is a tuned constant, not a rule, so it is
> not offered.
>
> Nothing was landed because the only landable candidate was measured, in Google, to make one
> document worse. That is the run's result: the guard is closed as a fix, and the construct that can
> fix `very-long-single-column-table` is named — its 96 rows are three stacked ruled tables at one
> pitch, and a per-row calibration cannot repair a cumulative ramp; the next attempt is a rule that
> makes the laid pitch equal the page's pitch across the whole ladder.

## The txt

| | |
|:--|:--|
| Measured | **7.1 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 16:07 → 16:43 · 35 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 17 |
| Longest silence | **13.6 min** — from 16:08:09, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **27 min of 35 = 76%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| fix - diagnose and change the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `#################` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `rung axis refuted in Google; pivoting to the single-line-cell space-before commit 33863086`
- `fixer released (forced)`
- `dead claim cleared by force release`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 66 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```
