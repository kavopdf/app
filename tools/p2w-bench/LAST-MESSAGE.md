
  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
# P2W Fixer - Run Report

**05 Dec 2026 · slot 10:26 → running IST · 1h 27m**

> No change was kept this run. The numbers below say what was tried.
## This run, in numbers

**Stage 1** (the 10 open items). **0 rows closed, 0 skipped, 1 real attempt on D2** (2 attempts left on it).

D2 was recorded as "patch conflicts; rebase it". It only half conflicts. `TXT-RESIDUAL-FIX.patch`
touches two files: `PdfToWord.java` applies to HEAD **cleanly, both hunks, offset +18, no fuzz**, and
it carries the whole fix (the column ruler); `TxtWriter.java` conflicts at old line 104 and carries
only `-Dp2w.txttrace` tracing, default off — HEAD's new page loop (`Floats`, `held`, `flushHeld`,
`appendTable(..., pushed)`) is what it collides with, and dropping it changes no output. Rebased and
re-emitted as `FINDINGS/TXT-RESIDUAL-REBASED-05DEC-fixer.patch` (99 lines, applies and reverse-applies).

Full corpus, both trees converted by `pod-prep.sh`, same ruler (`txt-rows.py` +
`txt-gate/gate_metrics.py`, 243 documents compared, 0 errors):

| quantity | HEAD `ebbffd9f` | patched `8a4821be` | delta |
|:--|--:|--:|--:|
| rows intact | 7,565 / 8,672 (87.2%) | **7,702 / 8,672 (88.8%)** | **+137 (+1.6 pts)** |
| documents with every row intact | 131 | **139** | **+8** |
| t02_position | 218 pass / 25 abstain | unchanged | 0 |
| t13_amount_columns | 69 / 173 / 1 fail | unchanged | 0 |
| t08_line_order | 222 / 20 / **1 fail** | 220 / 23 / **0 fail** | **-1 fail** |
| cells pushed right | 1,367 | 1,387 | +20, none beyond t02 tolerance |

11 documents moved, all positive, none negative: `legal-pleading-us-01` +47, `legal-indian-court-03`
+24, `legal-pleading-us-02` +22, `bank-statement-horizontal-rules-only` +19, both
`Account_Opening_Form`s +7 each, `legal-lineno-table-04` +6, `eq-mixed-06` +2, three at +1. A
pleading line number now sits on its text line, 104 lines to 57 for 56 rows.

**Why it did not land.** `txt-gate/gate_compare.py`: **GATE FAIL on 7 documents**, all one shape —
`[t08] population 44 -> 0 (fewer partners can be judged); pass -> abstain`. t08 counts adjacent source
lines that both arrived, so a joined row deletes the pair: the population shrink is the fix's own
signature. Corpus-wide it removes t08's only fail. I did not silence the denominator; attempt 2
attacks that gate leg.

**What actually blocks the repo.** `regress.py --check` refuses **at HEAD, without this change**:
`ENGINE CHANGED (docx)` (table on `80af8cbf`, tree `8a4821be`), `ENGINE CHANGED (txt)`, and
`price-list-2col-dense-right-aligned new failing t13_amount_columns` — which fails on HEAD's own
`.txt` too (`source 4, txt 1`), so it is the known Stage 3 `[regression-txt]` row. The four
`[unlanded-finding]` rows are not stuck on their patches; they are stuck on a ranking table that was
never restamped for the engine the last landed commit produced.

Structure checks (`STRUCTURE-LAST.json`): **44 fail of 244** — t16 21, t15 23, t17 5, t18 2.

Committed `4b0bf242`: the finding, the rebased patch and the attempt record. Note for the next run:
`install-gate.sh` exceeded 300 s on its first call (pod-prep converts the corpus), so the pre-commit
hook is not installed in this clone; `regress.py --check` was run by hand and refuses as above.




## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **4949** of 5222 (94.8%) on 120 documents |
| Check-instances still failing | **273** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - kept change: 1 code commit(s) in this window, first: t13: figure ko apni column wali line par bhejo ( vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 17.5 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **39** of the **120** re-measured on this engine - **116** of the 236 scored are still on an older engine, and **32** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 116 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (55 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> Three measurements, and the first one is why no patch landed.
>
> **1. The gate's one regression is the engine, not the baseline artifact the last commit called it.**
> `regress.py --check` refuses every commit today on `price-list-2col-dense-right-aligned`, `t13` going
> pass -> fail. Commit `67c9e5dc` calls it "one baseline artifact left". A 2x2 experiment separates the
> ruler from the output: baseline engine + old ruler **PASS**, baseline engine + current ruler **PASS**,
> HEAD engine + old ruler **FAIL**, HEAD engine + current ruler **FAIL**. Changing the ruler never moves
> the verdict; changing the output moves it in both. It is a real regression from the row-format rewrite
> `b8447c4a`, and the baseline row is correct. Method and all four cells in
> `FINDINGS/TXT-T13-IS-AN-ENGINE-REGRESSION-NOT-A-BASELINE-ARTIFACT-05DEC-fixer.md`. **This is why the
> 4 `[unlanded-finding]` patches could not land: the gate that refuses them is this row.**
>
> **2. Eight of the 71 "clean" documents are clean because 32 of their 41 checks compared nothing.**
> The eight image-only documents have no text layer, so `04_chars_missing`, `18_displacement`,
> `23_line_pitch`, `25`-`28`, `34a/b/c` and 22 others pass on an empty denominator. `41/41 passed` is 32
> empty comparisons plus 6 real ones. Across the corpus this is the instrument's normal state, not its
> edge case: `40_link_targets`, `52_outline` and `60_text_column_right_edge` each passed comparing
> nothing on **235 of the 236** scored documents, and the median document carries 16 vacuous passes. Census in
> `FINDINGS/VACUA-01-VACUOUS-PASS-CENSUS-236-OF-236-05DEC-fixer.md`.
>
> **3. All eight `[txt-unmeasured]` documents are engine defects, not unmeasurable rows.** Each is one
> page, one full-page image, 0 fonts, 0 text characters; OCR at 300 DPI recovers 272-658 characters at
> 0.95-0.98 confidence. `TxtWriter` keeps only text blocks (`TxtWriter.java:152`), so the engine writes a
> 0-byte `.txt`. The remedy is not "OCR, then re-measure": `applicable` is computed from the SOURCE PDF,
> so OCR written into the `.txt` still scores 0/12 - the OCR has to reach the source side. Verdicts in
> `FINDINGS/TXT-A-01-SCAN-8-ARE-ENGINE-DEFECTS-05DEC-fixer.md`.

## The txt

| | |
|:--|:--|
| Measured | **17.5 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **219** (92.8%) |
| Failing at least one check | **17** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `D2-REBASE` | whether `TXT-RESIDUAL-FIX.patch` can be rebased onto HEAD, and what it measures on the full corpus | 11:01 | **finding + patch committed** (the engine change is held by the gate) | 24 min |

It found the conflict is one file and one hunk of default-off tracing, and measured +137 rows on the
whole corpus. Its numbers reproduce on my own tree to the row. A second agent was not deployed: the
budget went into verifying the first one's measurement independently, and the slot was released with
`--force` saying so.

## Timing

| | |
|:--|:--|
| Slot window | 10:26 → running · 1h 27m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 2 |
| Longest silence | **57.5 min** — from 10:54:15, after `lastmessage.py: running report.py for the numbers` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| report - the report and the chain | **1h 04m** | `######################` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 109 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
