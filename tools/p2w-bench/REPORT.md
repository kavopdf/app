<<<<<<< HEAD
# Fixer report - 2026-11-30 09:10
=======
# Fixer report - 2026-11-30 08:24
>>>>>>> 405c649a65dd43788215dda01a634bbe88ee1d49

```
# P2W Fixer - Run Report

**30 Nov 2026 · slot 08:24 → running IST · 51 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; kept change: 3 code commit(s) in this window, first: 30 Nov fixer report: row-pitch guard measured 2  vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; subagents: 2 deployed vs no FINDINGS filename carries 18_dExplore-02, 18_dExplore-03 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
>>>>>>> 405c649a65dd43788215dda01a634bbe88ee1d49
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
<<<<<<< HEAD
| Working on | `-` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |
=======
| Working on | `18_displacement` - taken from the pending list (57 still open), not a new class |
>>>>>>> 405c649a65dd43788215dda01a634bbe88ee1d49

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
<<<<<<< HEAD
| 09:10 | **lead** | 0/None | 15-twip unruled row snap: 51 documents move, 8 worse in LibreOffice on the guarded variant, 5 still worse on the down-only variant - net negative, reverted, finding written |

## Why nothing moved, in this run's own words

> The run opened the lead the previous report left: a 29 Nov patch that took `16_right_aligned_amounts_txtpos`
> and `22_invoice_four_columns_txtpos` from 41/42 to 42/42 in Google, blocked only by a table measured on an
> older engine. The table was the excuse, so this run cleared it - a full 213-document score, five slices,
> 23 minutes - and then measured the patch properly instead of trusting the two documents it was proved on.
>
> | variant | documents whose bytes move | 16 | 22 | worse in LibreOffice |
> |---|--:|:--:|:--:|--:|
> | 29 Nov, unguarded | 51 | 42/42 | 42/42 | not measured |
> | guarded, `snapTw >= typeFloorTw` | 45 | moves | **no longer moves** | **8** |
> | down-only, never lengthen | fewer | moves | moves | 5 of the 8 remain |
>
> `rank.py` on the guarded engine returned `REGRESSION: 8 document(s) worse than baseline`:
> `68_journal_wide_table_spanning` 5.29 to 12.09, `marksheet-subject-left-marks-right` 2.15 to 7.93,
> `purchase-order` 14.34 to 16.80, `76_devanagari_table` 6.25 to 8.04, `itr-computation-with-slab-table`
> 38.49 to 39.93, `salary-slip-corporate` 2.45 to 3.75, `370_offer_letter` 7.63 to 8.58,
> `600_reviewed_invoice_with_annotations` 61.86 to 62.38.
>
> Two guards were built and both were refuted. The first, refusing the snap when it falls under the type's own
> line, removes only 6 of the 51 documents and removes `22`, one of the two the patch was proved on. The
> second, snapping only downward, restores `22` and reverts three of the eight regressions, and still leaves
> five worse. The engine was reverted to HEAD, `regress.py --check` PASSes, and nothing was committed to
> `app/`. The finding is `FINDINGS/18-DISPLACEMENT-UNRULED-SNAP-COSTS-8-IN-LIBREOFFICE-30NOV-fixer.md`, with
> both diffs beside it as `.patch` files.
>
> **The construct is not in doubt.** A 15-twip grid for unruled rows was measured in Google on two documents
> and moved both to clean. What is wrong is the SCOPE: it is applied to every unruled pitch-binding row of
> every table, and 51 documents move for the 2 that are known to gain. A per-row decision has now been tried
> three ways and costs more than it buys. The untried narrowing is per-TABLE - snap only when a table's pitch
> is one repeated value off the grid and the drift returns to zero across it - and that is the next run's
> first attempt, aimed at a measurement rather than a guess.
>
> **The instrument is the real cost, and it is worth more than this patch.** `p2w.py` will measure only the
> documents whose bytes moved: `P2W_CHANGED_ONLY=1`, 45 documents, 3 minutes. `rank.py` then refuses to
> publish it - *"measured 45 document(s), the corpus expects 212"* - so the shortcut that exists to make a
> 90-minute slot afford an attempt cannot produce the table the commit gate wants, and the full 23-minute
> pass still has to happen first. That gap is why the changed-only path has never landed a change, and it is
> the one thing here that would pay for itself on every future run.

### The run before this one said

=======
| 09:00 | **lead** | 2/3 | guarded row-pitch correction measured in Google: 303 46/47->47/47, 342 46/47->47/47, 314 44/47 unchanged (same three checks). Unlanded: the patch moves 129 docx and 3 of them exceed the 120KB upload c |

## Why nothing moved, in this run's own words

> **The fix works and I measured it in Google before believing it.** The row-pitch correction - Google lays
> every `w:trHeight` row at its own horizontal border pair above the declaration - takes
> `303_discharge_summary` from 46/47 to **47/47 CLEAN** and `342_packing_list` from 46/47 to **47/47**. The
> unguarded version also broke `314_tender_rfp_boq` from 44/47 to 41/47, and last run correctly refused it.
>
> An explore agent root-caused that break instead of guessing at a fourth scoping rule: the correction moves
> the page's **flow**, not its **drawing**. Row rules are page-anchored shapes at fixed offsets; the text is
> laid by table flow. Every run after the table slides by the table's height change while the boxes those runs
> are judged against stay where the page drew them. On 303 and 342 the corrected table is the page's last one,
> so what slides is a few body lines and the slide is corrective. On 314 the corrected table is the first of
> three, 54 of the page's 66 cells sit below it, and 59% of the page slides against boxes that do not move.
> The guard is one line - **correct a row only when no table follows it on its page** - and it fires on 5 of
> the 78 documents the correction engages, four of which fail `18_displacement` today anyway. Measured on the
> guarded build, exactly as predicted before the run: 303 **47/47**, 342 **47/47**, 314 **44/47 with the same
> three failures**, check for check. Zero documents worse.
>
> **It did not land because the restamp is 126 documents, not 3.** `corpus-changed.py --record` refuses
> with 129 documents changed and no verdict on the new engine, and the slot ran out before 126 of them could be
> re-measured in Google: the bottleneck is one *unbatchable* platform `upload` call per document. All 126 are
> staged and ready in `/scratch/output/gv/`, and `gverify.py --collect` is resumable. `app/` is reverted and
> the guarded patch is committed at `PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`.
>
> **A second agent corrected my own reading of the other three, and the correction matters.** I reported them
> as unmeasurable because they exceed a ~120 KB upload ceiling. That is wrong twice over: the 120 KB figure is
> stale prose (the connected tool's own schema says 5 MB, and this repo's blockers record a 4.28 MB document
> uploaded and measured), and all three already have Google results in `benchmarks/gverify/`. They are excluded
> for **page count** - Google reflows them 9 to 11 pages - and a page-count refusal is a recorded outcome, not
> a missing one. The real hole is the opposite: a document with *no* Google result at all is silently tolerated,
> because `regress.py` builds only failed-count maps, so the gate cannot tell "3 refused" from "3 never
> attempted". That is the next instrument fix, and `OVER-CEILING-DOCS.md` prices it.
>
> **The second thing this run did was close a hole the first thing exposed.** Collecting the probe verdicts
> stamped them with `/scratch/work/p2w/.stamp`, which `corpus-convert.py` writes only when a conversion run
> finishes its last slice. A run killed between slices leaves `out/` holding `.docx` from two engines and
> `.stamp` describing the older one - which is what happened here - so three verdicts were written as
> `"engine": "f4ce54f257d15f1c"` on documents that engine never produced. `regress.py` compares the table's
> stamp with the tree, so that verdict **passes the gate** while describing an engine that no longer exists:
> the one attribution error the gate trusts this field too much to catch. `collect()` now compares the build
> stamp with `regress.engine_fingerprint("docx")` and refuses, exit 5, before doing any work. Before and after
> on identical inputs: HEAD collects and stamps the wrong engine; patched refuses and names both. No verdict
> written this run was kept - the three were restored to their committed state, because they carried the
> stale stamp.
>
> **Next run, first thing.** Apply `PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`, run `pod-prep.sh`, then
> `corpus-changed.py --list` and spend the whole slot on the 126 staged documents in `/scratch/output/gv/` -
> one upload each, then one `run_program` that creates, exports and collects. It is resumable; commit every
> slice of verdicts. Expect 303 and 342 to be the first two documents this class has ever put at 47/47.

## The txt

| | |
|:--|:--|
| Measured | **30 min ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
<<<<<<< HEAD
| `18_dblast-radius-01` | diff the emitted w:trHeight for all 214 documents un | 09:13 | - | - |
=======
| `18_dExplore-02` | root-cause the 59_shape_anchor break on 314 under th | 09:01 | - | - |
| `18_dExplore-03` | price every path to measuring a document Google refl | 09:14 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 08:24 → running · 51 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 69 |
| Longest silence | **16.2 min** — from 08:24:28, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
<<<<<<< HEAD
| build - compiling the engine | **0 min** | `###` |
| record - attempt, handoff, class rows | **1 min** | `########` |
| report - the report and the chain | **2 min** | `###########` |
=======
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **11 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **30 min** | `#############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **2 min** | `#` |
| other - not attributed to a tool | **5 min** | `##` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `relay: status + classpick`
- `relay: building guarded engine`
- `relay: staging 3 docs for Google probe`
>>>>>>> 405c649a65dd43788215dda01a634bbe88ee1d49
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
