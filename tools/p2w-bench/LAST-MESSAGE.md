# Fixer report - 2026-12-01 10:11

```
# P2W Fixer - Run Report

**01 Dec 2026 · slot 10:11 → running IST · 1 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8334** of 8833 (94.4%) on 202 documents |
| Check-instances still failing | **499** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - run window: RUN.json says this run began at 10:11 vs TIMELINE.jsonl records the claim at 08:21, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **202** re-measured on this engine - **4** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 4 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (63 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 10:11 | **lead** | 0/None | ANNOT-CONTENTS-PRINTING-ONLY applied and built (engine ff42f6bac043a2ad), corpus converted 214/214. 600 .txt 7/8 -> 8/8 PASS; corpus txt 209 -> 210 clean (98.1%); txt ratchet: no document worse. .docx |

## Why nothing moved, in this run's own words

> One change was measured and it moved one document in the `.txt`: `600_reviewed_invoice_with_annotations`
> went 7 passed / 1 failed to **8 passed / 0 failed** on `verify_txt.py`, and the corpus `.txt` went
> **209 to 210 clean** (98.1%, 4 failing) with the txt ratchet reporting no document worse. It did not
> become a committed engine change, and the reason is not the patch.
>
> `rank.py` will not publish `benchmarks/RANKING.csv` unless **212** documents are measured. This pod
> measures **202 of 213**: `p2w.py` says LibreOffice gave no render for `041122-Account_Opening_Form`,
> `Account_Opening_Form_Fillable_filled` and `Prakashan_Print_Fidelity_Handbook` after two attempts each
> at 48-50 s, plus eight more in the same batch. The committed table holds 213 rows, so it was measured
> where every document rendered. No published table means nothing for `regress.py --stamp --only docx`
> to stamp, and no stamp means the pre-commit hook refuses the engine change. Stamping over a leg the
> gate cannot see is the silent pass the gate exists to refuse, so the patch stayed in `PATCHES/`.
>
> Two findings of today were also corrected from the source: `drawnByAppearance` at `PdfToWord.java:2366`
> is case-**sensitive** (no `toLowerCase`, and its Javadoc uses 600's `Approved`/`APPROVED` as the worked
> example), so the allow-list patch's stated reason for exempting `Stamp` is false, and the comment the
> additive patch adds at `:966` inherits that wrong premise. The additive patch shipped instead because
> the allow-list one also deletes the `flat` content-stream test at the call site, which is the only
> guard against a `/Contents` the generator already drew into the content stream.

## The txt

| | |
|:--|:--|
| Measured | **1.6 h ago** |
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
| Slot window | 10:11 → running · 1 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 7 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| report - the report and the chain | **1 min** | `######################` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |



## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 34 item(s) you can close - run pending.py and take them in its order before the class below. apply PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch, build, convert --force, then START score-slice.py BY MINUTE 10 - a fresh pod pays 43 min for 213 docs and the store is not in git

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
