# Fixer report - 2026-12-31 15:00

```
# P2W Fixer - Run Report

**31 Dec 2026 · slot 15:00 → 15:46 IST · 46 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **45** |
| **Clean - every check offered, derived by truthnow.py** | **45** of 244 |
| Engine the count describes | 7e2fef3ec862abd5 |
| Age of that measurement | 197 min |
| Clean across **all** engines | **45** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **79** on the engine in the tree, **79** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9922** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **717** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **45** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **45** of those 45 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (95 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-114.18%** — mean 6.71 → 14.38 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **45** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:37 | **reverted** | 1/244 | attempt 97 (31 Dec, this run): the attempt-95 face-box construct (autoBoxFaceEm, Arial/TNR 1.1499, boxTw=round(1.1499*halfPointsDown(size)/2*20), floor decision at HEAD's box) widened from ctx.inColumn to every paragraph (DocxWriter.java:7124, :8215). Engine f780ecade76869e9, 244/244 converted, 84 o |

## Why nothing moved, in this run's own words

> Stage C is open (Google refused 0 of 244, LibreOffice refused 0 of 244, snapshot CLEAR), so the
> slot went to one attempt on the class the gate ranks first: `18_displacement`.
>
> **What was built.** Attempt 95 (b129dfa83) landed the face-box construct — in the auto branch the
> box taken out of `w:before` is `round(1.1499 * halfPointsDown(size)/2 * 20)` for Arial/TNR, with the
> floor decision kept at HEAD's box — but scoped it to `ctx.inColumn` (column-page table cells). This
> run widened it to every paragraph: one line at each of the two call sites
> (`DocxWriter.java:7124`, `:8215`). Engine f780ecade76869e9, 244/244 converted, 84 of 244
> `word/document.xml` moved, all 84 measured in Google (release `p2w-att96-scope-31dec`, suffix
> `att96scope`).
>
> **What it measured.** 1 gain, 4 losses. `61_two_col_abstract_spanning` went 41/42 -> **42/42 CLEAN**
> (n_out 26 -> 0). But `70_magazine_drop_cap_photo_caption` **lost clean** (42/42 -> 41/42, n_out 0 ->
> 16, med 0.7 -> 3.6), and `balance-sheet-and-profit-loss` 46/47 -> 45/47 (+44_header_footer, worst_dy
> 40 -> 192), `landscape-page-inside-portrait-document` 46/47 -> 45/47 (+44_header_footer),
> `newspaper-2col-fullwidth-headline` 39/42 -> 38/42 (+46_text_crossing_rule). Clean 45 -> 42 if
> landed. Reverted; engine, corpus and store are back at HEAD 7e2fef3ec862abd5; `regress.py --check`
> PASS.
>
> **Why.** The changed paragraphs are the half-point-floor ones (8.8 -> written 8.5, 9.2 -> written
> 9.0). On 61 the +7 twips/line is exactly the deficit; on 70 the +5 twips/line over-corrects by about
> 0.15 pt/line over ~24 lines. So Google's line box is not 1.1499 em at every `w:sz` — at TNR w:sz=18
> HEAD's `1.15 * size` box was already exact. A box quantised to a 0.1 pt grid fits both (8.5 -> 9.8,
> 9.0 -> 10.5) and is the next thing to measure with a synthetic probe before any further box arm.
>
> **Two sub-agents.** (A) scope census, built and diffed the real documents: 24 of the 47 solo-18
> documents change under the widening (163 body paragraphs, Arial/TNR 6.0-15.0 pt). (B) face-box fit
> from the store's own out_runs: the DejaVuSerif/DejaVuSans box (1.2002/1.215) reproduces the measured
> per-line drift to <0.5% on 301/302/303/342/374, is refuted on 316/370/365, Courier New has no data —
> so the face table was deliberately not widened.
>
> **Stage D.** `selfcheck.py`: 221 tools, 221 parse clean, 0 broken; nothing in the pipeline was
> repaired because nothing was broken.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-31 13:26** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-08` | scope census: how many of the 47 solo-18 documents c | 15:39 | 15:40 | 1 min |
| `18_dB-06` | face-box drift fit on the 17 solo-18 documents with  | 15:39 | 15:41 | 2 min |

## Timing

| | |
|:--|:--|
| Slot window | 15:00 → 15:46 · 46 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 56 |
| Longest silence | **18.7 min** — from 15:18:58, after `18_displacement: built the scope-widened face-box arm, converting 244` |
| Silences over 2 min | 3 |
| Time with no tool call | **38 min of 46 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `####` |
| fix - diagnose and change the engine | **18 min** | `##########` |
| measure or build - a conversion, screen or compile writes no beacon | **14 min** | `########` |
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

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 107 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 107 item(s) you can close - run pending.py and take them in its order before the class below. 18_displacement: measure Google's TNR line box per w:sz (synthetic probe at sz 16/17/18/19/20) - attempt 97 (widening attempt 95's face box to all paragraphs) gained 61 but lost 70 and 3 others because the 1.1499em box over-corrects at w:sz=18; the box looks quantised to a 0.1pt grid (8.5->9.8, 9.0->10.5)

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
