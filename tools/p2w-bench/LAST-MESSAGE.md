# P2W Fixer - 29 Dec 2026

slot 17:57 -> running IST

**Stage: C (new document fixing).** Google refused **0 of 244**, LibreOffice refused **0 of 244**,
Stage B snapshot **CLEAR** (68 frozen, 0 still open).

**Google clean 36 of 244. LibreOffice clean 77 of 244.** Google is the number that counts.
`.txt` 242 of 244 (2 documents fail `t01_word_accuracy`).

**No patch landed this run.** Two attempts, both built, converted and measured on both renderers,
both reverted. Engine `3fd8de454c1d069e` unchanged; corpus 244/244 warm on it; `regress.py --check`
PASS; txt gate PASS.

1. **Attempt 61 - the Arial auto line box in TABLE CELLS.** The arm attempt 60 landed reaches flow
   paragraphs only: both cell call sites of `DocxWriter.spacing()` pass `autoCellBoxes()`
   (LINE_MODE 2, off) and never `arialAutoFace()`. New gate `arialAutoCell(face,size)` (one-sheet,
   Arial family, any size - the cell population is 6-8 pt, below the flow arm's 9.5 pt floor).
   Engine `0c308fdf91228329`, 41 of 244 `word/document.xml` moved. **Google: 0 gained, 0 clean,
   1 LOST** (`600_reviewed_invoice_with_annotations` gained `59_shape_anchor`); LibreOffice 1 lost,
   2 gained. Displacement magnitude DID fall (purchase-order med_dy 9.6 -> 3.1, worst 105.4 -> 14.3,
   n_out 99 -> 75) but nothing passed. **Reverted.**
2. **Attempt 62 - the w:sz border-width probe** (byte arm on `341_shipping_manifest`, `w:sz` 3 -> 6
   and 3 -> 1). sz=1, sz=3 and sz=6 lay IDENTICALLY: med_dy 20.8, worst 328.3, n_out 274, 46/47.
   **Refuted** - Google's 0.75 pt per-ruled-row charge does not depend on the rule width. Record
   restored to HEAD after the probe.

## Sub-agents: 2 of 2 deployed

1. `18_dA-02` - census of the 48 solo-18 documents: 46 of 48 carry cell paragraphs with an exact
   hairline line box (the attempt-61 mechanism); 46 carry page-anchored shapes. Its own sandbox had
   no corpus, so the census was re-run here and the numbers are in the finding.
2. `18_dB-02` - what the record has already tried on the ruled-row sub-class, and what is untried.
   Returned the attempt table (attempts 44-48 and the Nov-Dec arms) and named `w:sz` as the one
   untried variable - which attempt 62 then refuted - and the 29 Nov net-of-rule-and-fill construct
   as the only ruled-row arm with measured Google wins still unlanded.

## What remains

Google clean 36 of 244 against 243; 48 documents are one check from clean and 45 of them fail only
`18_displacement`. Next lever from the record: widen the 29 Nov net-of-rule-and-fill gate
(`pitchBinds && rowParts == 1 && !t.hasParas()` left 4 of 9 probed documents unengaged; the other 20
need a fill per paragraph, not per cell).

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **36** |
| **Clean - every check offered, derived by truthnow.py** | **36** of 244 |
| Engine the count describes | 3fd8de454c1d069e |
| Age of that measurement | 152 min |
| Clean across **all** engines | **36** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **48** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9880** of 10639 (92.9%) on 244 documents |
| Check-instances still failing | **759** |
| Kept attempts vs documents clean | **53** classes with a kept attempt, **36** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **36** of those 36 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (50 h ago) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **34** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.48%** — mean 6.71 → 14.67 |
| Regressions | **144** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **36** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:31 | **reverted** | 0/48 | attempt 61 (29 Dec, this run): THE ARIAL AUTO-BOX ARM IN TABLE CELLS - the two cell call sites of DocxWriter.spacing() pass autoCellBoxes() (LINE_MODE==2, off) and never arialAutoFace, so the arm attempt 60 landed for flow paragraphs never reached a table cell. New gate arialAutoCell(face,size): doc |
| 18:38 | **reverted** | 0/48 | attempt 62 (29 Dec, this run): THE w:sz BORDER-WIDTH PROBE - the one variable of the ruled-row construct never varied in Google (sub-agent 2 this run, from 25DEC-THE-BELOW-BUCKET-IS-REAL... and row-pitch-constructs-23DEC). Byte arm on the HEAD 341_shipping_manifest.docx (25 rows, trHeight 260 tw, tb |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
> A document DID move this run: Google clean 33 -> 36 of 244.
>
> Attempt 60 took attempt 56's Arial auto-box construct unchanged and changed only its SCOPE.
> Attempts 56-59 built the construct and were reverted on the LibreOffice pixel ratchet; read
> together they prove the lift that clears Google (Google is ~2.5 pt low at HEAD) IS the lift
> that costs LibreOffice (LO puts the first baseline of a 240-auto box at 0.936 em, Google at
> 0.905 em), so no w:spacing attribute separates the two readers. What was wrong was the scope:
> gated on boxExactDocOk alone the arm reached 7 anchor-free documents, and four of them (412,
> 416, 417, 602) pay LibreOffice pixels for no Google gain at all. Scoped to docSourcePages == 1
> - the one-sheet scope widgetAuto() already uses - the blast radius is 3 of 244 word/document.xml
> (410, 413, 414) and all three become 42/42 CLEAN in Google. LO share@5 rose on two of them
> (413 0.38->0.78, 414 0.00->0.06; 410 0.00->0.00), justified in DEBT-JUSTIFIED.json and frozen
> because Google gained on the same document (OWNERSHIP 4t).
>
> What the run could not fix, and wrote down instead: regress.py's "a LibreOffice regression is
> ALLOWED when Google improved on the same document" branch is DEAD for any document whose
> word/document.xml moved - google_failed_committed() puts the row in HEAD_STALE (line 1018) and
> the loop at 1618 pops it out of g_before, so the allowance test at 1758 refuses it before the
> comparison at 1760 is reached. Two sub-agents confirmed it from the code and from history: the
> branch has never fired since HEAD_STALE landed (20 Dec), and OWNERSHIP 4t (23 Dec) cites line
> numbers that are not the branch's. That is a real defect in the gate and it is the next run's
> Stage D work, not something to patch in the same commit as an engine change.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-29 18:01** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-02` | census of the 48 solo-18 docs: is the cell line box  | 18:39 | - | - |
| `18_dB-02` | what has been tried on the ruled-row sub-class and w | 18:39 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 17:57 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 76 |
| Longest silence | **24.5 min** — from 18:06:56, after `Stage C open; inspecting 18_displacement scope and the 48 solo docs` |
| Silences over 2 min | 3 |
| Time with no tool call | **32 min of 43 = 76%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **12 min** | `######` |
| fix - diagnose and change the engine | **30 min** | `###############` |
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

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 120 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 120 item(s) you can close - run pending.py and take them in its order before the class below. Stage C open: Google clean 36 of 244, LibreOffice 77, refused 0/0 both, snapshot CLEAR. 29 Dec attempt 60 LANDED the ARIAL AUTO-BOX arm scoped to a ONE-SHEET anchor-free document (docSourcePages==1 in DocxWriter.arialAutoFace): 3 of 244 word/document.xml moved (410, 413, 414), all three 42/42 CLEAN in Google, Google clean 33 -> 36. LO share@5 rose on 413 0.38->0.78 and 414 0.00->0.06, justified in DEBT-JUSTIFIED.json and frozen; LO clean 77 unchanged. Engine 3fd8de454c1d069e. DO NOT re-run the Arial auto-box family unscoped: the multi-page anchor-free docs 412/416/417/602 pay LO pixels for no Google gain (417 and 602 gain no check at all). NEXT STAGE D DEFECT, proven by two sub-agents: regress.py's 'a LibreOffice regression is ALLOWED when Google improved on the same document' branch is DEAD for any document whose word/document.xml moved - HEAD_STALE (regress.py:1018) pops the row out of g_before at :1618 so the allowance test at :1758 never reaches the comparison at :1760; it has never fired since 20 Dec, and OWNERSHIP 4t cites the wrong line numbers. Fixing that is the highest-value pipeline work in this slot. The .txt half is 242 of 244 (2 t01_word_accuracy).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
