# Fixer report - 2026-12-01 13:32

```
# P2W Fixer - Run Report

**01 Dec 2026 · slot 13:32 → running IST · 2 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **3321** of 3524 (94.2%) on 81 documents |
| Check-instances still failing | **203** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - run window: RUN.json says this run began at 13:32 vs TIMELINE.jsonl records the claim at 13:19, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **17** of the **81** re-measured on this engine - **125** of the 206 scored are still on an older engine, and **35** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 125 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (62 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:32 | **lead** | 0/None | dither of trHeight (240,240,260) built and measured: dy span 26.50->3.74pt, slope 0.036->0.0003, but a pre-existing constant -4pt offset puts every run out (46/47->41/42); offset and slope must land t |

## Why nothing moved, in this run's own words

> `18_displacement` is not 100 documents with 100 bugs. On the four solo-18 documents re-rendered in Google
> this slot it is **one arithmetic error repeated once per table row**: 341's source row pitch is 13.00 pt
> and Google lays 13.50, 24 times, which is 12 pt of drift down a single page.
>
> Three probes, each changing one attribute and measured through Drive, say which lever is live.
> `w:hRule` is **inert** here - `atLeast` and `exact` lay the identical row on 320/341/403. The cell's
> `w:before` is **inert on the row** - 165, 155 and 145 all lay 13.50, while the body paragraph gap moves
> 1:1, so the edit landed and the row ignored it. `w:trHeight` is **live but quantised**: 260 -> 13.50,
> 250 -> 13.50, 240 -> 12.75. The step is 0.75 pt, one pixel at 96 dpi - the same grid the 28 Nov run
> found on `35_four_typefaces_one_page`, where the target 19.00 was not on it either. **The two findings
> are one law: Google lays table row heights on a 0.75 pt grid, and 13.00 and 14.00 are not multiples of
> it.** That is why 57 attempts have not moved this class: the engine asks for the right number and the
> renderer rounds it up, every row, forever.
>
> The way out is not a better number, it is a better *sequence*: track the ideal cumulative row bottom and
> give each row the difference, so the error sawtooths inside 0.75 pt instead of ramping to 12 pt. I built
> that and measured it - the drift does stop, dy span 26.50 -> 3.74 pt, slope 0.036 -> 0.0003, rms
> 2.00 -> 0.30 pt. It is not a win on its own, because it exposes a second, independent defect the drift
> was hiding: the table sits about 4 pt high, in HEAD too (`top-of-page dy -3.28` in both builds), and a
> flat -4 pt against a 2.1 pt tolerance is worse than a ramp that starts small - the score goes 46/47 to
> 41/42. So the two must land together, and that is the handover: **offset first, then dither, in one
> patch.** Probe 3b already proved the offset lever is 1:1 and expressible.
>
> All 14 probe Google Docs were trashed after their export. `app/` is clean; the `hRule` build is reverted
> and recorded as a recipe, not a patch, because it was refuted. Nothing was written to the store: the four
> before-measurements reproduced their stored verdicts exactly, which was the control.

### The run before this one said

>
>
> Nothing was kept because the one change this slot built and measured came out **neutral on the only
> evidence that was controlled**, and the slot could not buy the controlled evidence it lacked.
>
> The change was real and it did what it claimed at the byte level: on all 14 documents where
> `18_displacement` is the only stored failure, the patched engine moved part of the table gap out of
> `w:line` (Google draws 21.6 % of it) into `w:before` (1:1) - on `72_bank_statement_no_rules_right_amounts`,
> 109 twips, 5.45 pt, with `before + line` still equal to the gap to the twip, and `word/document.xml` the
> only file in the package that changed.
>
> Then Google was asked, 17 documents exported through Drive in this slot. Where HEAD and PATCHED were
> both measured on the engine in the tree - four documents - the result was identical, 4 of 4: 72_bank
> 41/42 both ways, 36_embedded 40/42 both ways, 68_journal 40/42 both ways, balance-sheet 40/42 both ways.
> On the one document whose gap the patch actually moves by 5.45 pt, the check did not flip. The four
> documents that *did* come out clean (31_times 42/42, insurance-policy-schedule 47/47, mobile-bill 47/47,
> two-tables-stacked 47/47) were compared against stored rows from engine `a05b20eb`, two revisions old,
> and have no same-engine HEAD to beat - and the same comparison produced three documents that *looked*
> like regressions and were not: HEAD and PATCHED both 40/42 on the same engine.
>
> So the honest verdict is neutral where it is controlled and unproven where it is not. Landing it needs a
> full 213-document re-conversion plus the 43-minute score before `regress.py --check` will speak, and this
> slot had 90 minutes of which 50 went to building, converting, exporting and scoring 17 documents in
> Google. The patch is in `FINDINGS/18-DISPLACEMENT-ROOM-FLOOR-MEASURED-NOT-LANDED-01DEC-fixer.md` with
> the falsifier that settles it in six minutes: measure HEAD on the four apparent winners, and if HEAD
> already reads 42/42 and 47/47, the wins are drift and the rule should be retired rather than landed.
>
> The second thing learned is cheaper and worth more than the patch: **the Google loop is not blocked.**
> `upload` -> `GOOGLEDRIVE_CREATE_FILE` -> `EXPORT` ran 17 times today with no refusal, in parallel, from a
> cold pod. What refuses is `gverify.py --collect`, and only because it compares `out/`'s engine stamp to
> the tree: a patched corpus cannot be collected until `corpus-convert.py --force` has rebuilt all 214 and
> written the stamp. `verify_google.compare(src, gd, docx)` is the same instrument without that check.
> That is a 10-minute rebuild standing between any run and a same-slot Google verdict on an engine change,
> and it is the cheapest thing in this repository to fix.
>
>
>
>
> # Why nothing was kept
>
> One attempt, measured, real: the `annotationRuns` narrowing. It moved a document - 600 goes from 7/8 to
> 8/8 applicable txt checks, `t12_word_invention` 83 -> 0, corpus .txt 209 -> 210 clean of 214, nothing
> worse - and it is not committed because of where the fix lives, not because of what it measured.
>
> The change is in `PdfToWord.java`, and `corpus-convert.py:134` excludes only `TxtWriter.java` from the
> docx fingerprint. So the moment the patch lands, every docx score in the table is "on an older engine",
> `measure_gate.py` stops saying READY, and the pre-commit hook refuses. Landing it honestly costs the full
> docx re-score plus a Google pass on 600. The previous run hit exactly this wall at 08:48 and at 08:50
> and lost the patch with its sandbox; this run hit the same wall with about twenty minutes left.
>
> So the wall is the finding. Not "the class is hard" - a 20-line change to one Java method that is
> measured, safe, and cannot be committed without 40 minutes of docx measurement that this slot did not
> have. The patch is now in `FINDINGS/annotation-narrowed-01DEC.patch` with its numbers, so the next run
> that has the slot can apply it, run the docx pass, and record a kept attempt instead of reconstructing
> the work a third time.
>
> What I did NOT do, and why: I did not re-implement the same two rules inside `TxtWriter` to get a
> txt-only commit. It would pass the gate and it would be a lie about the document - the `.docx` would
> still carry the sticky note's 30 characters that no page paints, so the `.txt` and the `.docx` would
> describe different documents, which is the one thing the charter says a document must not do.
>
> Accounts share 15% of their significant words - a different account (the cut is 50%).

Accounts share 16% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2.1 h ago** |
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
| Slot window | 13:32 → running · 2 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 6 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| report - the report and the chain | **2 min** | `#################` |
| other - not attributed to a tool | **0 min** | `#####` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `18_displacement -> lead`
- `relay: writing report`
- `relay: report final`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 32 item(s) you can close - run pending.py and take them in its order before the class below. apply PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch, build, convert --force, then START score-slice.py BY MINUTE 10 - a fresh pod pays 43 min for 213 docs and the store is not in git

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
