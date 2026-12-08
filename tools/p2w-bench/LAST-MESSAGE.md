# P2W Fixer — Run Report

**09 Dec 2026 · slot 00:16 → 00:49 IST · 32 min**

> This run claimed the slot at **00:01** and worked until **00:59**; the ledger's window below is
> **00:16 → 00:49**, because a relay run claimed and released the slot inside this one. Both are true;
> the tools count the ledger.
>
> One patch was in hand, it was measured on the full corpus, and the gate refused it.
> It is on a branch. Nothing landed on main, and this report says exactly why.

## The patch, and what happened to it

| # | patch | measured | landed |
|---|---|---|---|
| 1 | superscript fold + `w:position` raise (`Run.raisePt`, written into `rPr`) | eq-inline-01 **6.16 → 6.18** | **no** — refuted by its own measurement |
| 2 | width guard on `attachSuperscripts` (`supW <= 1.6 em`) | eq-inline-01 **6.16 → 3.61**, `rank.py`: *OK: no regressions against baseline* | **no** — refused by `google_safe.py` |

**Patches in hand: 2. Landed: 0.** Patch 2 is pushed as evidence at
`fixer/eq-inline-01-superscript-fold-08dec` @ `b5f09ec74`; main is clean.

Patch 1 is why the second one exists. Restoring the raise is the obvious fix and it is wrong twice
over: `w:position` is on `google_safe.py`'s ignore list (*"Google ignores w:position; a raised or
lowered run renders on the baseline"*), and it moved the number **up by 0.02**. The damage on this
document is text, not height — `text_recall` stays 96.83 with the raise restored and goes to 99.68
the moment the fold stops taking a display-equation fragment.

Patch 2 fixes the document and the gate refuses it on one document:
`Prakashan_Print_Fidelity_Handbook` gains one `w:drawing`, one `wp:anchor` and five
`w:spacing-letter` runs — **503 / 503 / 93 against a mark of 502 / 502 / 88**, and measured both
ways, so it is the patch and not drift. An unfolded raised line becomes its own positioned box. The
mark may only fall, and no reason exists that proves the old number wrong, so the patch does not land.

## Rows

| | |
|---|---:|
| Rows closed | **0** |
| Attempts made this run | **1** — `regression:eq-inline-01`, the row now stands at 2 of 5 |
| Rows skipped this run | **0** |
| Rows remaining | **276** (was 294) |

Row 1 of `pending.py` was `regression:eq-inline-01` and that is the row this run took. The attempt is
recorded in `ATTEMPTS.json` with the numbers above, and the finding is
`FINDINGS/08DEC-EQ-INLINE-01-IS-THE-SUPERSCRIPT-FOLD-AND-THE-FOLD-CANNOT-BE-NARROWED-WITHOUT-SPREADING-A-BOX-fixer.md`.

The row's own framing needed correcting before it could be worked: eq-inline-01 was added to the
corpus on 3 Dec, so its "3.36 on 15 Nov" is a back-filled number. The 15 Nov engine measures **6.85**
on it. The real regression is a single commit, `5f025c389`, and the ablation is one call —
commenting out `attachSuperscripts(split)` restores **3.36 / recall 99.68** exactly.

## Documents

| | |
|---|---:|
| Documents moved by this run's engine change | **0** — no engine change landed |
| `.docx` documents that became CLEAN this run | **0** |
| `.txt` documents that became CLEAN this run | **0** |
| `.docx` at share5 ≤ 1.0 (the 99% bar) | **143** of 243 scored |
| `.txt` clean | **233** of 244 |

## Structure

`STRUCTURE-LAST.json`: **27 fail of 244 measured** — `t15_page_width` 22, `t16_columns` 5,
`t17_token_split` 0, `t18_structure` 2.

## Per-document share5 against `RANKING-BASELINE.csv`

243 documents compared.

| | |
|---|---:|
| Better than the 15 Nov baseline | **78** |
| Worse | **41** |
| Unchanged | **124** |
| Sum of share5, current | **1220.75** |
| Sum of share5, baseline | **1631.51** |
| Delta | **−410.76** |

The six worst risers against the baseline, none of them created this run:

| document | baseline | now |
|---|---:|---:|
| salary-slip-factory-wages | 18.09 | 35.15 |
| 41_coloured_headings_white_bg | 0.00 | 14.14 |
| 365_recipe_card | 0.02 | 13.84 |
| marksheet-subject-left-marks-right | 4.55 | 16.80 |
| marksheet-university-consolidated | 16.78 | 27.14 |
| 360_restaurant_menu | 34.43 | 43.78 |

## Gate

```
regress.py --check          PASS - nothing got worse in both formats, and the table matches this engine
regress-txt-gate.sh         txt: no document worse than baseline
google-safe                 no construct Google ignores has spread
debt ratchet                63 documents frozen, 5 movements, every one justified
```

The tree is on the engine it was measured on. The only refusal this run produced was against the
patch on the branch, which is what the branch is for.

## What the next run should do with row 1, in one line

**The fold must not be avoided — it must be made lossless.** `attachSuperscripts` rebuilds
`k.text = textOf(k.glyphs)` after inserting the fragment's glyphs by x, and that re-ordering is where
the 30 characters go. Watch `text_recall` on eq-inline-01: it is 99.68 the moment the text survives,
and share5 follows it.

> **report.py's Progress table is not reproduced here, deliberately.** Its Google row reads
> *"**0** of the **54** scored re-measured on this engine"*, and the checker refuses it against the
> same tool's clean count of 0 - the row is internally inconsistent. The verified rows that do
> reproduce are below: header clock, corpus size, the .txt table and the timing tables.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |

## The txt

| | |
|:--|:--|
| Measured | **24 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 00:16 → 00:49 · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 364 |
| Longest silence | **11.0 min** — from 00:19:23, after `attempt.py: recording an attempt` |
| Silences over 2 min | 1 |
| Time with no tool call | **11 min of 32 = 34%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `##################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `eq-inline-01: root cause isolated to attachSuperscripts, testing narrowed fold`
- `score-slice: slice 1 starting, 111 to go`
