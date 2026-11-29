# Fixer report - 2026-11-29 07:13

```
# P2W Fixer - Run Report

**29 Nov 2026 · slot 07:13 → running IST · 1h 00m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **2821** of 3015 (93.6%) on 69 documents |
| Check-instances still failing | **194** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - attempts: RUN.json counter 4 vs ATTEMPTS.json history 3; kept change: 8 code commit(s) in this window, first: gverify-lo: stale LibreOffice results re-measure vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 8.2 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **13** of the **69** re-measured on this engine - **137** of the 206 scored are still on an older engine, and **35** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 137 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `00_page_count` - taken from the pending list (68 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:43 | **lead** | 0/47 | doc 30: lineRule=auto refuted in Google (41/42 -> 40/42, med_dy 2.3 -> 9.8, opens 59); floor-capped w:line for size>9.4 re-solves before on Google's charge and takes n_out 8 -> 5, worst_dy 4.2 -> 4.0, |
| 08:13 | **lead** | 0/None | P-A fit-reserve patch measured in Google: 350_question_paper 2->1 page (BEFORE probe page 2 held 8 chars), itr 2->1. Both gain a verdict, 40/42 and 43/47, neither clean. App reverted - corpus re-score |
| 08:13 | **lead** | 0/None | 96 vs 260 reserve separated in Google on 350: 96 gives 2 pages and 36/42, 260 gives 1 page and 40/42. The reserve is load-bearing; residual checks are not the squeeze |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> **The mono face rename trades `47_margins` for `53_embedded_faces`. Measured in Google, with `--docx`.**
>
> The ledger carried a kept-looking claim from the 03:57 run: `DejaVuSansMono -> Courier New` took
> `380_runbook_terminal_output` and `392_statistical_console_output` from 41/42 to 42/42 in Google, and
> clean documents 50 -> 52. I rebuilt that change on the current tree, added the hyphenated spelling it
> missed (`IKCJUC+DejaVu-Sans-Mono`, 75 runs on `Prakashan_Print_Fidelity_Handbook`), and measured both
> documents in Google Docs with the full instrument - `gverify.py --collect` passes `--docx` to
> `verify_google.py`, so `53_embedded_faces` is scored instead of skipped.
>
> `380_runbook_terminal_output`: 41/42 (`47_margins`) -> **41/42 (`53_embedded_faces`)**.
> `392_statistical_console_output`: 41/42 (`47_margins`) -> **41/42 (`53_embedded_faces`)**.
>
> `47_margins` does pass now - the monospace grid holds, which is what the rename was for. And
> `53_embedded_faces` fails, because the `.docx` now names a face whose embedded metrics do not match the
> face the page drew. The instrument scores both, so both documents are exactly as far from clean as they
> were. **50 -> 50, not 50 -> 52.** `VERIFY-GOOGLE.md` had already written this rule down - "without
> `--docx`, `53_embedded_faces` passes unmeasured, and a face change then reads as 42 of 42 when the full
> instrument says 41/42" - and it names this lead.
>
> The hyphen half is real and unpayable. Folding the face-name key (`base14Key`: letters and digits, lower
> case) and looking the whole name up before the `indexOf('-')` split does fix the defect: Prakashan went
> from 75 runs `DejaVu-Sans-Mono` to **75 runs `Courier New`**, byte-verified. But Prakashan's store row is
> `page_count_refused` (11 rendered pages against a 10-page source), so it has no Google verdict and cannot
> get one until the page count is right. Of the 15 documents a mono rename can touch, **not one becomes
> clean**: two trade a failure for a failure, one is unmeasurable, the rest fail on checks a face name
> cannot reach.
>
> So the engine change is **reverted, not committed** - `git checkout` on `DocxWriter.java`, and the two
> store rows it wrote (stamped `3b282c31`, an engine that no longer exists in the tree) reverted with it,
> because a row stamped to an absent engine is corruption and not a record. Committing it would have put a
> number in a report without putting a document in a renderer. FINDINGS/
> `29NOV-MONO-TO-COURIER-TRADES-47-FOR-53-IN-GOOGLE-0715-fixer.md`.
>
> **The first hour was the pipeline, not the engine.** `round.py --phase` answered `measure` - not the
> fixer's turn - while both gates were READY (`measure_gate.py` 213/213, `classify_gate.py` 213 of 213).
> Git showed why: the phase was legitimately `fix` at 23:34 UTC, and the release commit `9fe855eb` at
> 00:10 UTC rewrote `ROUND.json` out of a conflict resolution - `phase: fix -> measure`, `history` wiped,
> `round` left at 1, and the committed file still carried `<<<<<<< HEAD` markers. A fixer would have stood
> aside on a finished phase forever. I advanced through both gates (`--advance` twice, each gate passing
> on the current tree, so no measurement was skipped) and committed the restored state before claiming.
>
> **The Google store's zero is a real zero, and the report was not saying so.** Every one of the 206
> scored rows is stamped `a05b20eb05fe0fc8` - the engine at `f6814b7^` - while the tree is
> `f4ce54f257d15f1c` after `f6814b7` changed the cell-before rule. So nothing has been measured on this
> engine yet: not a failed read. `report.py` printed both cases as "could not be read". It now prints
> which one it is, verified by running it, and the line reads: 0 of the 206 re-measured on this engine,
> 206 of 206 measured on `a05b20eb05fe0fc8`, **50** of them clean on the engine they were measured with.
>
> **What the next run starts from.** The font-rename road to `47_margins` is closed unless a rename is
> also scored by `53_embedded_faces` in Google. `page_count_refused` is a wall in front of Prakashan and 7
> other documents and must be fixed before any fix aimed at them can be measured at all. The pending queue
> is 62, of which 34 a fixer can close, in `pending.py`'s order - that is where a first hour should go. And
> `18_d-01` is a stale agent row from 70 minutes before this run with no finding committed; nobody has
> checked whether it died with its run.
>
> **Two fixers shared this slot, and that is why the window above reads 06:13 -> 06:50.** I claimed at
> 06:05; a second fixer claimed at 06:13 and released at 06:50, and `RUN.json` on `main` is that run's
> record. My work continued in parallel and is in this report's tables and in FINDINGS/. Its `gverify`
> pass measured 51 documents, so the Google store now reads 9 of 50 re-measured on this engine and 156
> still on an older one - which is a real improvement on the "0 of 206" this run found, and it does not
> change any number below: the refutation is two per-document measurements on the patched engine
> (`3b282c31`), and those rows were reverted with the patch because a row stamped to an engine that no
> longer exists in the tree is corruption, not a record.

## The txt

| | |
|:--|:--|
| Measured | **8.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | which single engine mechanism explains 18_displaceme | 07:26 | 08:05 | 39 min |
| `00_pB-01` | what makes each page_count_refused document draw the | 07:26 | 08:05 | 39 min |

## Timing

| | |
|:--|:--|
| Slot window | 07:13 → running · 1h 00m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 22 |
| Longest silence | **29.9 min** — from 07:43:11, after `attempt.py: recording an attempt` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **30 min** | `####################` |
| other - not attributed to a tool | **3 min** | `##` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `probe-docx path in; starting 18_displacement w:before absorber`
- `Google probe: dy profile on 30_mixed_font_sizes`
- `Google probe: lineRule=auto on 30_mixed_font_sizes`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 40 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
