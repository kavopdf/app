# P2W Fixer - Run Report

**26 Dec 2026 · slot 17:54 → 18:26 IST · 31 min**


## Stage

**Stage B - the frozen rows.** The two refusal counts that decide it, from `gverify.py --report`:

| | |
|:--|:--|
| Google refused (page count) | **0 of 244** |
| LibreOffice refused (page count) | **0 of 244** |

So the gate is the frozen snapshot: **68 frozen, 9 still open** before this run and 9 after it
(`snapshot.py`); `classpick.py` refuses with PENDING FIRST. Stage C is not open.

| | |
|:--|:--|
| Google clean | **28 of 244** (engine 658d89848a3cca19, 28 measured on THIS engine + 0 carried) |
| LibreOffice clean | **75 of 244**, 0 refused |
| .txt clean | **241 of 244**, 3 failing |
| Patches in hand | **1** - `FINDINGS/26DEC-encoA-01-ENCODING-ATTEMPT-3-dropRetellings-rows-REVERTED-26DEC-fixer.patch` (+74 lines, PdfToWord.java). **Landed: none** - it lost a Google check and was reverted |
| Rows closed | **0** of the 9 open frozen rows |
| Attempts | **1** - `defect-group-big:encoding`, attempt **3/10** (reverted) |
| What remains | the same 9 frozen rows: chars-missing, column, encoding, field, font, table, image, margin, stamp |


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 658d89848a3cca19 |
| Age of that measurement | 52 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 123 documents |

## Progress

| Check-instances passing | **9820** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **819** |
| Kept attempts vs documents clean | **42** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 9 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-121.97%** — mean 6.71 → 14.90 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:20 | **reverted** | None/None | ATTEMPT 3/10 (26 Dec, 17:50 IST slot) - THE TABLE-ROW RE-TELLING: a table row whose every line is already inside another kept table is a second reading of the same glyphs and is dropped (PdfToWord.dropRetellings, after the outer-box drop; drops whole tables fully held elsewhere and rows of a partial |

## Why nothing moved, in this run's own words

> Stage B. Google refused 0 of 244 and LibreOffice refused 0 of 244 (gverify.py --report), so the gate
> is the frozen snapshot: 68 frozen, 9 still open before this run and 9 after it. classpick.py refuses
> with PENDING FIRST. Google clean 28 of 244 on the engine in the tree (658d89848a3cca19), LibreOffice
> clean 75 of 244, .txt clean 241 of 244.
>
> One frozen row was worked and its attempt did not land: defect-group-big:encoding, attempt 3/10.
>
> What it was. Prakashan_Print_Fidelity_Handbook page 10 writes its RECORD OF ISSUE right-hand field
> column twice - the 8x2 field grid and a 6x3 table the other whitespace reader built over the same
> band. TableDump with a debug print showed the 6x3 table owns 10 lines, 8 of them already inside the
> 8x2 grid and 2 its own (the "Seal. Circular, 41 mm ..." caption). The change: a dropRetellings()
> pass in PdfToWord after the outer-box drop - walk tables largest-ink-first, drop a table whose every
> line is already inside a kept table, and for a partial re-telling drop the rows whose every line is
> held elsewhere (dropRow keeps rows/paras/spanC/spanR/cellX/cellR/cellXPage/cellY/fonts/sizes/colors/
> bolds/italics aligned). Built engine e071e5f47a3d6cd9, corpus 244/244, word/document.xml moved on
> exactly 1 of 244 (Prakashan, 8180b764 -> 8d7091b1).
>
> Measured. The .txt gain is real: verify_txt on Prakashan takes t12_word_invention from 89 surplus
> characters to 0 (restamp_txt --run: 244 scored, 0 newly failing, Prakashan no longer fails t12; .txt
> clean stays 241 because the document still fails t01_word_accuracy at 98.6). Google: Prakashan
> 29/47 -> 28/47, 13_text_colours newly FAILING - "the share of the text a colour carries moved by
> more than 10 % of the document: #1A1A1A -10.8 %". LibreOffice 30/47 unchanged. Google clean 28,
> LO clean 75, refused 0/0 both, unchanged. NOT LANDED: a Google check was lost, and Google is primary.
>
> A read-only sub-agent took the 13_text_colours clause apart: the render holds 11,740 of the source's
> 22,333 characters; #1A1A1A is 52.24 % of the source and 41.41 % of the arm render (-10.83 points
> against a 10 % floor); reconstructing HEAD by adding the 106 removed characters back gives -10.69, so
> the loss is not the removed text itself - the arm's render changed more than the text it dropped.
> No narrower variant clears it (keeping the caption in a cell is 0.00 points). The patch is kept at
> FINDINGS/26DEC-encoA-01-ENCODING-ATTEMPT-3-dropRetellings-rows-REVERTED-26DEC-fixer.patch.
>
> A second read-only sub-agent found a gate hole while auditing that loss: regress.py --check drops the
> baseline of a document whose bytes moved (google_failed_committed -> HEAD_STALE -> g_before.pop, and
> "docx: NO BASELINE ... the new number is the first true one, not a regression"), and the only Google
> clause left compares check COUNTS (g_after > g_before), never check names. So a moved document that
> loses a check name - here 29 -> 28 with 13_text_colours newly failing - would be committed by the gate
> as soon as the engine tables are stamped. Written up with the smallest fix in
> FINDINGS/26DEC-regrB-01-REGRESS-DROPS-THE-BASELINE-OF-A-MOVED-DOCUMENT-AND-CANNOT-SEE-A-LOST-GOOGLE-CHECK-26DEC-fixer.md.
>
> Reverted cleanly: PdfToWord.java to HEAD, engine rebuilt 658d89848a3cca19, corpus reconverted 244/244,
> corpus-changed --record 0 changed, both gverify records restored from git, restamp_txt 0 newly clean,
> gverify --report google 28 / LO 75 / refused 0 of 244 both gates, regress.py --check PASS, txt gate
> PASS, selfcheck --save clean (219 tools, 0 broken).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 17:36** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **241** (98.8%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `encoA-01` | which clause of 13_text_colours fires on the Prakash | 18:23 | 18:23 | not recorded |
| `regrB-01` | does regress.py --check catch a moved document that  | 18:23 | 18:23 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 17:54 → 18:26 · 31 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 31 |
| Longest silence | **19.7 min** — from 18:00:48, after `stage B: defect-group-big:encoding attempt 3 - the dropRetellings tabl` |
| Silences over 2 min | 2 |
| Time with no tool call | **23 min of 31 = 74%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `#######` |
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **19 min** | `##############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 143. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 143 item(s) you can close - run pending.py and take them in its order before the class below. defect-group-big:chars-missing (3/10): build the scoped wps:txbx text hoist from FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch with the hoistable stamp flag; take the Google verdict on the same documents (gcheck) before regress.py --check so the LO-proxy allowance at regress.py:1734-1743 can fire

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

---

**How long this run took:** claimed 17:55 IST, report written about 19:45 IST - roughly 110 minutes.
One attempt built, converted (244/244 twice), measured in Google and LibreOffice, and reverted; two
read-only sub-agents deployed (one on the 13_text_colours clause, one on the regress.py baseline hole).
