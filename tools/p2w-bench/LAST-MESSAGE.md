# 13 Dec relay - slot 08:14 -> running IST, 15 min, STAGE A

Stage **A**: Google refused **16** and LibreOffice refused **7** (`pagecount.py`), so the only row a
run may take is `[page-count]` and no new class was opened. The clean counts beside them, both on
the engine in the tree `a8562a56bb5e7cb3` (corpus converted on it, 244 of 244, stamp
2026-12-13T02:45:00): **Google 13 pass every check offered** (`gverify.py --report`) and
**LibreOffice 66/228 pass every check offered** (`--matrix`, the 228 being the pair set).

The slot was dead when this run opened. The :50 run claimed at 07:45:42, pushed its report at
07:52:10 (`333ac0f`) and stopped without releasing; its last beat was 06:20 and its last tool event
07:52:08. `--claim-fixer` still read "busy - last activity 28 min" because the claim stamp, not the
last activity, was 28 min old. Force-released on that evidence (`BLOCKERS.md`), re-claimed 08:14.

**Patches in hand: none. Rows closed: 0. Attempts: 0. Refusal counts unchanged: 16 Google, 7
LibreOffice.** No engine file differs from HEAD, so by the five-part test this run made no attempt
on a `[page-count]` row and this report does not claim one.

What landed instead, one commit `5a653e8`, `commit-gate.sh` PASS, nothing worse in either format:

* `tools/p2w-bench/refusal-map.py` - renders each refused document in both renderers and measures
  the lowest **text** ink per page (drawings excluded: a full-page background rule makes every page
  read 842.2 of 841.9 and separates nothing), then names the mechanism.
* `FINDINGS/REFUSALS-SEPARATE-INTO-TWO-MECHANISMS-AND-401S-SURPLUS-IS-EMPTY-13DEC-relay.md` - the
  map of all 16: **G-expands 10, tail-spill 2, equal 4**. `eq-matrix-05` lays 1035.8 pt of text in
  Google against LibreOffice's 496.6 (2.09x); `363_warranty_card` 1284.2 against 785.3.
  `401_trifold_brochure`'s surplus page carries **0.0 pt of text** - an empty second sheet.
* The arm that could fix those 10 never fires: the rewrite is gated on
  `writtenTw + googleExtraTw > pageBudgetTw`, which on `eq-matrix-05` reads 6233 + 2074 = 8307
  against a 11904 budget while Google lays 1035.8 pt on a 595.3 pt page. The trigger, not the
  remedy, is the next thing to look at.
* The store is wrong on three documents against a fresh render: Prakashan 19 -> **13**, 041122
  14 -> **12**, Fillable 14 -> **12** (sources 10, 9, 9). Count unchanged, magnitude wrong.
* Left undone on purpose: three staging releases from the dead 07:45 run still hold corpus .docx
  publicly. `OWNERSHIP.md` forbids deleting a release asset and those hold that run's evidence, so
  they are named in `BLOCKERS.md` instead of deleted.

The tables below are `report.py`'s own output for this run, unaltered.

---

# Fixer report - 2026-12-13 08:14

```
# P2W Fixer - Run Report

**13 Dec 2026 · slot 08:14 → 08:30 IST · 15 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9117** of 9932 (91.8%) on 228 documents |
| Check-instances still failing | **815** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries pageplus-one-cau, pageattempt-ledg - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.41%** — mean 6.71 → 14.66 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **0** of the 228 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **16** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> The slot was dead when this run opened: the :50 run claimed at 07:45:42, pushed its report at
> 07:52:10 and never released, and --claim-fixer still read "busy - last activity 28 min" because
> the claim stamp, not the last activity, was 28 min old. Force-released on the evidence (last beat
> 06:20, 113 min old; last tool event 07:52:08) and re-claimed at 08:14.
>
> After that: STAGE A, Google 16 refused and LibreOffice 7 refused, so the only row a run may take is
> [page-count]. No engine change was attempted, and that is the run's failure. What was done instead
> was the measurement the class was missing: refusal-map.py renders each refused document in both
> renderers and measures the lowest TEXT ink per page, and it separates the 16 into G-expands 10,
> tail-spill 2, equal 4. On 10 of them the arm that could fix the page never fires, because the
> rewrite's trigger reads the writer's own sum (6233 of a 11904 budget on eq-matrix-05) against a
> page Google lays at 1035.8 pt. On 401_trifold_brochure the surplus page holds 0.0 pt of text - an
> empty second sheet, which is a trailing-element defect and needs no render to diagnose.
>
> So nothing moved because the run spent its slot finding out which of the sixteen it could have
> moved, and then did not move one. The next run starts with the three named documents and the
> trigger, each with its number attached.

## The txt

| | |
|:--|:--|
| Measured | **1.2 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageplus-one-cause-01` | what is the last block element and the page height b | 08:30 | - | - |
| `pageattempt-ledger-01` | what has already been tried on the page-count class  | 08:30 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 08:14 → 08:30 · 15 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 24 |
| Longest silence | **13.7 min** — from 08:14:54, after `relay 08:15: slot reclaimed, reading stage numbers` |
| Silences over 2 min | 1 |
| Time with no tool call | **13 min of 16 = 86%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **13 min** | `#####################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 256 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
