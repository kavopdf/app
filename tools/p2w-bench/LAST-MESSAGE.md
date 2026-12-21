# P2W Fixer - Run Report

**22 Dec 2026 · slot 04:26 → running IST · 29 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 126 documents |

## Progress

| Check-instances passing | **9696** of 10543 (92.0%) on 242 documents |
| Check-instances still failing | **847** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries regrbisect which, regraudit DEBT-J - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 154 restamped row(s): 154 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 2 row(s) on an older engine, queued for re-measure (242 current: 242 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:19 (87 h ago); gate watermark: 25 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **242** re-measured on this engine - **2** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 2 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:22_invoice_four_columns_txtpos` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:46 | **reverted** | 0/1 | Attempt 5 of 5. ROOT CAUSE FOUND and the fix REFUTED by dose-response. The +0.37 is the price of the page count and no cap separates them. Implemented p2w.wrapcap in clampWrapInset (DocxWriter.java) capping the leftward ink travel, built, and measured one LibreOffice render per arm on 041122-Account |
| 04:49 | **reverted** | 0/1 | Attempt 2 of 5. The defect is REAL and current, not a stale record: re-rendered through Google on the engine in the tree (bd92cc904b0c3beb) and got 41/42 with 18_displacement med_dy 15.4, worst 42.5, n_out 63 of 71 - identical to the stored record. dx is clean (-0.4), so this is vertical only. Word- |
| 04:53 | **reverted** | 0/1 | Attempt 3 of 5. Per-row decomposition, then the two-part shave, both measured in Google. The drift is a 0.85 pt creep PER ROW plus a 7.95 pt step at the table top plus a 4.39 pt creep above the table. Source rows are exactly 19.00 pt apart and the render steps +0.85 pt on every one of the 12 item ro |
| 04:55 | **reverted** | 0/1 | Attempt 4 of 5. THE BEST ARM SO FAR, and it does not clear the check: n_out 63 -> 22 against a budget of 4. Three levers applied together to a post-processed docx, one Google render each: (a) every declared w:line -17 tw, (b) every in-table w:before -17 tw, (c) every in-table w:trHeight -17 tw. Resu |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 04:33** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `regrbisect which commit moved the score, read-only-01` | git archaeology over 105 RANKING revisions and 149 e | 04:52 | - | - |
| `regraudit DEBT-JUSTIFIED.json for expired grounds, read-only-01` | found 151 entries are free text with no ground field | 04:52 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 04:26 → running · 29 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 57 |
| Longest silence | **14.4 min** — from 04:32:01, after `heartbeat from a run that does not hold fixer: gverify: measuring fina` |
| Silences over 2 min | 2 |
| Time with no tool call | **19 min of 29 = 68%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `#####` |
| fix - diagnose and change the engine | **12 min** | `##########` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `####` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **2 min** | `##` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 11 min, last heartbeat`
- `heartbeat from a run that does not hold fixer: gverify: measuring final Google document + LO backlog check`
- `regression:041122-Account_Opening_Form -> reverted`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 178. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 178 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


---

# The relay's own account

## Stage

**STAGE B.** Both refusal counts are zero, so Stage A is complete and the pending list is the work.

    Google       refused (page count):  0 of 244
    LibreOffice  refused (page count):  0 of 244

    Google       pass every check offered:  21 of 244
    LibreOffice  pass every check offered:  70 of 244

Google is primary and reads 21; LibreOffice reads 70. The 49-document gap between them is the
standing shape of this corpus.

## Row 1 — `regression:041122-Account_Opening_Form`, attempt 5 of 5, closed at its budget

Parsing this document's row out of all 105 committed revisions of `benchmarks/RANKING.csv` gives one
culprit: `88337c44c` (15 Dec) added `clampWrapInset` (`DocxWriter.java:11066`, called at `:10165`),
which reduces an in-cell `w:ind w:left` — the indent that states where the cell's text starts — by as
much as 472 pt. Added `p2w.wrapcap`, built it, measured five arms, one LibreOffice render each:

| arm | share5 | LO pages (source 9) |
|---|---|---|
| HEAD | 99.02 | 9 |
| cap 5 pt | 98.65 | 10 — refused |
| cap 50 pt | 98.65 | 10 — refused |
| cap 100 pt | 99.02 | 9 |
| clamp off | 98.65 | 10 — refused |

The page needs 100 pt of ink travel; `share@5px` tolerates 5 pt. No cap sits between them.
`88337c44c`'s clamp is load-bearing — it is what admits the document to measurement at all — so
reverting it is not available and the +0.37 is its unavoidable price.

## Row 2 — `regression:22_invoice_four_columns_txtpos`, attempts 2 to 4, 41 of 42

Re-rendered through Google on the engine in the tree: **41/42, `18_displacement` fails, `med_dy`
15.4, worst 42.5, 63 of 71 runs out** — identical to the stored record, so the defect is real and not
stale. `med_dx` is −0.4: vertical only. LibreOffice lays the same docx at median 1.44 / max 3.36.

Five arms, each one Google render, all on a post-processed docx with no Java build:

| arm | `med_dy` | `worst_dy` | `n_out` (budget 4) |
|---|---|---|---|
| HEAD | +15.4 | 42.5 | 63 |
| −45 tw `w:before`, in-row only | +8.3 | 28.4 | 63 |
| −176 tw first row, −17 tw the rest | +10.9 | 32.0 | 62 |
| −17 tw `w:line` everywhere | +7.6 | 32.7 | 59 |
| −17 tw `w:line` + `w:trHeight` | +7.0 | 30.5 | 59 |
| **−17 tw `w:line` + `w:before` + `w:trHeight`, in-table** | **+2.6** | **7.8** | **22** |

The drift decomposes exactly: source rows are 19.00 pt apart and the render steps **+0.85 pt on every
one of the 12 item rows**, there is a **+7.95 pt** step at the table top, and **4.39 pt** of creep
above the table. The tolerance is 3.3 pt (`_tol(size)`, `verify_google.py:6366`).

`w:trHeight` is `380` `hRule="atLeast"` and the content is already at 380, so the floor holds the row
and the before-gap alone cannot reach the per-row excess — that is why attempt 3 barely moved it.
All three levers together take the median to 2.6 and `n_out` to 22, which is 18 runs short of the
check. The residual is two scoping questions: table 1 under-corrects (its `w:before` is already
144/109 tw, not 190) and the footer band overshoots to −7.78 because it took a reduction it did not
need.

## Patches in hand

**None landed.** All four attempts were built, measured and reverted. `DocxWriter.java` is at HEAD
and `regress.py --check` reads PASS, with the debt ratchet at 170 documents frozen and nothing
joining or deepening it. No document got worse.

What landed is the record: two FINDINGS files with the full dose-response and four attempt entries,
committed and pushed.

* `FINDINGS/THE-WRAP-CLAMP-IS-LOAD-BEARING-AND-THE-037-IS-ITS-PRICE-22DEC-relay.md`
* `FINDINGS/22-INVOICE-THE-DRIFT-IS-IN-THE-TABLE-AND-IT-IS-VERTICAL-ONLY-22DEC-relay.md`

## What remains

Pending stays at **178**. The row that closed at its budget was replaced by the next in the queue,
so the count did not fall this run. That is the honest number.

**The arm to build next on `22_invoice`, from the measurements above:** per row, set
`line' = line − 17`, `trHeight' = trHeight − 17`, `before' = trHeight' − line'`, so every row
normalises to *content equals declaration* rather than taking a flat shave; and scope the `w:line`
reduction to the body and tables, not the footer band. A formula, not a per-document fit. It needs
18 of the 22 remaining runs brought inside 3.3 pt.

**The structural lead:** `DEBT-JUSTIFIED.json` holds 151 free-text justifications with no
machine-readable ground condition. **50 lean on a Google page-count refusal and 0 of 244 documents
are refused today.** Nothing in the pipeline can notice an expired justification — this run found one
by hand. That file needs a ground field, not more prose.

## Run length

Claimed 04:26 IST; about two hours of slot.
