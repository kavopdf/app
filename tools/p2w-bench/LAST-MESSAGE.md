# Fixer report - 2026-11-29 08:10

```
# P2W Fixer - Run Report

**29 Nov 2026 · slot 08:10 → running IST · 4 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **2023** of 2172 (93.1%) on 50 documents |
| Check-instances still failing | **149** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **57** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - kept change: 1 code commit(s) in this window, first: attempt 144: 18_displacement lead - unruled row  vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 8.3 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       50 clean of 214 scored in Google;  209 clean of 214 in txt vs the stores say: ['today       49 clean of 214 scored in Google;  209 clean of 214 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **9** of the **50** re-measured on this engine - **156** of the 206 scored are still on an older engine, and **40** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 156 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (67 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:10 | **lead** | 0/42 | UNRULED 15-twip row snap: 16_right_aligned_amounts_txtpos and 22_invoice_four_columns_txtpos both 41/42 -> 42/42 in Google (n_out 24->0 and 41->0, worst_dy 4.6->1.8 and 6.3->3.1). Restricting the refu |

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
> 206 of 214 measured on `a05b20eb05fe0fc8`, **50** of them clean on the engine they were measured with.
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
> still on an older one - which is a real improvement on the "0 of 214" this run found, and it does not
> change any number below: the refutation is two per-document measurements on the patched engine
> (`3b282c31`), and those rows were reverted with the patch because a row stamped to an engine that no
> longer exists in the tree is corruption, not a record.

## The txt

| | |
|:--|:--|
| Measured | **8.3 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 08:10 → running · 4 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 14 |
| Longest silence | **3.6 min** — from 08:10:32, after `writing the report` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| report - the report and the chain | **1 min** | `#####` |
| other - not attributed to a tool | **3 min** | `#################` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `18_displacement -> lead`
- `writing the report`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 39 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

## What this run did that the tables above cannot show

**No change was kept. One construct is measured to close two documents in Google, and the gate refused the
commit on a stale table, not on a regression.**

**The class, and why.** `classpick.py --leverage` printed **18_displacement 48.0** under the header "worth, in
CLEAN documents". That is not a document count: `clean_leverage()` (`classpick.py:214-270`) sums `1/len(failed)`
over all 214 store records with **no engine filter**. The counts that matter: 109 documents fail 18, **20 fail
18 and nothing else**, and of those only **6 are on the engine on disk**. So the ceiling here is 6, not 48, and
the prior inline investigation's "1-6" was right. I took the class on that number. 60_text_column_right_edge,
printed as 20.9, has 4 solo documents and all four of its candidate constructs are measured-dead in Google.

**Measured, before and after — every number a real Google conversion of a locally built `.docx`:**

| document | before | after | construct |
|:--|:--|:--|:--|
| `30_mixed_font_sizes_one_baseline_txtpos` | 41/42, med_dy +2.3 | 40/42, med_dy **+9.8**, opens `59` | `lineRule=auto` — refuted |
| `30_mixed_font_sizes_one_baseline_txtpos` | 41/42, n_out 8/2 | 41/42, n_out 5/2 | floor-capped `w:line` for size>9.4 — not enough |
| `30_mixed_font_sizes_one_baseline_txtpos` | 41/42, med_dy +2.3 | 41/42, med_dy +1.8, worst 5.2 | flat 12-tw `w:line` — refuted |
| **`16_right_aligned_amounts_txtpos`** | **41/42**, n_out 24/4, worst_dy 4.6 | **42/42**, n_out **0**/4, worst_dy **1.8** | unruled 15-twip row snap |
| **`22_invoice_four_columns_txtpos`** | **41/42**, n_out 41/4, worst_dy 6.3 | **42/42**, n_out **0**/4, worst_dy **3.1** | unruled 15-twip row snap |

**The construct that works.** Google lays an **unruled** table row on a 15-twip (0.75 pt) ladder:
`laidTw = 15*round(d/15)`. A page pitch off that ladder — 19.00 pt on `16` and `22` — is laid 18.75 and the
error accumulates down the table (−0.25 pt a row; `16` ran +0.13 at the header to −4.64 by row 17). The repo's
dither was refuted on `320`, a **ruled** table, where the shortened row left its rule behind and `46` + `59`
charged the shrink. An unruled table has no rule to strand and the cancelling row here is 5 tw, not 20.
Restricting the same arithmetic to `!ruledTable` and choosing it against the **accumulated** error is a
different construct with a different price, and it closes both documents.

**What stopped it — the gate, not the engine.** On the patched engine `regress.py --check` says "docx: no
document got worse", "txt: no document worse than baseline", google-safe passes. The commit is refused by the
*stamp*: `ENGINE CHANGED (docx): table measured on f4ce54f257d15f1c, the tree is d59155081f7800a2`.
`benchmarks/RANKING.csv` is produced by a corpus-wide LibreOffice scoring pass; `pod-prep.sh` converts the
corpus (four 240 s slices, run this slot) but does not re-score it, and `--stamp` refuses until the table is
committed after the engine while the hook refuses that commit until the stamp matches. The txt side was
re-scored (`restamp_txt.py --run --apply`, 214 rows, 209 clean); the docx side has no equivalent single
command in TOOLBOX.md.

The patch is kept at `tools/p2w-bench/FINDINGS/18-DISPLACEMENT-UNRULED-15TWIP-SNAP-29NOV.patch` (47 lines) with
the measurement beside it. **Next run, first: re-score `benchmarks/RANKING.csv`, `--stamp`, apply the patch,
commit.** The construct is proved; only the table is stale.

**Landed this run.** `tools/p2w-bench/probe-docx.sh` — a locally built `.docx` can now be scored in Google
**in-slot**: build, publish to the `probe-docx` branch, upload from URL, export, score, 15-20 s per document,
no `s3key`, no human step, no LibreOffice in the path. Control: `320_balance_sheet_statutory` scores 46/47
through it, identical to its stored row. That closes pending row 7, the blocker saying no `.docx` change could
be measured in Google in the slot it was built. Every number above came through it. Also landed: the
18_displacement leverage correction (`FINDINGS/18-DISPLACEMENT-LEVERAGE-48-IS-A-WEIGHT-NOT-A-COUNT-29NOV.md`)
and three Google refutations on `30` (`FINDINGS/18-DISPLACEMENT-DOC30-AUTO-AND-CAPPED-LINE-BOTH-REFUTED-29NOV.md`).

**Attempts:** 2 recorded (`143`, `144`), both `lead`, 0 kept. Self-check flags the charter's own line
(`50 clean of 214`) as stale against the store (`49`) — `charter.py --write` not run.
