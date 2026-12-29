# P2W Fixer - Run Report

**30 Dec 2026 · slot 03:55 → running IST · 36 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **38** |
| **Clean - every check offered, derived by truthnow.py** | **38** of 244 |
| Engine the count describes | 748d29186d4dd1ee |
| Age of that measurement | 138 min |
| Clean across **all** engines | **38** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **76** on the engine in the tree, **76** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **52** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 103 documents |

## Progress

| Check-instances passing | **9909** of 10639 (93.1%) on 244 documents |
| Check-instances still failing | **730** |
| Kept attempts vs documents clean | **54** classes with a kept attempt, **38** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **38** of those 38 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 8 restamped row(s): 8 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (59 h ago) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.69%** — mean 6.71 → 14.68 |
| Regressions | **149** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **38** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:12 | **reverted** | 0/244 | attempt 67 (30 Dec): THE FACE WHITELIST OF THE BOX-EXACT CELL ARM. boxExactCellEm (DocxWriter.java:501-509) mapped only DejaVuSerif/Sans/Mono, so the 28 solo-18_displacement documents whose table-cell paragraphs carry no DejaVu run could never receive the arm. Added the six faces whose Google line b |
| 04:27 | **reverted** | 0/244 | attempt 68 (30 Dec): THE CELL ARM'S SCOPE WIDENED TO THE CHARGE MODEL'S OWN CONDITION - line < box. boxExactCellEm gated on lineTw <= 0.5*box (attempt 68's hairline scope); Google charges max(w:line, box), so HEAD drifts (box - line) on ANY cell paragraph whose w:line is below the face's box. 41 doc |

## Why nothing moved, in this run's own words

> Two real attempts on `18_displacement` this run, both measured in Google and LibreOffice, both
> reverted on the measurement.
>
> **Attempt 67 — the face whitelist of the box-exact cell arm.** `boxExactCellEm` mapped only the
> three DejaVu faces, so the 28 solo-18_displacement documents whose cell paragraphs carry no DejaVu
> run could never receive the arm. Added the six faces whose Google line box was measured 03 Dec
> (Arial/Times New Roman 1.1499, Courier New 1.1328, Georgia 1.1362, Calibri 1.2207, Helvetica
> 1.2602). 21 of 244 `word/document.xml` moved, all 21 measured: 0 clean gained, 3 gained a check
> (`59_shape_anchor`), and **`balance-sheet-and-profit-loss` LOST one** (46/47 -> 45/47,
> `23_line_pitch`); LibreOffice `23_timetable_grid_txtpos` 47/47 -> 45/47. `regress.py --check`
> REFUSED. Reverted.
>
> What it proved: the construct moves displacement the right way where the render sits low
> (purchase-order med 9.6 -> 3.1, worst 105.4 -> 14.3; 23_timetable 21.7 -> 12.4, worst 61.7 ->
> 15.1) and the wrong way where it sits high (balance-sheet -11.9 -> -17.5, bank-statement -18.6 ->
> -25.4). All 21 documents have the same shape — Arial hairline cell paragraphs at 6.5-9.0 pt — so
> there is no docx-visible predicate that separates the two populations, and the engine cannot read
> Google's sign.
>
> **Attempt 68 — the scope widened to the charge model's own condition.** Google charges
> `max(w:line, box)` for a paragraph, so HEAD drifts `(box - line)` on ANY cell paragraph whose
> `w:line` is below the face's box, not only a hairline. 41 documents carry such paragraphs (15 of
> them solo 18_displacement); the construct is unchanged, only the gate `lineTw > 0.5*box` became
> `lineTw >= box`. 35 of 244 moved, all 35 measured: 0 clean gained, 0 checks gained, 0 lost, LO
> unchanged; displacement moved 0.1-0.5 pt everywhere — below the 2.45 pt tolerance at 7 pt. Reverted
> (Google flat is not a reason to keep an arm).
>
> So the residual displacement of these table documents is not the line box: it is the documented
> `0.75 pt per ruled row` charge (`FINDINGS/GOOGLE-CHARGES-0.75PT-PER-RULED-TABLE-ROW...-20DEC`),
> which the 20 Dec finding measured as a flat charge for `w:tblBorders` membership that no
> row-height knob removes. Nothing in this run's evidence contradicts that.
>
> The one thing this run DID land is a pipeline fix (Stage D): `attempt.py` parked a class on its
> LIFETIME tally, so `18_displacement` — which landed two clean documents at attempt 65 — was
> re-parked two attempts later at 66/10 and `classpick.py` read ceiling 48 of 244 with 196 documents
> held back. `skip.py` was given the streak rule on 30 Dec 04:40; `attempt.py`, the recorder that
> actually writes `state: skipped`, still had the lifetime comparison. It now counts the streak since
> the last kept attempt too, and the class was reset (ceiling 48 -> 244).

