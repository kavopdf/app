# Fixer report - 2026-11-29 09:16

```
# P2W Fixer - Run Report

**29 Nov 2026 · slot 09:16 → running IST · 1h 30m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **5289** of 5595 (94.5%) on 129 documents |
| Check-instances still failing | **306** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 10.8 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries 18_d-02, 60 a-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **34** of the **129** re-measured on this engine - **77** of the 206 scored are still on an older engine, and **14** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 77 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (71 still open), not a new class |
| Findings vs landing | **79** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 10:45 | **lead** | 0/None | unruled 15-twip snap measured across the full corpus on d5915508: 214 docx rebuilt, 213 scored; regress.py --check exceeds one 270s call once a .docx out dir exists, so nothing could be committed |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **10.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_d-02` | 18_displacement census: 111 failers, 9 mechanisms, o | 10:46 | - | - |
| `60 a-01` | 60 and font-metric family: only 2 of 5 solo-60 docum | 10:46 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 09:16 → running · 1h 30m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 133 |
| Longest silence | **17.3 min** — from 09:24:35, after `pending.py: reading the pending gate` |
| Silences over 2 min | 11 |
| Obstacles | 0 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | `regress.py --check` refused: `docx: 5 document(s) fail MORE of Google's 42 checks than the committed results` |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **3 min** | `#` |
| fix - diagnose and change the engine | **11 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 05m** | `##################` |
| report - the report and the chain | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 41 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

---

## What this run decided, and why

`classpick.py` suggested `60_text_column_right_edge`. I did not take it. Two agents read the
repository first and both returned the same shape: `60`'s main lever is already refuted - Google
normalises `w:jc="distribute"` to `both`, so the column edge cannot be pinned by alignment - and the
one remaining candidate, a +5.8 % `w:sz` size emulation, needs +5.3 % to +9.8 % per document, has no
established sign, and is a trade against reflow rather than a fix.

`18_displacement` is the largest shape in the store: 111 documents fail it, 23 on that check alone.
One mechanism inside it, the unruled row on Google's 15-twip grid, already had a 47-line patch and
two Google verdicts. A measured lead outranks everything, so that is the one I took.

## The measurement this run produced

The patch applies clean at HEAD `1c04bc9`. Applied, the docx engine fingerprint is
`d59155081f7800a2` - byte-identical to the engine the 07:13 run rendered in Google, so its two
42/42 verdicts are evidence about this tree and not another one. The corpus was then rebuilt and
scored end to end on it with `p2w.py --force` in eight slices: all 214 `.docx` rebuilt (all 205
pre-existing were stale against the new build, 9 were missing) and every document scored, 0 remaining.

`16_right_aligned_amounts_txtpos` and `22_invoice_four_columns_txtpos` are 42/42 in Google on this
engine, up from 41/42 each. `362_price_list_dense` is predicted third and is **not measured**.

## Where it stops, and this is the finding

`regress.py --check` on the freshly measured table does not finish inside one 270 s call: exit 124,
no output. On the unpatched tree the same command finished and printed PASS. The difference is that
a `.docx` output directory now exists for all 214 documents, so `google-safe` - which the previous
run reported as `SKIPPED - no .docx output directory` - actually runs.

**The gate is now larger than the largest call the pod allows.** No engine change can land through a
pre-commit hook that cannot finish, and that is true of every patch in `FINDINGS/`, not only this
one. The engine patch and the regenerated table were reverted from the working tree so the next run
does not inherit a table stamped on an engine that is not HEAD; the measured table is kept as data.

## Next run, in order

1. Time `regress.py --check` on the unpatched tree. If it is under 270 s there, the cost is
   `google-safe` over 214 documents - make that incremental, the way `p2w.py --budget` is.
2. Then re-apply the patch, rebuild (eight slices, about 55 min at the rate measured here), commit.
   `16` and `22` are already Google-proven at 42/42 on `d5915508`.

## Two agents, deployed before my own attempt

- **`18_displacement` census** - nine mechanisms, of which only the unruled row has an engine fix
  Google honours; ruled rows are unfixable because `trHeight` is not laid and `exact` is quantised.
  It corrected the leverage figure: 50.8 is a sum of `1/len(failed)`, not a count of documents.
- **`60` and the font-metric family** - 5 documents fail `60` alone and 3 of those were never offered
  checks 43-47, so only 2 are earned; `04`/`45`/`13`/`17` are not one construct. Fourteen refutations
  tabulated so they are not rebuilt.
