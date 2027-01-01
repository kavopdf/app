# P2W Fixer - Run Report - 02 Jan 2027 - slot 01:00 → running IST · 33 min

> **Stage C. Google clean 48 of 244, LibreOffice 81 of 244, refused 0 of 244 on both renderers, snapshot CLEAR.**
> No engine change this run: one diagnosis attempt (126, reverted, 0 of 44 moved) and two sub-agent
> measurements, both committed under FINDINGS.

## The stage, the two refusal counts, and the class

| | |
|---|---:|
| Stage | **C** - new document fixing |
| Google refused (page count) | **0 of 244** |
| LibreOffice refused (page count) | **0 of 244** |
| Snapshot (the gate) | **CLEAR** - 68 frozen, 0 still open, 105 deferred |
| Google clean | **48 of 244** (unchanged) |
| LibreOffice clean | **81 of 244** (unchanged) |
| Class worked | 18_displacement (classpick's suggestion; 187 documents, 44 one check from clean) |
| Patches in hand / landed | none built / none landed |
| Rows closed | none (no frozen row was open) |
| Attempts | 1 - attempt 126 on 18_displacement, reverted, 0 of 44 moved |
| Sub-agents | 2 (solo18-levers-01, wline-auto-01) - both reading, neither edited the engine |

## What the two sub-agents found

**(A) Google HONOURS `w:line` under `w:lineRule="auto"`** - the engine's comment says it ignores it.
Measured on a Google render over 7 `w:line` values x 2 faces x 2 sizes: `pitch = (w:line/240) x r_face x
size`, ratio 1.00000 at every point (DejaVuSans 11 pt 13.3687 pt at 240, 14.0928 at 253; Arial 11 pt
12.6489 -> 13.3341). What Google ignores is `w:line` under `exact`. LibreOffice: `pitch =
(floor(w:line*100/240)/100) x base`. Consequence: the Google/LibreOffice box gap (1.2153 vs 1.1641 em)
cannot be closed with `w:line` - `(L/240)*r_g > pct*r_lo` for every L - so attempt 124's refusal stands.

**(B) On the 44 solo `18_displacement` documents neither lever alone clears any of them** - spacer
charge alone 0 of 44, face-box drift alone 0 of 44, both together 2 (`303_discharge_summary`, med_dy
15.0 = 7.90 + 7.90; `370_offer_letter`, 9.1 = 7.33 + 2.17). The drift is exactly zero on 32 of 44.
Both levers' measured scopes each exclude 303 (face box: tallest `w:sz` <= 9 pt, 303's is 13 pt; spacer
auto line: no drawing, 303 carries one).

---

# P2W Fixer - Run Report

**02 Jan 2027 · slot 01:00 → running IST · 33 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **48** |
| **Clean - every check offered, derived by truthnow.py** | **48** of 244 |
| Engine the count describes | 67b6838169db6e7a |
| Age of that measurement | 75 min |
| Clean across **all** engines | **48** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **81** on the engine in the tree, **81** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9925** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **714** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **48** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **48** of those 48 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_dlevers-01, 18_dwline-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (128 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.40%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **48** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:27 | **reverted** | 0/44 | attempt 126 (2 Jan, this run): DIAGNOSIS ONLY, two sub-agent measurements, no engine change. (A) GOOGLE HONOURS w:line UNDER lineRule=auto: measured on a Google render (Drive upload -> convert -> PDF export -> PyMuPDF baselines), pitch = (w:line/240) x r_face x size, ratio 1.00000 at 7 w:line values |

## Why nothing moved, in this run's own words

> No engine change was built this run. The two levers that could move the 44 solo `18_displacement`
> documents were each measured this run and each is blocked by a measured wall:
>
> 1. **The pitch-exact face box** (the DejaVuSans/DejaVuSerif direction of `faceBoxShiftTw`) cannot be
>    widened past the 9 pt size cap that attempt 125 landed: its Google gain is exact pitch, but
>    LibreOffice's box is the smaller one (1.1641 em against Google's 1.2153), so every rewritten line
>    rises in LibreOffice. This run measured that the gap CANNOT be closed with `w:line`: Google honours
>    `w:line` under `lineRule="auto"` exactly and linearly (ratio 1.00000 at 7 values x 2 faces x 2
>    sizes), and LibreOffice truncates the same multiple to a whole percent, so `(L/240)*r_g` is greater
>    than `pct*r_lo` for every L. The construct can be made LO-cheaper, never LO-free.
> 2. **The spacer charge** (an exact line is charged max(2.65 pt, 2.29 x declared)) is already an auto
>    line on the 16 drawing-free documents (attempt 114, landed); widening it to drawing-carrying
>    documents lost 59_shape_anchor on 22 documents in attempt 112 and the one docx-visible predicate
>    proposed to separate them (the sub-agent of attempt 112) admits a known loser and refuses a known gainer.
>
> And on the 44 documents themselves the two levers were decomposed this run: spacer charge alone clears
> 0 of 44, face-box drift alone clears 0 of 44, both together clear 2 (`303_discharge_summary`,
> `370_offer_letter`) - and both levers' current scopes each exclude 303 (tallest w:sz 13 pt > 9 pt; the
> document carries a drawing). So a single-lever arm cannot move this class at all, and the arm that
> could (both levers, one scope) has no docx-visible predicate yet.

