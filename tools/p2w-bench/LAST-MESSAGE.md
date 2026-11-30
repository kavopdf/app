# P2W Fixer - Run Report

**30 Nov 2026 · slot 20:02 → running IST · 73 min · 1 attempt, 0 kept, 1 measured lead**

> The patch the last run left on the shelf was applied, built, converted and **measured on 209 of 214 documents in
> Google**. It buys 2 clean documents and costs 30 failing check-instances, five of them on checks that were at zero.
> It was reverted clean. The restamp it was avoided for takes **27 minutes**, not the 25-minute window it was feared
> to need - that is now a number, not an estimate.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine |
| Not scored - page count did not match | **8** of the 214 gverify saw |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `18_displacement` - the guarded row-border pair |
| The rotation says | `18_displacement` - the run agreed with it |

## The attempt, in numbers

`ROW-BORDER-PAIR-GUARDED-30NOV.patch`, DocxWriter.java only (80 insertions), engine `072b500a4f61de28`.
Build 37 s. Corpus converted 214/214, 0 failed, stamp written. Restamped in Google: 214/214 converted, 214/214
exported, 209 scored before the slot closed.

| | before `f4ce54f257d15f1c` | after `072b500a4f61de28` |
|:--|--:|--:|
| documents clean | **48** | **50** |
| documents that left the clean set | - | **0** |
| failing check-instances | **515** | **545** |

`303_discharge_summary` 46/47 → **47/47**. `342_packing_list` 46/47 → **47/47**. Both predicted to the check by the
30 Nov A/B, and both delivered.

The cost is not noise: `01_page_count` 0 → **5**, `55_orientation_mix` 0 → **5**, `32_stroke_lines` 4 → 9,
`04_chars_missing` 54 → 57, `60_text_column_right_edge` 48 → 51, `45_char_accuracy` 33 → 36, `17_matched_runs` 26 → 29.
Five documents gained a page and five flipped their orientation mix. **Two clean documents do not pay for that.**

## Why it was reverted, and why the gate could not have stopped it

`regress.py --check` PASSED the docx content leg on the patched engine - "no document got worse, and no new one joined
the debt" - while the Google store showed 30 new failures. That leg reads `benchmarks/RANKING.csv`, the **LibreOffice**
table. **The gate's docx leg cannot see a Google regression.** That is worth more than the two documents and it is
recorded as the finding of the run.

The stamp could not be earned either. `rank.py` is the producer the 29 Nov blocker said did not exist, and it refuses
in one line: *"no per-document measurement in /scratch/work/p2w/dist2"*. `dist2` is empty on a fix pod;
`benchmarks/p2w.py --budget` fills it with LibreOffice renders. **The gate's third leg has a producer and still no
producer a 90-minute slot can afford** - a third full-corpus pass on top of the Google one.

## The restamp rate, measured

| step | wall |
|:--|--:|
| `gh release create` with 214 `.docx` assets | 49 s |
| `GOOGLEDRIVE_UPLOAD_FROM_URL` + convert, 214 concurrent, 214/214 ok | 229 s |
| export 107 → PDF | 104 s |
| export 107 → PDF | 85 s |
| `gvbatch.py --jobs 8`, 214 documents | ~19 min |
| **whole restamp** | **~27 min** |

1.05 s/document for upload+convert (12 in 12.6 s). No `s3key` problem, no probe branch, no manual step.
`gh-to-drive.py` does exactly what its docstring says. **This closes the "one unbatchable upload call per document"
blocker with a rate.**

## The txt

| | |
|:--|:--|
| Measured | **3.0 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

Two, both returned with the work asked for.

* **`25_invisible_text`** - the brief's claim that the check is blind is **out of date**: the pixel-ring repair is at
  HEAD and fails 5 documents. Two real holes were found and closed. (1) The "vector fallback for a pod without numpy"
  is a fabricated pass - with numpy blocked, a white-on-white page measures 0 and PASSES; the fix makes it a recorded
  skip, never a pass. (2) Text in render mode 3 or 7 has no ink and no background can reveal it;
  `get_text("dict")` returns an identical span for mode 0 and mode 3, and `get_texttrace()` `type` is the only
  operand that separates them. `test_checks.py` 44/44, zero verdict changes on the 6 corpus PDFs in the repo.
* **`60_text_column_right_edge`** - worth 17.1 clean documents. The instrument is defective and it was proved, not
  argued: ten lines justified to 380.00 pt, rendered with ink ending at exactly 380.00 pt behind a tab-sized gap, are
  read as 350.56 pt and FAIL by 29.44 pt that does not exist. Patch at
  `tools/p2w-bench/PATCHES/60-RIGHT-EDGE-INSTRUMENT-30NOV.patch`, `git apply --check` clean, 116 real PDFs self-paired
  with 0 verdict changes. Its other half is a Google-cannot: the engine names `DejaVuSerif`/`DejaVuSans`, Google has
  neither and substitutes a face ~13 % narrower - 36 of the 48 failures are Google-only.

## Timing

| | |
|:--|:--|
| Slot window | 20:02 → running · 1h 13m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 43 |
| Longest silence | **8.1 min** — from 20:36:21, after `publishing 214 docx as a release for the Google restamp` |
| Silences over 2 min | 7 |
| Obstacles | 0 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | the agent returned an empty list of usable numbers - 57 of 213 documents scored in 1495 s, nothing measurable; |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **8 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **36 min** | `#################` |
| report - the report and the chain | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `building patched engine 072b500a`
- `publishing 214 docx as a release for the Google restamp`
- `running the commit gate`

## Next run

READ FIRST: `FINDINGS/RESTAMP-IS-15-MINUTES-AND-THE-PATCH-ADDS-FAILURES-30NOV-fixer.md`.
1. **Do not re-measure the restamp.** It is 27 minutes: 7.8 for Drive, ~19 for scoring.
2. The one question left on `18_displacement`: what does the guarded row-border pair do to the pagination of the five
   documents that newly fail `01_page_count`? Fix that and the patch lands, worth 2 clean documents and 30
   check-instances not lost.
3. `60_text_column_right_edge` has a patch that needs one Google round trip, and the round trip is now cheap.
