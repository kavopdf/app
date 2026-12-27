# P2W Fixer — Run Report

**28 Dec 2026 · slot 04:22 → running IST**

## Stage, and the two refusal counts that decide it

**STAGE B** — the gate is the frozen snapshot. Refusals: **Google refused 0 of 244, LibreOffice refused 0 of 244** (`gverify.py --report`), so Stage A is clear. `snapshot.py` reads **2 of 68 frozen rows still open**: `defect-group-big:field` (ledger 6 of 10) and `defect-group-big:font` (ledger 9 of 10 after this run). `classpick.py` answers `PENDING FIRST`. Stage C is not open.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **30** of 244 |
| **Documents clean in LibreOffice** | **75** of 244 |
| Refused (page count), both renderers | **0** google / **0** libreoffice |

## What this run measured

One attempt: `defect-group-big:font` **attempt 9 of 10** — the floating table (`w:tblpPr`) **with both narrowings** the 21 Dec finding named (widen the cell to the character-count estimate; convert only where the box ends above the 0.90 foot band), reached from `anchorBox` with the upright / not-in-a-cell / one-per-page gate. `anchorTable()` was written from the finding (it was never committed on 21 Dec).

* Built engine `5f9792da8c20cae5`; corpus 244/244 converted; **31 of 244** `word/document.xml` moved; **25** floating tables written.
* LibreOffice `share@5` on all 31 moved documents (`p2w.measure_doc`, before = `RANKING.csv`): **WORSE 5, BETTER 0, SAME 26**. Worse: `20_numbered_list_separate_column_txtpos` 0.02 -> 3.75, `69_two_col_legal_numbered_clauses` 17.71 -> 20.96, `eq-inline-01` 33.09 -> 33.97, `policy-2col-spanning-section-heading` 6.38 -> 6.84, `eq-matrix-05` 33.40 -> 33.48. No page added.
* The widening did not change the outcome: `20_numbered_list`'s table is 486 pt wide (`tblW 9728`) and still lands at exactly the 21 Dec number (0.02 -> 3.75) — the drift is the floating table as a body block, not a wrapped line.
* **Reverted** under the no-document-worse rule: engine back to `04d72245eaacb503`, corpus reconverted 244/244, `regress.py --check` **PASS**, Google clean 30 of 244, LO 75, refused 0/0.

Second finding (record correction, no engine change): the `28DEC-FIELD-FLOOR-GUARD-VARIANT` lead is **self-contradictory and withdrawn** — it reports the same `word/document.xml` hashes as attempt 4 (`62385b2d` / `8fde38c6`) with LO share@5 0.00/0.32 where attempt 4 measured 1.86/0.84 for those bytes; and the 15 Dec census has zero floored paragraphs on either one-sheet form. So the guard pays no debt and the widened form is a 1-document arm on the document attempt 6 already lost `25_invisible_text` on.

## Patches in hand, rows closed

* Patches landed this run: **0**. Patch in hand: none (the one arm measured was reverted).
* Rows closed: **0**. Snapshot still owes `defect-group-big:field` (6/10) and `defect-group-big:font` (9/10, one attempt left).
* What remains: font has **1 attempt** left (the only formally untried remnant is drawn-size + page re-fit on the two Account forms); field has 4, with no untried lever recorded.

## Sub-agents

Two deployed, both read-only audits, both returned within this turn:
1. **Field audit** — is the floor-guard widget scope widened to every widget-carrying document a defensible next arm? Answer: **no** — 601 and checkbox have zero floored paragraphs (the guard is a no-op there), the guard finding contradicts attempt 4's measurement of the same bytes, and the blast radius is 1 of 244 (`Account_Opening_Form_Fillable_filled`), the document attempt 6 already lost a Google check on.
2. **Font audit** — is any defensible arm left for attempts 9 and 10? Answer: **yes, one** — the `w:tblpPr` narrowing scoped to the upright renderer-fault documents (ceiling 10_font_sizes 9 -> 6 failures on `69_two_col_legal_numbered_clauses`, `policy-2col-spanning-section-heading`, `magazine-2col-pullquote-spanning`). That is the arm this run measured and refuted.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-28 02:12** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Timing

| | |
|:--|:--|
| Slot window | 04:22 → 04:47 · 24 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 41 |
| Longest silence | **10.4 min** — from 04:29:19, after `Stage B: font row attempt 9 (tblpPr narrowing) - reading the anchor pa` |
| Silences over 2 min | 2 |
| Time with no tool call | **15 min of 24 = 62%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `##########` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 308 min, found dead, no beat`
- `post-attempt: ledger record repair for font attempt 1`
- `fixer released (forced)`


## Ledger record repair (Stage D, no engine change)

`ATTEMPTS.json` -> `defect-group-big:font`: attempt 1 (23 Dec) carried an **empty `reason`** and the row's `outcomes` list held 6 entries for 9 attempts (`round.py` reads `outcomes[-1]`, so a stale list can read the wrong last outcome). Backfilled attempt 1's reason from `FINDINGS/23DEC-THE-CHEAPEST-LANDABLE-FONT-PATCH-REFUSES-TWO-DOCUMENTS-MEASURED-23DEC-fixer.md` and rebuilt `outcomes` one-per-attempt from the history (9 entries, last = `reverted`). `selfcheck.py`: 221 tools, 0 broken.

## Progress

| Check-instances passing | **9861** of 10639 (92.7%) on 244 documents |
| Check-instances still failing | **778** |
| Kept attempts vs documents clean | **47** classes with a kept attempt, **2** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 2 were scored on the check code in the tree (sha1:7f52ee3e2); the other -28 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 2 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.08%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## How long the run took

Claimed 04:22 IST, reported ~05:50 IST — about **120 minutes**: one engine attempt (build, 244/244 corpus conversion, 31-document measurement, revert and reconvert), two sub-agent audits, two findings committed.
