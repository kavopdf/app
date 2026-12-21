# P2W Fixer - Run Report

**22 Dec 2026 · slot 04:26 → running IST · 24 min**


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
| Self-check | **every field agrees with its second source** |
| Restamp proof | 154 restamped row(s): 154 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 2 row(s) on an older engine, queued for re-measure (242 current: 242 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:19 (86 h ago); gate watermark: 25 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 04:26 → running · 24 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 29 |
| Longest silence | **14.4 min** — from 04:32:01, after `heartbeat from a run that does not hold fixer: gverify: measuring fina` |
| Silences over 2 min | 2 |
| Time with no tool call | **19 min of 23 = 83%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `###` |
| fix - diagnose and change the engine | **12 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `#####` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **2 min** | `##` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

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

## The two rows this run worked

**1. `regression:041122-Account_Opening_Form` — attempt 5 of 5, reverted. Row closed at its budget.**

The row claimed `share5 98.65 -> 99.02`. Parsing this document's row out of all 105 committed
revisions of `benchmarks/RANKING.csv` gives one culprit: `88337c44c` (15 Dec) added
`clampWrapInset` (`DocxWriter.java:11066`, called at `:10165`), which reduces an in-cell
`w:ind w:left` — the indent that states where the cell's text starts — by as much as 472 pt.

Added `p2w.wrapcap`, built it, and measured five arms with one LibreOffice render each:

| arm | share5 | LO pages (source 9) |
|---|---|---|
| HEAD | 99.02 | 9 |
| cap 5 pt | 98.65 | 10 — refused |
| cap 50 pt | 98.65 | 10 — refused |
| cap 100 pt | 99.02 | 9 |
| clamp off | 98.65 | 10 — refused |

The page needs 100 pt of ink travel; `share@5px` tolerates 5 pt. There is no cap between them.
`88337c44c`'s clamp is load-bearing — it is what admits the document to measurement at all — so
reverting it is not available, and the +0.37 is its unavoidable price. The row cannot be closed by
any change to this lever.

**2. `regression:22_invoice_four_columns_txtpos` — attempt 2 of 5, reverted. 41 of 42 checks pass.**

Re-rendered through Google on the engine in the tree (upload → Google Doc → export →
`verify_google.py`): **41/42, `18_displacement` fails, `med_dy` 15.4, worst 42.5, 63 of 71 runs out**
— identical to the stored record, so the defect is real and not stale. `med_dx` is −0.4: vertical only.

Aligning every word of the source against its render shows the drift is **entirely inside the
table** — 4.39 pt at the header row, 12.33 at the first item row, ~0.65 pt per row after, and −2.29
at the page footer. LibreOffice lays the same docx at median 1.44 / max 3.36, so it is a
Google-specific row-height excess.

Probed on a post-processed docx with no Java build, one Google render per arm: shaving 45 tw off the
`w:before` of the 56 in-row paragraphs moves `med_dy` 15.4 → **8.3** and `n_out` 63 → 63; shaving
every spacing element overshoots to −7.2. The in-cell gap is 1:1 in Google and carries 7.1 of the
15.4 pt; the rest is the row height itself. Not landed — it does not clear the check.

## Patches in hand

**None landed.** Both attempts were built, measured and reverted. `DocxWriter.java` is at HEAD and
`regress.py --check` reads PASS, with the debt ratchet at 170 documents frozen and no document
joining or deepening it.

What did land is the record: two FINDINGS files and two attempt entries in `ATTEMPTS.json`,
committed and pushed as `7908f8bd2`.

* `FINDINGS/THE-WRAP-CLAMP-IS-LOAD-BEARING-AND-THE-037-IS-ITS-PRICE-22DEC-relay.md`
* `FINDINGS/22-INVOICE-THE-DRIFT-IS-IN-THE-TABLE-AND-IT-IS-VERTICAL-ONLY-22DEC-relay.md`

## What remains

Pending stays at **178**. The row that closed at its budget was replaced by the next row in the
queue, so the count did not fall this run. That is the honest number, not a rounding.

**The lead worth taking first: the table header row on `22_invoice` is ~8 pt too tall on its own and
is the largest single step in its drift.** It is written by a different path from the item rows
(`table-with-no-header-row` is a named rung). If the header is the whole 8 pt, the item rows need
only ~0.65 pt each and that document is one arm from 42/42.

**The second lead is structural: `DEBT-JUSTIFIED.json` holds 151 free-text justifications with no
machine-readable ground condition. 50 of them lean on a Google page-count refusal, and 0 of 244
documents are refused today.** Nothing in the pipeline can notice when a justification expires —
this run found one expired entry by hand. That file needs a ground field, not more prose.

## Run length

Claimed 04:26 IST. Roughly 90 minutes of slot.
