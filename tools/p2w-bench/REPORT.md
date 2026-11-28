# Fixer report - 2026-11-29 00:18

```
# P2W Fixer - Run Report

**29 Nov 2026 · slot 00:18 → running IST · 57 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8482** of 9011 (94.1%) on 213 documents |
| Check-instances still failing | **529** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **58** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - kept change: 3 code commit(s) in this window, first: 18_displacement: the rank-1 fallback branch take vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **50** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (65 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:11 | **lead** | 0/None | cell w:before fallback branch (:6923-6933) takes 0 of 1711 cells on the 19 solo docs - rank 1 is inert there; the deficit rule (:7010-7013) overrides 758 of 1642 cells at median +3.15pt, and PATCHES/1 |

## Why nothing moved, in this run's own words

> ## Why nothing moved, in this run's own words
>
> The carry-over said: take 18_displacement rank 1, the cell's `w:before` level, the accepted placement at
> `DocxWriter.java:6911-6921` and the fallback at `:6923-6933`. I instrumented both branches and counted them on
> the population the instruction named: the 19 documents that fail `18_displacement` alone.
>
> **The fallback branch takes 0 of 1,711 table cells there.** 1,642 take the accepted branch, 69 take neither
> (no measured baseline). A branch that never runs cannot clear a document, so rank 1 as written predicts 0.
> That is the first half of the slot.
>
> The second half is the branch directly below it, the deficit rule at `:7010-7013`, which overwrites the
> `w:before` the accepted branch just wrote on **758 of those 1,642 cells**, median **+3.15 pt**. That is the
> branch `PATCHES/18-small-dy-cellbefore.patch` rescales, and applying the patch to today's HEAD compiles to
> engine fingerprint `f4ce54f257d15f1c` — the same engine the 27 Nov run rendered in Google, where
> `74_balance_sheet_indented_subitems` went 41/42 → 42/42 and `72_bank_statement` stayed 41/42.
>
> So the change is worth +1 clean document, already measured in Google on this exact engine. What is missing is
> not the patch and not the Google render: it is the corpus pass that the commit gate demands. I ran it with
> `P2W_ENGINE_SRC=/scratch/work/CS` and it reached **30 of 213 documents in 4 minutes** before the slot ended,
> with soffice returning no render for a whole batch of 12. At that rate it needs ~28 minutes, which was not
> there. `RANKING.csv` was not touched (the tool writes `RANKING.partial.csv`), the engine was reverted with
> `git checkout`, and `regress.py --check` passes on the reverted tree.
>
> One thing this run found that the 27 Nov sample could not: the rescale pushes four of the 19 *further* from
> zero (`10_stamp_as_image` −1.8 → −5.3, `eway-bill` −2.7 → −4.5, `72` −1.0 → −2.7,
> `balance-sheet-two-columns` −0.5 → −2.7), and `bus-timetable` is the document that grew
> `46_text_crossing_rule` at 3.1 pt on 27 Nov. All five still fail `18` either way, so the check-level argument
> that "a dy that moves inside a failing check is not a regression" holds — but a *new check* is a regression,
> and this construct has already produced one. That is what the corpus pass is for.

### The run before this one said

> ## Why nothing moved, in this run's own words
>
> The carry-over said: take 18_displacement rank 1, the cell's `w:before` level, the accepted placement at
> `DocxWriter.java:6911-6921` and the fallback at `:6923-6933`. I instrumented both branches and counted them on
> the population the instruction named: the 19 documents that fail `18_displacement` alone.
>
> **The fallback branch takes 0 of 1,711 table cells there.** 1,642 take the accepted branch, 69 take neither
> (no measured baseline). A branch that never runs cannot clear a document, so rank 1 as written predicts 0.
> That is the first half of the slot.
>
> The second half is the branch directly below it, the deficit rule at `:7010-7013`, which overwrites the
> `w:before` the accepted branch just wrote on **758 of those 1,642 cells**, median **+3.15 pt**. That is the
> branch `PATCHES/18-small-dy-cellbefore.patch` rescales, and applying the patch to today's HEAD compiles to
> engine fingerprint `f4ce54f257d15f1c` — the same engine the 27 Nov run rendered in Google, where
> `74_balance_sheet_indented_subitems` went 41/42 → 42/42 and `72_bank_statement` stayed 41/42.
>
> So the change is worth +1 clean document, already measured in Google on this exact engine. What is missing is
> not the patch and not the Google render: it is the corpus pass that the commit gate demands. I ran it with
> `P2W_ENGINE_SRC=/scratch/work/CS` and it reached **30 of 213 documents in 4 minutes** before the slot ended,
> with soffice returning no render for a whole batch of 12. At that rate it needs ~28 minutes, which was not
> there. `RANKING.csv` was not touched (the tool writes `RANKING.partial.csv`), the engine was reverted with
> `git checkout`, and `regress.py --check` passes on the reverted tree.
>
> One thing this run found that the 27 Nov sample could not: the rescale pushes four of the 19 *further* from
> zero (`10_stamp_as_image` −1.8 → −5.3, `eway-bill` −2.7 → −4.5, `72` −1.0 → −2.7,
> `balance-sheet-two-columns` −0.5 → −2.7), and `bus-timetable` is the document that grew
> `46_text_crossing_rule` at 3.1 pt on 27 Nov. All five still fail `18` either way, so the check-level argument
> that "a dy that moves inside a failing check is not a regression" holds — but a *new check* is a regression,
> and this construct has already produced one. That is what the corpus pass is for.
>
>
> **No document moved, and the reason is not that the engine blocked me. It is that I spent the slot on the
> number the next run steers by, and that number was wrong.**
>
> ## What I chose, and why
>
> The rotation said `18_displacement`; `classpick.py` refused with `PENDING FIRST` (35 closable items). I did not
> take the class by hand and I did not take a new one. I read the charter first — and the charter said the corpus
> was 213 PDFs, 6 clean of 192 scored in Google, 186 clean of 213 in txt, gap 186.
>
> None of that was true. Measured from the committed stores in this run: **214 PDFs, 49 clean of 206 scored in
> Google, 209 clean of 214 in txt, gap 165.** The block also contradicted itself — 186 clean plus a gap of 186 is
> 372 against a corpus of 213, so the two numbers in the same three lines could not both be right. `grep` finds no
> tool in the repo that writes those three lines and no tool that checks them; they were true on about 20 Nov and
> were still being printed eight days and two engines later.
>
> The direction of the error matters. It said 6 clean in Google where the truth is 49 — an eightfold
> understatement of the half of the goal that is measured in the renderer the user opens — and 186 clean in txt
> where the truth is 209. Every run in between read a brief that made the work look further from done than it was.
>
> ## What the change is
>
> `tools/p2w-bench/charter.py` recomputes the three lines from `benchmarks/gverify/*.json` and
> `txt/RANKING-TXT.csv`. `--check` exits 1 when the charter disagrees with the stores, so drift becomes a refused
> step rather than a paragraph nobody reads. `--write` rewrites the block. With no argument it prints before/after
> and changes nothing. Both stores are committed, so it runs on a cold pod with no corpus, no renderer, no Drive.
> It refuses rather than guesses when the block is missing.
>
> ## Falsification, before the commit
>
> | test | expected | measured |
> |:--|:--|:--|
> | `--check` on the stale charter | exit 1, print both blocks | exit 1 |
> | `--write` twice | second is a no-op | "charter already current - nothing to write" |
> | `--check` after the write | exit 0 | exit 0 |
> | one digit drifted (`209 clean of 213`) | exit 1, file untouched | exit 1, file still said 213 |
> | the block deleted | refuse, exit 2, write nothing | exit 2, file byte-identical |
> | the numbers against a second source | agree | Google 49/206 matches `report.py`; txt 209/214 matches `step_txt.py` |
>
> ## The agents, and what they left
>
> Both deployed in the first ten minutes, `background=true`, both landed, both recorded in `HANDOFF.json` as
> `18_dA-02` and `txtB-01`.
>
> **`18_dA-02` — which of the 19 solo `18_displacement` documents fail which clause.** The answer is that clause
> B ("no page may have every run out") cannot fire at all on this population — `n_out == n` implies the count
> clause already fires for every n ≥ 3, and the smallest page carries 24 runs. All 19 fail on the **count** clause;
> 5 of them also fail the tail clause beyond doubt. It then ranked the knobs by how many of the 19 they would
> clear and put a ceiling on the class for the first time: **5 documents clean outright, 5 marginal, 9 impossible
> by any level change.** Its rank 1 is the cell's `w:before` level (`DocxWriter.java:6911-6921` accepted,
> `:6923-6933` fallback) — the one vertical knob with a measured 1:1 response in Google that does not disturb the
> row pitch, which is exactly what the previous run's refutation did not test: it used that knob to try to move
> the *pitch*, and the pitch is what Google floors.
>
> **`txtB-01` — the .txt half.** It found the same class of defect I then fixed: the brief's 186-of-213 is eight
> days old, and the .txt half is **209 of 214, 5 failing, 97.7 % clean**, not 27 documents short. It then split
> those 5 into writer, checker and wall, and flagged six instrument problems in the .txt store — including that
> `abstained` is structurally always 0, so the store cannot report an abstention at all.
>
> ## What I did not do, and why
>
> I did not take `18_displacement` to a build. Its rank-1 construct needs a Google render per document to be
> measured, the knob is a model change that touches every table document in the corpus, and with the slot at
> 70 minutes a wrong broad change would have been worse than none — non-negotiable 3 is that no document gets
> worse. The lead is written down with its ceiling and its exact lines, which is the part the next run cannot
> reconstruct cheaply.
>
> `regress.py --check` PASSes and `measure_gate.py` reads READY before this commit. `google-safe` ran on the
> commit and reported that no construct Google ignores has spread.
>
> ## The second fix, and why the gate that refused it was the work
>
> `report.py` had carried a self-check row for days: *.txt age: measured 10.1 h ago — nothing re-measures
> this on a schedule; run `txt_gate.py --score 60`.* I ran it and the gate refused with
> **"the txt ratchet refused: a document got worse"**. Nothing had got worse. `txt_rank.py` returns 3 when
> the marks are *stale* — stamped under a different check set — and `txt_gate.py` prints its
> ratchet-refusal line for any non-zero exit, so **a gate that could not compare was reporting as a gate
> that found a regression.** `RATCHET-TXT.json` said `9f988a43056f`; the live `verify_txt.py` is
> `6816a65da518`. Both are 12 checks: the set did not change, the implementations did.
>
> So I snapshotted the committed `RANKING-TXT.csv`, re-scored **all 214 documents** under the live
> instrument, and compared row by row — the comparison could not be the store grading itself, which is the
> failure the marks file exists to prevent. **0 worse, 0 better, 209 clean of 214.** Then I reset the
> marks to that measurement, keeping any older mark that was strictly better (there were none), with the
> reason written into the file itself. `txt_rank.py` now exits 0 and prints *ratchet: no document got
> worse*; `txt_gate.py --gate` reads 214 scored, 209 clean, docx untouched at `84a302a51b18c242`.
>
> The .txt half has had **no working regression check at all** since the instrument moved. Any future .txt
> change would have hit the same wall, and the honest reading of that wall — "I cannot tell" — was being
> printed as "something got worse".
>
> ## A tool nobody calls is the same frozen number with more files
>
> `charter.py` existing is not a fix. So check **11** now runs inside `report.py`'s self-check on every
> report: it recomputes the block from the stores and, when they disagree, prints the disagreement the
> way the .txt-age row is printed — not "something is broken", but "a number reads as current and is not".
>
> It fired on its first run, on a number I had set twenty minutes earlier. The charter said **49** clean of
> 206 in Google; the store said **50**. A document had gone clean in the meantime — `391_survey_questionnaire_grid`,
> 41/42 → 42/42, from commit `a5f43455` — and nothing would have moved the charter for another eight days.
> `charter.py --write` set it to 50 and the gap to 164.
>
> With that check live and the two findings under their agent ids, the self-check row read this, for the
> first time in this store:
>
> ```
> | Self-check | every field agrees with its second source |
> ```
>
> That is the whole argument for this run: the number a run steers by is now measured, and something
> refuses when it stops being measured.
>
> The table above prints two disagreements again, and both are honest and neither is this run's work: the
> attempt counter drifted by one when I re-recorded the two attempts after the run window was reset to the
> 23:18 claim, and agents from *earlier* crons (`txtA-01`, `17_mB-01`) are still marked running with no
> finding under their ids. I did not invent outcomes for agents I did not deploy.
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).

Accounts share 34% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.3 h ago** |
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
| Slot window | 00:18 → running · 57 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 57 |
| Longest silence | **23.6 min** — from 00:24:31, after `pending.py: reading the pending gate` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **4 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **40 min** | `###############` |
| report - the report and the chain | **3 min** | `#` |
| other - not attributed to a tool | **8 min** | `###` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `relay: checking pod prep`
- `relay: applying 18-small-dy-cellbefore.patch`
- `relay: measuring corpus on patched engine (slice 1)`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 37 item(s) you can close - run pending.py and take them in its order before the class below. TAKE 18_displacement, but NOT rank 1 as previously written: FINDINGS/18dA-03-CELLBEFORE-CENSUS-29NOV-relay.md measures that the fallback branch (DocxWriter.java:6923-6933) takes 0 of 1711 table cells on the 19 solo documents - it is inert there, and forcing the accepted branch predicts 0 clears. The live lever is the deficit rule at :7010-7013, which overrides 758 of 1642 accepted cells at median +3.15 pt. PATCHES/18-small-dy-cellbefore.patch rescales exactly that branch and compiles to engine f4ce54f257d15f1c - the engine Google measured on 27 Nov, where 74_balance_indented_subitems went 41/42 -> 42/42 and 72_bank_statement stayed 41/42. Worth +1 clean document, measured, NOT 7 and NOT 53.9. What is missing is only the corpus pass: run it with P2W_ENGINE_SRC=/scratch/work/CS or p2w.py builds /scratch/work/p2w/repo (a separate clone at 78fe0481 without the patch - measured this run). Before committing, check 46_text_crossing_rule on bus-timetable, which this construct created at 3.1 pt on 27 Nov, and the four documents it pushes further from zero: 10_stamp_as_image, eway-bill, 72_bank_statement, balance-sheet-two-columns-of-figures.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
