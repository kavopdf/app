# Fixer report - 2027-01-02 04:59

```
# P2W Fixer - Run Report

**02 Jan 2027 · slot 04:59 → 05:39 IST · 40 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **48** |
| **Clean - every check offered, derived by truthnow.py** | **48** of 244 |
| Engine the count describes | 67b6838169db6e7a |
| Age of that measurement | 8 min |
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
| Self-check | **every field agrees with its second source** |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (133 h ago) |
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
| 05:32 | **reverted** | 0/None | attempt 130 (2 Jan, this run): the laidTw law corrected to the border-aware nearest bucket (laidTw(d,rule)=round(d/15)*15+2*rule; the +1 bucket is the table's insideH sz=3 rule, refuted by a borderless probe table and by 41_coloured_headings' stored dy falling 0.70 pt/row). Built, corpus converted 2 |

## Why nothing moved, in this run's own words

> No engine patch landed this run, and that is the honest headline. One attempt (130) on
> `18_displacement`, reverted after a real Google render showed it made both documents it was measured
> on worse. Google 48 of 244, LibreOffice 81 of 244, refused 0/0, snapshot CLEAR, 44 documents still
> one check from clean.
>
> **What the run settled that no run before it had: the `w:trHeight` law, and it refuted the engine's
> own.** Two synthetic raw-OOXML probes rendered through Google Drive gave, to under 0.001 pt on 15
> rows: Google lays a declared `w:trHeight` at **`round(d/15)*15`**, and the row is
> `max(that, cell content)`. The `+1 bucket` the engine's `laidTw()` has carried since 04 Dec is not a
> Google charge — it is the table's own horizontal rule: the four tables that law was read off (320,
> 303, 341) all carry `insideH single sz=3` = 0.75 pt = 15 tw a row, and `round(d/15)*15 + 15`
> reproduces every one of those numbers. A borderless probe table pays 0. A real borderless document
> agrees: `41_coloured_headings_white_bg` declares 350 tw for an 18.0 pt pitch and its stored dy falls
> 0.70 pt a row — 345 tw (17.25), not the +1 bucket's 360 (flat).
>
> The same probe answered the question the 04:27 run left open: `w:before` is honoured **exactly 1:1**
> at every value from 1 to 300 tw. So the 35-tw `w:before` that the real render of `365_recipe_card`
> appears not to apply is not a spacing floor; that is still open.
>
> **The arm, built and measured, and why it is not in the tree.** `laidTw(d, rule) = round(d/15)*15 +
> 2*rule` (byte-identical on every bordered table; it only changes the rung decision on borderless
> ones). Built (7 s), corpus converted 244/244, 63 `word/document.xml` moved, 12 of the 44 solo-18
> among them. `regress.py --check` refused it (63 documents carry no measurement of the new bytes, and
> `50_invoice_coloured_total_row: w:before-any 53 now, the mark has 52`). Two real Google renders,
> before and after:
>
> | document | HEAD | arm |
> |---|---|---|
> | `365_recipe_card` | 18_displacement, med_dy 1.2, n_out 17, worst 17.4 | med_dy **6.1**, n_out **40**, worst **25.0** |
> | `41_coloured_headings_white_bg` | 18_displacement, med_dy 10.0, n_out 29, worst 15.0 | med_dy **19.8**, worst **33.5**, **gained 23_line_pitch** |
>
> Both worse, 0 cleared. Reverted; corpus reconverted on 67b6838169db6e7a and both documents
> re-rendered and re-collected on the reverted bytes, so the store describes the tree again.
>
> **Why it failed, in one line: the +1 bucket was compensating.** Removing the rung makes each
> borderless row 0.75 pt taller — and on `365_recipe_card` the ingredient table's 12 rows grow 0.72 pt
> each, pushing the whole METHOD block +8.6 pt further down a ramp that already ran +4.18 pt a step.
> A term that is exactly right in isolation is not a repair while another term is wrong. The
> unattributed +10..+20 pt offset the constant-offset decomposition could not name has to be fixed
> first; the row law after.
>
> **The second sub-agent** measured the real Google render of `365_recipe_card` (all 45 source spans
> matched, 1:1). Its `+4.18 pt/step` decomposes exactly: 2 x (11 pt x 1.1499 = 12.649) + 7.808, where
> the 11 pt is an unstyled space run (`<w:r><w:t> </w:t><w:tab/></w:r>`, no `w:rPr`, inherits
> `docDefaults w:sz 22`) and the 7.808 is the 155-tw `w:before`. The ingredient block's drift is the
> engine's own declaration being 1.0 pt short of the source (declared 14.0 vs 15.0). Neither is a new
> lever: the engine's comment records the unstyled run was tried on this document on 30 Dec and gained
> nothing in Google.

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 05:24** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dd365-render-01` | measure the REAL Google render of 365_recipe_card an | 05:35 | 05:35 | not recorded |
| `18_ddbefore-trheight-01` | synthetic Google probes: is w:before honoured 1:1, a | 05:35 | 05:35 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 04:59 → 05:39 · 40 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 91 |
| Longest silence | **11.1 min** — from 05:06:35, after `attempt.py: recording an attempt` |
| Silences over 2 min | 6 |
| Time with no tool call | **25 min of 40 = 63%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `#####` |
| build - compiling the engine | **15 min** | `#########` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `######` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 104 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C, class 18_displacement. Google 48 / LibreOffice 81 of 244, refused 0/0, snapshot CLEAR. THE w:trHeight LAW IS NOW MEASURED AND THE ENGINE'S IS WRONG: Google lays round(d/15)*15 (nearest), the +1 bucket the engine's laidTw() carries is the table's insideH sz=3 rule (15 tw). Correcting it was attempt 130 - built, 63 docx moved, 12 of the 44 solo-18 - and REFUTED in Google on two real renders (365_recipe_card med_dy 1.2->6.1 n_out 17->40; 41_coloured_headings_white_bg med_dy 10.0->19.8 worst 15.0->33.5 and gained 23_line_pitch). The rung's 0.75 pt/row was COMPENSATING an unattributed offset - do NOT retry the row law alone. w:before IS honoured 1:1 at every value 1..300 tw (synthetic probe), so 365_recipe_card's 35-tw before that the real render did not apply has another cause and is still open. The real render of 365_recipe_card is fully decomposed in FINDINGS/18_d365-render-01: +4.18 pt/step = 2x(11pt space run x 1.1499) + 7.808 (155 tw before); the ingredient block is the engine's own declaration 14.0 against a 15.0 source pitch. Next: name and fix the +10..+20 pt offset (constant-offset decomposition could not attribute it to any docx-visible quantity) BEFORE any further row/spacer arm.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
