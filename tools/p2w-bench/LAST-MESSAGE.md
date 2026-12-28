# Fixer report - 2026-12-29 04:15

```
# P2W Fixer - Run Report

**29 Dec 2026 · slot 04:15 → running IST · 28 min**

## Which stage, and the two numbers that decide it

**STAGE C — new document fixing.** Google refused **0** of 244 and LibreOffice refused **0** of 244 on the
page count, so Stage A has nothing to work. `snapshot.py` reads **68 frozen, 0 still open** — CLEAR —
so Stage B has nothing to work either. `classpick.py` read the ceiling at **38 of 244** while
`18_displacement` was skipped: the run reopened it (`skip.py --reset 18_displacement`) — ceiling 244
of 244, 0 documents held back — and attempted it. The class is skipped again after the revert.

## Attempt 53 — the BOX-EXACT construct: 3 CLEAN in Google, 1 check lost in Google, 2 in LO. REVERTED.

`DocxWriter.spacing()`: in the auto branch, where the paragraph's tallest run is a face whose GOOGLE
line box was measured (DejaVuSerif 1.2002 em) at size >= 9.5 pt, write
`w:before = pitch - r_g*size`, `w:line = 20*r_g*size`, **`w:lineRule="exact"`** instead of
`w:line="240" lineRule="auto"`. Under `exact` the two readers separate: Word and LibreOffice honour
w:line as twips (advance = before + w:line/20 = pitch) and Google ignores w:line and lays its own box
(advance = before + r_g*size = pitch). `-Dp2w.boxExact=0` reproduces HEAD byte for byte.

Byte arm on the HEAD .docx of `313_power_of_attorney` (release `p2w-boxexact-29dec`): **GOOGLE 42/42
and LIBREOFFICE 42/42** (41/42 Google at HEAD, failing 18_displacement alone). In the engine
`90018e28d2cbdf9c`, **26 of 244** `word/document.xml` moved, all 26 measured in Google (release
`p2w-boxexact-eng-29dec`, suffix `boxexacteng29`) and LO.

| | HEAD `d18f7d0f42813e8d` | attempt 53 |
|---|---:|---:|
| Google clean, whole corpus | 30 of 244 | **33 of 244** |
| documents becoming CLEAN | - | **3** (`310_court_judgment`, `313_power_of_attorney`, `321_auditors_report`) |
| documents gaining a check | - | 6 (those three + `352_certificate_ornate_border`, `371_experience_certificate` 18_displacement, `405_sheet_music_lyrics` 46_text_crossing_rule) |
| documents losing a check | - | **1** (`312_affidavit_stamp_paper` +59_shape_anchor) |
| page-count refused | 0 | **0** (370_offer_letter stays 1 page — attempt 52 refused it) |
| LibreOffice clean | 77 | **75** (`370_offer_letter`, `405_sheet_music_lyrics` LOSE 18_displacement) |

`regress.py --check`: **REFUSED** — "312_affidavit_stamp_paper newly fails 59_shape_anchor".

**Why it does not land.** LibreOffice puts a `lineRule="exact"` baseline at `0.8 * box`, so the
construct sits `0.2 * box` = 0.24 em (2.4 pt at 10 pt) higher than the auto construct did: inside the
0.35*size tolerance for body sizes, over the 4.5 pt cap for 24 pt text (405's three 24 pt "G" runs).
`before` is pinned by Google's advance and `w:line` by LO's advance, so the term is forced. Tried as a
rescue: `w:line += 0.25*r_g*size` to put LO's baseline back — LO then fails **23_line_pitch** on all
three (313 18.5 -> 21.5, 370 18.3 -> 18.7, 405 120.0 -> 127.4). `lineRule="atLeast"` with the same
numbers measured the same in LO (370 n_out 8 worst 4.22; 405 3 worst 5.20; 313/310/321/312 pass).

**Stage D fix LANDED** (`e093b3641`): the committed build manifest was 7.5 h older than the last
engine commit — `corpus-changed.py --status` read "changed 16 of 244", `docx-moved.py` read 12 MOVED
against the tree's own build. Re-recorded for the engine in the tree; both now read 0 and
`regress.py --check` PASSES. Engine back at `d18f7d0f42813e8d`, corpus 244/244 reconverted,
`benchmarks/gverify` and `gverify-lo` restored. 1 sub-agent deployed (w:line multiple + paragraph
mark prior art — both levers closed).

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | d18f7d0f42813e8d |
| Age of that measurement | 540 min |
| Clean across **all** engines | **30** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **53** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9873** of 10639 (92.8%) on 244 documents |
| Check-instances still failing | **766** |
| Kept attempts vs documents clean | **49** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 0 were scored on the check code in the tree (sha1:7f52ee3e2); the other -30 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (36 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **34** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.44%** — mean 6.71 → 14.67 |
| Regressions | **142** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:41 | **reverted** | 6/244 | ATTEMPT 54 (29 Dec, this run) - THE BOX-EXACT CONSTRUCT: the auto page's w:line becomes the face's own GOOGLE line box under lineRule="exact" (w:line = 1.2002*size twips, before = pitch - that box), so LibreOffice honours it as twips and Google ignores it and lays its own box - both advance the pitc |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **2026-12-29 02:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 04:15 → running · 28 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 56 |
| Longest silence | **10.3 min** — from 04:28:29, after `18_displacement attempt 54: box-exact construct measured 42/42 Google ` |
| Silences over 2 min | 3 |
| Time with no tool call | **19 min of 27 = 70%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `######` |
| fix - diagnose and change the engine | **12 min** | `##########` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `#####` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 129. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 129 item(s) you can close - run pending.py and take them in its order before the class below. STAGE C: new document fixing, target 243 of 244 clean on Google and LibreOffice and .txt. Google clean 30 of 244. The sub-agent census of benchmarks/gverify/*.json (FINDINGS/28DEC-AGENT-STAGE-C-TARGETS-18_DISPLACEMENT-SOLE-FAILURE-ON-53-OF-244-28DEC-agent.md): 18_displacement fails 206 of 244 and is the ONLY failing check on 53 documents (Google clean 30 -> 83 if cleared); no other check is the sole failure on even one document. 51 documents fail exactly two checks. 18_displacement is PARKED at 43 attempts (state skipped) and the second sub-agent found NO untried google-safe lever on the 53 (all construct families measured and refused; w:position is on google_safe IGNORED). classpick.py suggests 04_chars_missing (open lead). PENDING FIRST is still the live list: 133 rows, deferred, not blocking. Also open: the ratchet row for 51_field_values (kept, 2/243 moved, never ratcheted at corpus scale).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
