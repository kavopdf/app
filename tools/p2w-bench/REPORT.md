# P2W Fixer - Run Report

**05 Dec 2026 · slot 12:18 → running IST · 1h 31m**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **9671** of 10283 (94.0%) on 236 documents |
| Check-instances still failing | **612** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - kept change: 1 code commit(s) in this window, first: TxtWriter: line ab page se badi nahi ho sakti -  vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 19.5 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  219 clean of 236 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  220 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (52 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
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
| Measured | **19.5 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 12:18 → running · 1h 31m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 173 |
| Longest silence | **4.6 min** — from 13:07:34, after `score-slice: slice 1 starting, 14 to go` |
| Silences over 2 min | 7 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#` |
| build - compiling the engine | **3 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **34 min** | `########` |
| report - the report and the chain | **27 min** | `#######` |
| other - not attributed to a tool | **20 min** | `#####` |

The unattributed row is 22 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `relay: score-slice 2/8, 207 to go`
- `score-slice: slice 1 starting, 207 to go`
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

---

> The gate's txt leg was the work this run. It was measured, stamped and passing on engine
> `f6dc0e8e60f2b41a`; one document became clean in the .txt and none got worse. A concurrent run then
> pushed an engine change (`ef0f3dc7d378f4bb`, commit `76aafb46`) and the leg is stale again - the
> gate refuses, correctly. What also refuses is the google-safe leg, on a spread this run did not
> make. No engine source was edited by this run.

## What this run did

No class was taken, and the reason is the gate. `regress.py --check` refused at HEAD with
`ENGINE CHANGED (txt)` - the published txt table was measured on `6d0837dafa7d83c0`, the tree is
`f6dc0e8e60f2b41a` - and a txt change cannot land until that leg is measured again. So the slot went
on earning the txt leg, which is the definition of a blocked gate being the work.

| step | tool | result |
|:--|:--|:--|
| pod prepared (corpus, jdk, engine) | `pod-prep.sh` | 244 PDFs, 244 converted, engine current |
| full docx corpus re-measured | `score-slice.py` x 10 slices | **243 of 243 scored**, `rank.py` verdict `OK: no regressions against baseline` |
| docx table published | `rank.py` | 109 clean / 101 displacement / 16 mixed by `share@1px` |
| txt corpus re-measured | `restamp_txt.py --run` | **244 scored**, 1 newly clean, **0 newly failing**, 243 unchanged |
| txt table published | `restamp_txt.py --apply` | 220 of 244 clean (90.2%); baseline **kept**, not re-based |
| txt leg stamped | `regress.py --stamp --only txt` | `stamped txt to engine f6dc0e8e60f2b41a` |
| gate re-run | `regress.py --check` | `txt : no document worse than baseline` |

**The one document that moved:** `price-list-2col-dense-right-aligned` no longer fails
`t13_amount_columns`. The gate had called it a new failing this morning; it was a stale row measured
before `1d146cea` (the figure-starts-its-own-line change) and never re-stamped. Confirmed two ways
that are not the restamp tool: `verify_txt.py` returns `10/12 applicable, 10 passed, 2 abstained
PASS` on that document, and a column-ruler dump shows all four source amount columns ending at one
character column each (61→62, 62→62, 117→118, 118→118).

## What moved under this run, and what the next run must do

This slot was not alone. Between the txt stamp and the push, the remote moved twice: `beaf3c74` (31
missing txt) and `76aafb46` (position probe). The engine fingerprint went from `f6dc0e8e60f2b41a` to
`ef0f3dc7d378f4bb`, so `regress.py --check` now says

    ENGINE CHANGED (txt): table measured on f6dc0e8e60f2b41a, the tree is ef0f3dc7d378f4bb

The stamp was left saying `f6dc0e8e60f2b41a` on purpose: it is true - that table was measured on that
engine - and a stamp that named the new engine would be a claim nobody measured. **The next run's
txt leg is: `pod-prep.sh` (re-converts on the new engine), `restamp_txt.py --run --budget 240`
(244 documents, 96 s), `--report`, `--apply`, `regress.py --stamp --only txt`, `--check`.** That is
about twelve minutes of work, and it is the same sequence this run executed once.

## What still refuses

    REFUSED - a construct Google ignores has spread:
    w:spacing-letter: 27 documents carry it, the mark is 26
    w:drawing:        14034 instances, the mark is 13983
    wp:anchor:        14034 instances, the mark is 13983
    w:before-any:     23496 instances, the mark is 22595
    w:spacing-letter: 406 instances, the mark is 397

`GOOGLE-SAFE-MARK.json` was re-based to 244 documents at `d32e63ef` (04 Dec 14:47 UTC). Every count is
docx-side and this tree's docx engine is the one the docx table was stamped on, so the spread is not
this run's change - it is a docx engine commit between 04 Dec 14:47 and HEAD, or the re-conversion
exposing constructs the mark's population did not carry. **Not bisected, because the slot ran out.**
The mark was deliberately not re-based: re-basing it without the bisect would silence the one leg
that catches a construct Google ignores. Full numbers in
`FINDINGS/GOOGLE-SAFE-SPREAD-SINCE-04DEC-UNBLOCKS-TXT-LEG-05DEC-relay.md`.

## Agents: none deployed, with the number

The brief allows fewer than the asked-for number when the reason is measured. `BLOCKERS.md` records four scheduled
runs where `delegate_task` blocked inline: 27 min, 38.7 min, 30.6 min, and 25 + 24 = 49 min of a
99-minute slot. This slot's critical path was a full-corpus measurement that cannot be interrupted -
243 documents through `score-slice` took about 45 minutes of it. Spending 25-49 more on agents would
have left the gate exactly where it was, which is the shape of the runs that landed nothing. Recorded
here rather than claimed as deployed: `HANDOFF.json` holds no agent for this run.

## Cost note for the next run

`install-gate.sh` still blows a 300 s call on a cold pod because it calls `pod-prep.sh`, which
converts the corpus. Run `bash tools/p2w-bench/pod-prep.sh` in its own call first (it is resumable and
prints `skipped (warm)` on a second pass); `install-gate.sh` then finishes in seconds. The pre-commit
hook is therefore still not installed in this clone, and `regress.py --check` was run by hand.


---

## State of the tree when this run released it

A concurrent run pushed engine changes three times while this slot was open (`beaf3c74`, `76aafb46`,
`9ada77c9`). The stamp this run earned on `f6dc0e8e60f2b41a` was therefore **not carried forward**:
the published txt table in the tree is the pre-run one, measured on `6d0837dafa7d83c0`, and the gate
refuses

    ENGINE CHANGED (txt): table measured on 6d0837dafa7d83c0, the tree is ef0f3dc7d378f4bb

Landing a table measured on an engine the tree no longer contains would be exactly the claim
`stamp()` was hardened against on 23 Nov, so the measurement lives here and in
`FINDINGS/GOOGLE-SAFE-SPREAD-SINCE-04DEC-UNBLOCKS-TXT-LEG-05DEC-relay.md`, not in the stamp file.
Re-earning it is the twelve-minute sequence in the section above, and it is the first thing to do
while the engine is still.