### The run before this one said

>
>
> **Stage C is open and the class that was holding it shut is open again — but the one attempt this
> run made did not clear a document.**
>
> `18_displacement` was SKIPPED at its 10-attempt limit, holding back 196 of 244 documents and capping
> `classpick.py`'s ceiling at 48 of 244. It had been parked two minutes after attempt 65 landed two
> clean documents, because `skip.py` compares the LIFETIME tally (64) with the limit (10). This run
> reset the class (ceiling 48 -> 244) and fixed the rule: the limit now counts the streak of attempts
> since the row last landed.
>
> Attempt 66 then built the box-exact construct in the AUTO branch of `DocxWriter.spacing()`, scoped
> to a document with no anchored TEXT BOX (`w:txbxContent`) — the structural predicate that excludes
> `312_affidavit_stamp_paper`, the one document attempt 55 broke when the arm was unscoped. 37 of 244
> `word/document.xml` moved. Google measured on 4: displacement fell on all three scored documents
> (303_discharge_summary med 15.0 -> 8.2, worst 15.6 -> 9.5, n_out 37 -> 26; 302 12.6 -> 10.1; 301
> 17.6 -> 16.4) but **none became clean**, and `300_prescription_rx` became a PAGE-COUNT REFUSAL
> (1 -> 2 pages). Reverted: engine 748d29186d4dd1ee, 0 of 244 docxml moved, 38 clean / 0 refused.
>
> So nothing moved because the AUTO-branch box-exact arm lowers the displacement without removing it
> (the residual is the table cells the exact branch writes), and the same arm grows one document by a
> page — a refusal, which Stage A forbids.
>
>
>
>
>
>
>
>
>
>
> See `tools/p2w-bench/REPORT.md` for the previous run's own words.
>
> Accounts share 5% of their significant words - a different account (the cut is 50%).

Accounts share 21% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-30 03:29** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-05` | what is the still-untested mechanism behind the resi | 04:31 | - | - |
| `txtA-01` | why do Prakashan_Print_Fidelity_Handbook and eq-inli | 04:31 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 03:55 → running · 36 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 73 |
| Longest silence | **10.3 min** — from 04:17:15, after `attempt.py: recording an attempt` |
| Silences over 2 min | 3 |
| Time with no tool call | **23 min of 36 = 64%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `#######` |
| fix - diagnose and change the engine | **23 min** | `##############` |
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

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 112 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 112 item(s) you can close - run pending.py and take them in its order before the class below. Stage C open: Google clean 36 of 244, LibreOffice 77, refused 0/0 both, snapshot CLEAR. 29 Dec attempt 60 LANDED the ARIAL AUTO-BOX arm scoped to a ONE-SHEET anchor-free document (docSourcePages==1 in DocxWriter.arialAutoFace): 3 of 244 word/document.xml moved (410, 413, 414), all three 42/42 CLEAN in Google, Google clean 33 -> 36. LO share@5 rose on 413 0.38->0.78 and 414 0.00->0.06, justified in DEBT-JUSTIFIED.json and frozen; LO clean 77 unchanged. Engine 3fd8de454c1d069e. DO NOT re-run the Arial auto-box family unscoped: the multi-page anchor-free docs 412/416/417/602 pay LO pixels for no Google gain (417 and 602 gain no check at all). NEXT STAGE D DEFECT, proven by two sub-agents: regress.py's 'a LibreOffice regression is ALLOWED when Google improved on the same document' branch is DEAD for any document whose word/document.xml moved - HEAD_STALE (regress.py:1018) pops the row out of g_before at :1618 so the allowance test at :1758 never reaches the comparison at :1760; it has never fired since 20 Dec, and OWNERSHIP 4t cites the wrong line numbers. Fixing that is the highest-value pipeline work in this slot. The .txt half is 242 of 244 (2 t01_word_accuracy).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

---

## What this run did (the part report.py cannot see)

**Stage C is open: Google refused 0 of 244, LibreOffice refused 0 of 244, snapshot CLEAR.**
Google clean **38 of 244** (2 measured on this engine + 36 carried on identical bytes), LibreOffice
clean **76 of 244**, .txt **242 of 244**. Two real attempts on `18_displacement`, both measured in
Google and LibreOffice, both reverted; one Stage D pipeline fix landed.