### The run before this one said

>
>
> Stage C, class `18_displacement`. Google refused 0 of 244, LibreOffice refused 0 of 244, `snapshot.py`
> CLEAR, Google clean 47 of 244 / LibreOffice 81. The gate hands out `18_displacement` - dead by the
> ledger (117 recorded attempts) but the only class in the .docx half with a document its check alone
> can finish: 188 documents fail it, 45 fail nothing else.
>
> **What this run did.** No engine change. Attempt 123 is a diagnosis: two sub-agents, both landed, both
> committed under FINDINGS.
>
> **What the sub-agents found.**
>
> `342_packing_list`'s 11.28 pt offset at the table header row decomposes to 0.01 pt: the six flow
> paragraphs above the table **+7.47**, the `w:line="47" w:lineRule="exact"` spacer **+3.03**, the
> header cell's own baseline offset inside its row **+0.78**, page top margin **0.00**. The 5.66 pt step
> from the header row to row 1 is **+0.50** (trHeight 320 tw -> laid 330 tw, the 15-twip bucket, the same
> +0.50 every row carries) **plus 5.16 pt**, because the bold 7 pt header run content-drives that row to
> 21.66 pt against the 16.5 pt its declaration lays. The face-box term the engine's table carries
> (1.2153 em) is only 3.35 pt of the 7.47: the residual is a substituted-face **line box of 1.2946 em
> per line with ascent 1.054 em**, against DejaVuSans's 0.943 em ascent - a number no table the writer
> reads carries.
>
> And a **docx-visible guard for the staircase rung exists**: every `w:tr` with `w:trHeight hRule="atLeast"`
> must declare more than its own tallest `w:tc` cell content height (`slack_min > 0`). 88 of 244 documents
> admitted; it excludes **both** attempt-106 losers (`eway-bill`, `purchase-order`, both slack 0) and
> keeps **both** gainers (`bank-statement-5-pages` slack 156, `table-across-page-break-repeated-header`
> slack 116). 2956 candidate predicates were swept and 21 features cannot separate at any cut - drawings
> and anchors, `w:pict`, tallest `w:sz`, `lineRule` auto vs exact, the `w:trHeight` values, table and row
> counts, `cantSplit`.
>
> **Why it was not built.** The guard is a 2-positive / 2-negative separation and has never been measured
> in Google; attempt 106 gained 2 checks and **0 documents clean** even with its two losses excluded. So
> the arm buys progress inside a class and needs its own full-corpus Google + LibreOffice leg to be
> honest about that. Building it is the next run's first job, and the guard is the part that has never
> been tried.

Accounts share 16% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 01:22** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dlevers-01` | which of the 44 solo 18_displacement documents each  | 01:32 | 01:33 | 1 min |
| `18_dwline-01` | does Google honour w:line under lineRule=auto, and c | 01:32 | 01:33 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 01:00 → running · 33 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 66 |
| Longest silence | **19.5 min** — from 01:07:16, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **22 min of 33 = 68%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `########` |
| fix - diagnose and change the engine | **19 min** | `##############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 105 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. An arm that moves this class must clear BOTH levers on the same document, and both current scopes exclude 303: the face box needs faceBoxNegOk (tallest w:sz <= 9 pt, 303's tallest is 13 pt) and the spacer auto line needs no drawing (303 carries one). 303 and 370 are the two documents the two levers together would clean - read FINDINGS/02JAN-SOLO-18-NEITHER-LEVER-ALONE-CLEARS-ANY-02JAN-agent.md for the per-run model before building anything. Do NOT build a w:line compensation for the LO box (measured impossible, FINDINGS/02JAN-GOOGLE-HONOURS-W-LINE-UNDER-AUTO-02JAN-agent.md); DO treat the widgetAuto() comment ('Google ignores w:line') as false - its Google error is measured at <= 1.15 pt per document on the 16 solo docs that use it, so it is not this class's lever.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
