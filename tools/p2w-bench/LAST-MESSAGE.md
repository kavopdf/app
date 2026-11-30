# Fixer report - 2026-12-01 05:11

```
# P2W Fixer - Run Report

**01 Dec 2026 · slot 05:11 → running IST · 17 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **0** of 0 (0.0%) on 0 documents |
| Check-instances still failing | **0** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 6.2 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 05:11 vs TIMELINE.jsonl records the claim at 03:19, so the window was reset and the duration is short |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **0** of the **206** scored re-measured on this engine (a05b20eb05fe0fc8) - every row was measured on `f4ce54f257d15f1c` (206 of 206), newest 2026-11-30T13:00:22. **48** of the 206 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 206 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `04_chars_missing` - taken from the pending list (56 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `04_chars_missing` by hand instead |

## What this run did, in its own words

**The pod was cold and the slot was 55 minutes, so the docx prize was out of reach and I went for the
one leg where a change can land without a 43-minute rescore.** `measure_gate.py` says the docx table is
`READY` on engine `a05b20eb05fe0fc8` and `regress.py --check` PASSES - the previous run's revert left the
gate green, and that is the first thing this run verified rather than assumed. `pod-prep.sh` was warm for
the JDK, libs and corpus (an earlier `install-gate.sh` in this slot had already fetched them), so the
engine was compiled and the corpus converted inside the first twenty minutes.

**I did not land the guarded patch, and the reason is arithmetic, not doubt.** Its Google evidence is
already recorded (2 documents to 47/47 CLEAN); its price is a full local rescore, and `pod-prep.sh` prints
the number itself: score-slice is ~43 minutes, conversion ~7. The slot had 55 when I claimed. Starting a
rescore that cannot finish leaves the tree unmeasured for the next run, which is the trap the last report
named in its own handoff, so I did not start it.

**What I did instead is a measured lead on the .txt leg, where 209 of 214 are already clean and five are
not.** Four of the five fail `t12_word_invention`, and on `600_reviewed_invoice_with_annotations` the
surplus is 83 characters - the same drawn run written twice. `TxtWriter.java` dedupes consecutive paragraph
lines (`:565-568`) and never hands that ledger to `appendTable`, so a run the model holds in both a cell and
a paragraph line is emitted in full twice. The patch is `TxtWriter.java`-only, which matters: `regress.py:102`
excludes `TxtWriter.java` from the docx fingerprint, so a .txt change cannot move a .docx byte and the docx
table stays valid.

**Before and after, measured with the same instrument that wrote the store:** `600` t12 surplus **83 -> 30**.
Four other documents - two wide tables, the two bank forms, `Prakashan` - **unchanged**, and the two tables
still PASS. That is a real mechanism with a measured effect, and it is not enough to clear the document: the
remaining 30 characters are a sticky note's `/Contents`, which no page draws, so `t12` is right to charge
them and the question left is a policy one - is a sticky note page text or a comment? `50_annotation_text`
requires that string in the **.docx**, a different writer, so it is not this patch.

**What would overturn this:** a restamp over all 214 showing any document's t12 surplus rising, or `t01`
falling - the dedupe keys on text plus a 1.5 pt window on x and baseline, so two genuinely different cells
on one baseline are the case to look for. Neither was measured here; the other 209 are unmeasured and the
patch is filed, not committed, for exactly that reason.

**One thing the next run should not repeat:** `p2w.py` reported `DONE - 214 documents converted` after the
`TxtWriter` change, because the conversion staleness check keys on the docx fingerprint and a .txt-only edit
does not move it. A forced re-convert (`corpus-convert.py --force`) is required, or the restamp scores the
old .txt files and reports nothing moved.

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:29 | **lead** | 0/None | t12_word_invention is a duplicated container, not invented text: TxtWriter dedupes consecutive paragraph lines (TxtWriter.java:565-568) but never hands that ledger to appendTable, so a run the model p |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **6.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

**Two, and both returned in-turn rather than in the background** (this is an unattended run, so there is
nobody to answer a later result - the platform ran them inline).

* **`class-shortlist` (Explore)** - read `DOCS-ROOT-CAUSES-24NOV.md`, the six newest `FINDINGS/`, `gaps.py`,
  `classpick.py --leverage` and `pending.py`, and ranked the five open docx classes by open documents,
  engine-vs-check locus and recorded mechanism. It confirmed `18_displacement` is the largest prize (111
  open, leverage 53.2) and that its fix is written, applies clean and is already Google-measured - and it
  flagged that `59_shape_anchor` has **zero** engine defects and that `60`'s two engine levers are measured
  to buy nothing. That is why this run did not spend the slot on a new docx construct.
* **`t12 invention diagnosis` (general-purpose)** - read `TxtWriter.java` and `PdfToWord.writeTxt()` and
  named the duplicated-container mechanism and the patch this run then compiled and measured. Its patch was
  **uncompiled and unmeasured when it arrived**; every number in the section above is this run's own.

## Timing

| | |
|:--|:--|
| Slot window | 05:11 → running · 17 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 35 |
| Longest silence | **4.9 min** — from 05:19:19, after `gaps.py: reading the timeline` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `##########` |
| build - compiling the engine | **4 min** | `######` |
| other - not attributed to a tool | **4 min** | `######` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `relay: post-timeout, checking git state`
- `relay: txt leg inspection`
- `relay: building engine to screen t12 patch`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below. LAND THE GUARDED PATCH — it is Google-verified and nothing else is this close. 30 Nov 22:18 run measured PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch in Google on 4 documents (FINDINGS/18-DISPLACEMENT-GUARDED-PATCH-MEASURED-IN-GOOGLE-30NOV-fixer-2300.md): 303_discharge_summary 46/47 -> 47/47 CLEAN, 342_packing_list 46/47 -> 47/47 CLEAN, 314_tender_rfp_boq 44/47 -> 44/47 UNCHANGED (the regr-01 claim that it falls to 41/47 is refuted for this patch - it measured the unguarded one), boq-tender-bill-of-quantities unchanged. Do NOT spend the slot re-verifying it. The price is the local rescore and nothing else: apply patch, build 53 s, corpus-slice 214 (~9.5 min, 3 slices), then score-slice.py until DONE (~43 min) starting by minute 10, then rank.py, regress.py --stamp --only docx, regress.py --check, commit, push. The Google leg needs NO corpus pass: regress.py:213/255 compare per-document failure COUNTS between HEAD and the working tree and never read the engine field, so an unmeasured document is neutral. If the slot cannot hold the 43 min, do not start it - a rescore killed mid-flight leaves the tree unmeasured.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