### Attempt 67 — the box-exact cell arm's face whitelist (REVERTED)

`boxExactCellEm` mapped only DejaVuSerif/Sans/Mono, so the 28 solo-`18_displacement` documents whose
cell paragraphs carry no DejaVu run could never receive the arm. Added the six faces whose Google
line box was measured 03 Dec (Arial / Times New Roman 1.1499, Courier New 1.1328, Georgia 1.1362,
Calibri 1.2207, Helvetica 1.2602). Engine `45d7697299454a53`, 244/244 converted, **21 of 244**
`word/document.xml` moved, all 21 measured (release `p2w-att67-arialface-30dec`): **0 clean gained**,
3 gained `59_shape_anchor` (bank-statement-5-pages 43→44, form16-part-b 44→45,
table-across-page-break 44→45), **1 lost a Google check** — `balance-sheet-and-profit-loss`
46/47 → 45/47 (`23_line_pitch`); LO `23_timetable_grid_txtpos` 47/47 → 45/47.
`regress.py --check` REFUSED. Reverted: engine `748d29186d4dd1ee`, 244/244 reconverted, docxml-moved 0.

What it proved: displacement falls where the render sits low (purchase-order med 9.6 → 3.1, worst
105.4 → 14.3; 23_timetable 21.7 → 12.4, worst 61.7 → 15.1) and rises where it sits high
(balance-sheet −11.9 → −17.5, bank-statement −18.6 → −25.4). All 21 are the same shape, so no
docx-visible predicate separates the two populations.

### Attempt 68 — the cell arm's scope widened to `line < box` (REVERTED)

Google charges `max(w:line, box)`, so HEAD drifts `(box − line)` on any cell paragraph whose
`w:line` is below the face's box, not only a hairline. 41 documents carry such paragraphs (15 solo);
construct unchanged, gate `lineTw > 0.5*box` → `lineTw >= box`. Engine `bc97c3009316efaa`,
**35 of 244** moved, all 35 measured (release `p2w-att68-celllinebox-30dec`): 0 clean gained,
0 checks gained, 0 lost, LO unchanged; displacement moved 0.1–0.5 pt — under the 2.45 pt tolerance.
Reverted (Google flat).

### Stage D — `attempt.py` parked a class on its LIFETIME tally (LANDED, `28650a133`)

`18_displacement` landed two clean documents at attempt 65 (23:33). Two attempts later (66, 67 both
reverted) `attempt.py` marked it `state: skipped` at its lifetime tally 66 ≥ 10, so `classpick.py`
read **ceiling 48 of 244, 196 documents held back by a skipped class**. `skip.py` was given the
streak rule at 04:40 today; `attempt.py` — the recorder that actually writes the skip — still
compared the lifetime count. It now counts the streak of non-kept attempts since the last kept one
and never parks a kept attempt; the class was reset: **ceiling 48 → 244 of 244**, `18_displacement`
OPEN at 67 attempts. Also resynced a stale `benchmarks/DEFECT-CLASSES.md` from `RANKING.csv`
(360_restaurant_menu 52.24 → 50.94, 374_org_chart 5.47 → 4.08).

### Subagents (2 deployed, both read-only)

1. **18_displacement residual mechanism** — the box-exact arm fires only on the three DejaVu faces;
   28 solo documents carry no DejaVu run (21 are Arial/TNR cell paragraphs at 6.5–9.0 pt). Became
   attempt 67.
2. **txt `t01_word_accuracy`** — `eq-inline-01` loses 19 tokens (three whole drawn lines, also
   missing from the .docx, `PdfToWord` row-mate claim); `Prakashan_Print_Fidelity_Handbook` has 57
   boundary disagreements (dot leaders, split Indic tokens). Best writer-side lever (drop `.` from
   `BARE_DELIMS`) takes 57 → 50 lost and still FAILs — no TxtWriter-only change clears either.

### What remains

`18_displacement` holds 51 documents that fail only this check. Attempts 67 and 68 measured that the
paragraph line box is no longer the residual: the table drift is the documented **0.75 pt per ruled
row** charge on `w:tblBorders` membership (`FINDINGS/GOOGLE-CHARGES-0.75PT-PER-RULED-TABLE-ROW-AND-
IGNORES-EVERY-ROW-HEIGHT-KNOB-20DEC-fixer.md`), which no row-height knob removes. The open lever is
to draw the horizontal rules where Google does not charge for them without changing the drawn
geometry (the `w:pBdr` arm drew 148 segments against 29 in the source).

Slot claimed 03:55 IST, released about 05:05 IST; beacons at 03:55, 04:26 and 04:52.
