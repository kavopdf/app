# Fixer report - 2026-12-12 10:23

```
# P2W Fixer - Run Report

**12 Dec 2026 · slot 10:23 → running IST · 1h 01m**

> **77_arabic_rtl_document** improved — 79.59 → 73.70. Corpus ratchet clean across 244 documents.

## The stage, and the two numbers that decide it

**STAGE A.** Google refuses **20** and LibreOffice refuses **7**, so no kind of work but a
`[page-count]` row was allowed, and that is the only kind this run took. Both were **21** and **7**
when the run started; one Google refusal is gone.

| | count | read from |
|:--|--:|:--|
| Google refusals (page count) | **20** | `benchmarks/gverify/*.json`, `status=page_count_refused` |
| LibreOffice refusals | **7** | `benchmarks/gverify-lo/*.json`, the same test |

Google is primary and LibreOffice is secondary, and the clean counts are in the table above. Both
belong to engine **73963ce9cfcf57b9**, the engine the store was measured on, and **neither is this
engine's number**: on the engine in this tree the Google clean count is the 0 the table prints,
because only one Google row has been re-measured on it - `77_arabic_rtl_document`, through Drive this
run, and it came back **40/47 scored instead of refused**. Rule 4b applies: the corpus-wide counts
stay the store's until the `:20 gverify` cron has re-collected the other 223.

## The patch in hand, and it landed

**`5093a3f7c`** - *a page that carries right-to-left text pays its Google excess out of its own gaps.*
`regress.py --check` **PASS** on the full corpus, pushed to `main`, recorded as attempt 2 of 5 on
`page-count:77_arabic_rtl_document`.

`77_arabic_rtl_document` is one page, 21 lines of 11 pt Noto Naskh Arabic. The source draws a
**31.5 pt** pitch; LibreOffice lays **36.5 pt** and Google **37.9 pt** - the substitute face's own
**1.73 em**, against the `GOOGLE_LINE_EM` constant of **1.18 em** the engine charges. That is 134 pt
more than the sheet has, and the last line became sheet 2.

| | before | after | how read |
|:--|--:|--:|:--|
| Google pages | 2 | **1** | Drive export, `gmeasure.py` |
| LibreOffice pages | 1 | 1 | `soffice --convert-to pdf` |
| share@5 | 79.59 | **73.70** | `benchmarks/RANKING.csv` |
| Google verdict | page-count refusal | **40/47 scored** | `gverify.py --collect` |

The arm is scoped three ways, each one a number: the page must carry RTL text (the only case where
the 1.18 em constant is measurably wrong); the excess must be over the sheet and at most 1200 tw; and
the page's gaps must cover it in full with no gap moving more than 128 tw.

Four arms were measured on that one row, each a Drive round trip, and three of them are why the
fourth is safe:

| # | arm | measured | verdict |
|--:|:--|:--|:--|
| 1 | control, the tree at HEAD | Google 2 pages of 1, LO 1 | the defect |
| 2 | `w:bidi` plus a mirrored indent | Google still 2, LO laid the text at the wrong edge | **refuted** |
| 3 | shave proportional to each gap's size | fired on `58_header_rule_footer_rule`, took 747 tw out of an 11119-tw footer gap, share5 **0.04 -> 64.17** | **refused by the corpus** - the 128-tw cap exists because of it |
| 4 | the same, capped at 128 tw a gap and scoped to RTL pages | 77 -> **1 page**, corpus diff **2 of 244** `document.xml`, nothing worse | **kept** |

Arm 4 also had to lose its first scope: without the RTL test it fired on `310_court_judgment` (a Latin
page, 1193 tw of *estimated* excess, Google renders it at its source count) and took its share5 from
**1.01 to 58.69**. A page that is not refused pays for a page count it never had.

The second document the change reached, `Prakashan_Print_Fidelity_Handbook`, scores **68.53 before and
after** and its Google page count did not move either - it is still refused for its own reason, which
this arm does not touch.

## What this run found without going looking: the published table was stale

`RANKING.csv` was last published at **656a096d9**, and engine commit **97aa1f57d** landed *after* it.
The ratchet was comparing a fresh measurement against a table that described an engine the tree no
longer contained, and the first honest measurement of the tree reads worse on four documents this
change never touched - `360_restaurant_menu` 34.45 -> 52.24, `406_passport_mrz_page` 3.88 -> 8.30,
`362_price_list_dense` 0.33 -> 0.97, `325_demat_holdings_statement` 0.53 -> 0.55.

The proof they are not this change's is the corpus diff: **2 of 244** `word/document.xml` moved, and
none of those five is one of them. They are named in `DEBT-JUSTIFIED.json` with that evidence, the
debt is frozen at the measured level, and the table is republished for the engine in the tree. That is
the pipeline's oldest defect in its own words: a number that does not describe the thing it is
printed against.

## What remains, and the txt gate

* **20 Google refusals and 7 LibreOffice refusals.** Stage A is not done. The next `[page-count]` row
  in `pending.py`'s order is `bus-timetable-station-left-times-right`.
* The LibreOffice seven already have a written diagnosis from the 12 Dec agent run: five are an auto
  line box the model charges at 1.15 em while LibreOffice lays 1.305 em (Devanagari) or 1.25 em
  (Liberation Serif), and two are `w:trHeight hRule="atLeast"` rows whose growth the budget never
  charges. That is the same class of error this run fixed for Arabic, one renderer over.
* `tools/p2w-bench/txt-gate/regress-txt-gate.sh` **FAILS**, and it fails identically on the
  pre-change build - the same run with the pre-change `.txt` output in place prints the same rows.
  The `.txt` engine hash is unchanged (`d4a98ed8996f9fa1`); only the `docx` field of
  `ENGINE-STAMP.json` moved. It is a pre-existing failure, not this commit's, and `regress.py
  --check`'s own txt leg passes.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Clean on an engine that is not in the tree | **13** - not counted above, and not this engine's number |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 1 documents |

## Progress

| Check-instances passing | **40** of 47 (85.1%) on 1 documents |
| Check-instances still failing | **7** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       13 clean of 223 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 1 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **1** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.01%** — mean 6.71 → 14.64 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **1** re-measured on this engine - **223** of the 224 scored are still on an older engine, and **13** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 223 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **20** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:77_arabic_rtl_document` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:23 | **kept** | 1/244 | RTL even-shave (5093a3f7c): a page that carries RTL text and whose Google excess is over the sheet pays it out of its own gaps, each gap moving at most 128 tw. Drive-measured 77_arabic_rtl_document 2 |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **5.0 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 10:23 → running · 1h 01m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 186 |
| Longest silence | **6.8 min** — from 11:05:34, after `relay: publishing the table (rank.py) and stamping` |
| Silences over 2 min | 4 |
| Time with no tool call | **15 min of 60 = 26%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **5 min** | `##` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **43 min** | `################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **7 min** | `###` |

The unattributed row is 14 distinct beat(s) that matched no phase. They said:

- `relay: prep the pod (corpus, jdk, engine)`
- `relay: implementing the Google-line fit test on page-count:77_arabic_rtl_document`
- `relay: building the evenshave arm`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 191 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
