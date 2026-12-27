# P2W Fixer - Run Report

**27 Dec 2026 · slot 14:19 → running IST · 1h 33m**


## Stage, and the arm this run carried

**STAGE B — the frozen snapshot.** Google refused **0** of 244 and LibreOffice refused **0** of 244 on
the page count, so Stage A is clear. The gate is GATE-SNAPSHOT.json, and it still names **3** frozen
rows open: `defect-group-big:column`, `defect-group-big:field`, `defect-group-big:font`.
`classpick.py` answers `PENDING FIRST`, so Stage C stays shut and no new document class was taken.

**The row this run took: `defect-group-big:font`, attempt 5 of 10 — REVERTED. Patches in hand 0,
landed 0, rows closed 0.**

`DocxWriter.halfPointsDown` floors `sizePt * 2` to an int. A page that sets its heading with
`/VTXKUP 21.333008 Tf` under a `0.75 0 0 0.75 0 0 cm` leaves the engine holding **15.999756 pt** while
the page drew **16.0**; `floor(2 * 15.999756)` reads w:sz 31 = 15.5 pt. Prakashan_Print_Fidelity_Handbook
therefore carried 15.5 / 18.5 / 28.5 where the page draws 16 / 19 / 29, and failed `10_font_sizes`.

The change was one expression — `Math.floor(sizePt * 2f + 1e-3f)`, an epsilon that absorbs float error
only (the nearest genuinely off-grid size in the corpus is 0.0020 pt away, and 5.8 still floors to 5.5).
Blast radius measured, not assumed: **1 of 244** `word/document.xml` moved, Prakashan, six sizes.

* **Google (primary), measured:** release `p2w-fontsnap-27dec`, suffix `fontsnap27`, engine
  `60889c00b1e49852`, 1 of 1 scored — Prakashan **29/47 -> 30/47**, it GAINED `10_font_sizes`,
  0 lost, `10_font_sizes` failures in Google 9 -> 8 of 244. LibreOffice unchanged at 31/47, 0 lost.
* **The gate refused it.** `regress.py --check`, full corpus, reads **1 REGRESSION**:
  `Prakashan_Print_Fidelity_Handbook 68.16 -> 68.73 share@5 up`. Making the glyphs the size the page
  drew makes them wider at the same origin. There is no override, and a check gained is not worth a
  document getting worse — so the change is reverted, the engine is back at `dc5072e4a11656a6`, the
  corpus is reconverted 244 of 244, and the Prakashan Google and LibreOffice store records are restored
  to the HEAD records, which are the true measurement of these bytes.

**The measurement lag this run also closed.** Re-measuring the pixel table after the revert showed
four other rows moving that no change in this commit caused: `40_devanagari_shaping_font` 55.64 ->
55.69 (DEEPENED), `76_devanagari_table` and `script-devanagari-heavy-08` and `script-gujarati-04`
better. Those are the per-span table-cell `w:sz` change landed at 09:49 today whose `.docx` bytes moved
5 documents and which was landed **without the pixel table being re-measured** — the last RANKING.csv
commit names engine a2bf1e37da63c69e. The table is now measured 243 of 243 on `dc5072e4a11656a6`;
`40_devanagari_shaping_font 55.64 -> 55.69` is named in DEBT-JUSTIFIED.json with its reason (it came
with Google 43/47 -> 45/47 and LibreOffice 42/47 -> 45/47) and the level is frozen at 55.69.
`regress.py --check` PASS, txt gate PASS.

**The two sub-agents, and what each found.** Both were read-only.

* `fontA-01` — *is the near-half-point glyph size truncated by halfPointsDown, and what is the blast
  radius of an epsilon snap?* It traced `PdfToWord.java:2337-2344` (Tf operand x CTM scale), quoted
  `halfPointsDown` at `DocxWriter.java:11313`, censused every corpus PDF, and proved only Prakashan
  moves (six sizes, each to the size the page draws) — the estimate that made the attempt safe to build.
* `coluB-02` — *is the 22-document "over leg" of `60_text_column_right_edge` a true overrun or a short
  source text layer?* It measured three of the 22 line by line: `eq-display-02` is a false positive
  (the "column edge" is a heading, not the column), `600_reviewed_invoice_with_annotations` is a false
  positive (the page draws an annotation the text layer does not carry), `eq-inline-01` is a TRUE
  overrun. It names one defensible arm for the next attempt on `defect-group-big:column`: split the
  **source** side of check 60 at `max(2.0, 0.5 x span size)` instead of 2.0 pt — measured to clear 60
  on 2 documents with 0 lost, and a synthetic overrun still fires. That is the next row's work.

**What remains.** 3 frozen rows open: `column` (8 of 10 attempts), `field` (3 of 10), `font` (5 of 10).
`defect-group-big:field` has no lever on record (a sub-agent read, 26 Dec). The `column` arm above is
untried. Stage C stays behind them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | dc5072e4a11656a6 |
| Age of that measurement | 198 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 115 documents |

## Progress

| Check-instances passing | **9841** of 10639 (92.5%) on 244 documents |
| Check-instances still failing | **798** |
| Kept attempts vs documents clean | **46** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:772f4b9e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 6.6 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries fontA-01, coluB-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | gate watermark: 3 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.04%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:48 | **reverted** | None/None | ATTEMPT 5/10 (27 Dec) - THE EPSILON SNAP IN halfPointsDown: floor(sizePt*2f + 1e-3f) so a size the page drew at 16.0 but the engine holds at 15.999756 (Tf 21.333008 under a 0.75 cm) writes w:sz 32, not 31. 1 of 244 word/document.xml moved (Prakashan, 6 sizes: 7.0/10.0/11.0/16.0/19.0/29.0). GOOGLE (r |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Both frozen-row attempts this run were reverted after measurement, and the row they belonged to
> (defect-group-big:table) is now SKIPPED at its 10-attempt limit. The reason nothing became clean
> is structural, not a mistake in the arm.
>
> Attempt 9 assumed the ruled 4x10 slab table on 326_itr_computation was being dropped by the
> keepTables containment loop. It was not: TableDump shows the ruled table is never built for that
> region, and the change moved five unrelated Indic documents and left 63_table_rows at 6 of 244.
>
> Attempt 10 used the sub-agent's trace and hit the real line (PdfToWord.java:9087, the word-cut
> guard). The adjacency-gated join does exactly what it promises: the docx table goes 4x7 -> 4x10,
> the three straddling rows are joined correctly, and 63_table_rows passes. But the three ruled rows
> it restores push the sheet down, so Google drops 43_within_10pt_x and 47_margins: 45/47 -> 44/47.
> The check that counts rows and the checks that measure position pull in opposite directions on
> this document, and "no document gets worse" decides between them.
>
> What that leaves: 63_table_rows still fails on 5 of 244; the three remaining frozen rows (column
> 8/10, field 3/10, font 4/10) have no untried lever on record; and Stage C stays shut behind them.
> The one pipeline defect this run did find - the gate reading a stale partial pod build as
> evidence - is fixed and tested.
>
>
>
>
>
>
> Accounts share 4% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-27 09:20** - 6.6 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `fontA-01` | is the near-half-point glyph size truncated by halfP | 15:51 | - | - |
| `coluB-02` | is the 22-document over leg of 60_text_column_right_ | 15:51 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 14:19 → running · 1h 33m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 146 |
| Longest silence | **16.2 min** — from 14:33:07, after `heartbeat from a run that does not hold fixer: gverify: stage fix, not` |
| Silences over 2 min | 4 |
| Time with no tool call | **52 min of 92 = 57%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 25m** | `#####################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 132. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 132 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
