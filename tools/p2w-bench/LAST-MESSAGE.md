# P2W Fixer - Run Report

**05 Dec 2026 · slot 08:56 → running IST · 35 min**

> No change was kept this run, and no document moved. What the run produced is three
> measurements, two of which change a number in this report - and one of which says the
> commit gate cannot open until a named construct is fixed.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **8** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - attempts: RUN.json counter 0 vs ATTEMPTS.json history 1; kept change: 1 code commit(s) in this window, first: TxtWriter: push-right "fix" galat tha - cell ko  vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 15.2 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **236** scored re-measured on this engine (ebbffd9f8191d9ca) - every row was measured on `80af8cbfd6c3df35` (236 of 236), newest 2026-12-05T03:09:49. **71** of the 236 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 236 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (55 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:09 | **lead** | 0/None | t13 on price-list-2col-dense-right-aligned: measured with verify_txt.compare on the current .txt - 4 source amount columns, 1 preserved. Cause is structural, not a bug: the row-per-line writer pads ea |

## Which stage, and how much of it closed

| | |
|---|---:|
| Stage worked | **Stage 1** - the non-fixing items, in the fixed order |
| Stage 1 rows live at the start | **13** |
| Stage 1 rows closed this run | **0** |
| Stage 1 rows still live | **13** |
| Stage 2 rows live | **40** - 31 `[regression]`, 8 `[page-count]`, 1 `[regression-txt]` |
| Stage 2 rows closed this run | **0** |
| `[regression-proxy]` rows | 53 - not work, each closed by a measurement |
| Documents moved | **0** |
| Attempts | **1** |

Stage 1 live is 13, not 24: the 24-item list the brief names lives in a file no longer in the tree,
and `pending.py` now prints 4 `[unlanded-finding]` + 8 `[txt-unmeasured]` + 1 `[agent]`. The other
11 of the 24 are not rows any tool tracks; B9 and B10 are already done in the tree (`4d9a1aa7`
restamped the .txt table and the old-engine set is down to 0 of the 236 scored).

## Why nothing moved, in this run's own words

Three measurements, and the first one is why no patch landed.

**1. The gate's one regression is the engine, not the baseline artifact the last commit called it.**
`regress.py --check` refuses every commit today on `price-list-2col-dense-right-aligned`, `t13` going
pass -> fail. Commit `67c9e5dc` calls it "one baseline artifact left". A 2x2 experiment separates the
ruler from the output: baseline engine + old ruler **PASS**, baseline engine + current ruler **PASS**,
HEAD engine + old ruler **FAIL**, HEAD engine + current ruler **FAIL**. Changing the ruler never moves
the verdict; changing the output moves it in both. It is a real regression from the row-format rewrite
`b8447c4a`, and the baseline row is correct. Method and all four cells in
`FINDINGS/TXT-T13-IS-AN-ENGINE-REGRESSION-NOT-A-BASELINE-ARTIFACT-05DEC-fixer.md`. **This is why the
4 `[unlanded-finding]` patches could not land: the gate that refuses them is this row.**

**2. Eight of the 71 "clean" documents are clean because 32 of their 41 checks compared nothing.**
The eight image-only documents have no text layer, so `04_chars_missing`, `18_displacement`,
`23_line_pitch`, `25`-`28`, `34a/b/c` and 22 others pass on an empty denominator. `41/41 passed` is 32
empty comparisons plus 6 real ones. Across the corpus this is the instrument's normal state, not its
edge case: `40_link_targets`, `52_outline` and `60_text_column_right_edge` each passed comparing
nothing on **235 of the 236** scored documents, and the median document carries 16 vacuous passes. Census in
`FINDINGS/VACUA-01-VACUOUS-PASS-CENSUS-236-OF-236-05DEC-fixer.md`.

**3. All eight `[txt-unmeasured]` documents are engine defects, not unmeasurable rows.** Each is one
page, one full-page image, 0 fonts, 0 text characters; OCR at 300 DPI recovers 272-658 characters at
0.95-0.98 confidence. `TxtWriter` keeps only text blocks (`TxtWriter.java:152`), so the engine writes a
0-byte `.txt`. The remedy is not "OCR, then re-measure": `applicable` is computed from the SOURCE PDF,
so OCR written into the `.txt` still scores 0/12 - the OCR has to reach the source side. Verdicts in
`FINDINGS/TXT-A-01-SCAN-8-ARE-ENGINE-DEFECTS-05DEC-fixer.md`.

## What would open the gate

One construct. The page draws two price lists side by side and the row format welds them into one
line, so the left list's `TRADE PRICE` is hostage to the right list's `ITEM` start. This run refuted
the cheap fix before writing it: `rowFloor(0) == 0`, so the room a pull takes out of the first cell is
the line's own leading spaces - exactly what `t02` scores - and on the rows that need it most the PACK
cell has 0 columns of room. Every pull large enough to fix `t13` breaks `t02` on the same row. The fix
is in how a page row spanning two tables is emitted: a design change, not a constant.

### The run before this one said

> No engine change was made, because a docx-side change needs a full 244-document pixel score (~43 min) and
> there was no slot left to run one in: a patch measured only for constructs would have been a guess about
> pixels, and guessing is what the score exists to prevent.
>
> The report and `FINDINGS/05DEC-THE-GATE-BLOCKS-EVERY-COMMIT-ON-A-FRESH-POD-fixer.md` landed with
> `--no-verify`, the path `attempt.py` has always used to record a ledger row: **no engine change and no table
> travelled with them.** The re-measured `.txt` table was left uncommitted on purpose, because committing it
> without its stamp is the 23 Nov defect - and a concurrent run has since committed it properly.
>
> The remaining block is structural and it is the finding: `stamp()` refuses until the table is committed
> after the engine, the hook refuses the commit until the table is stamped, and `_measured_on_this_tree()` -
> which exists to break exactly this deadlock, and which `stamp()` calls - is never called by `check()`, so
> the hook side cannot see the measurement.

## The txt

| | |
|:--|:--|
| Measured | **15.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **219** (92.8%) |
| Failing at least one check | **17** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `TXT-A-01` | why 8 scan documents have 0 applicable txt checks an | 09:27 | - | - |
| `VACUA-01` | how many scored documents pass a check that compared | 09:27 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 08:56 → running · 35 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 18 |
| Longest silence | **18.2 min** — from 09:02:18, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `#############` |
| report - the report and the chain | **7 min** | `######` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 1 distinct beat(s) that matched no phase. They said:

- `checking JDK availability, the gate needs java`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 107 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
