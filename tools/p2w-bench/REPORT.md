# Fixer report - 2026-12-31 17:00

```
# P2W Fixer - Run Report

**31 Dec 2026 · slot 17:00 → running IST · 34 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **45** |
| **Clean - every check offered, derived by truthnow.py** | **45** of 244 |
| Engine the count describes | 7e2fef3ec862abd5 |
| Age of that measurement | 305 min |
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
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (96 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-114.18%** — mean 6.71 → 14.38 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **45** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:29 | **reverted** | None/None | attempt 99 (31 Dec, this run): THE SPACER'S EXACT LINE IS DECLARED AT GOOGLE'S 2.65 PT FLOOR KNEE. Attempt 94 measured Google charging a spacer's exact line at max(2.65 pt, 2.29 x declared) - 10x the engine's 21.6 % model (SPACER_SPEND_FRAC 0.70, DocxWriter.java:10433), so today Google is charged 0. |

## Why nothing moved, in this run's own words

> # Why nothing moved: no document became clean this run
>
> **Stage C** (Google refused 0 of 244, LibreOffice refused 0 of 244, gate snapshot CLEAR: 68 frozen,
> 0 still open, 107 deferred). One attempt, `18_displacement` attempt 99 — built, converted,
> measured in Google on 20 of the 119 documents it moved, and **reverted** because two documents got
> worse.
>
> ## What it was
>
> Attempt 94 (earlier today) rendered a synthetic probe in Google and measured the law the engine's
> spacer model gets wrong: Google charges a spacer paragraph's exact line at
> `max(2.65 pt, 2.29 x declared)`. `DocxWriter.java:10433` and `SPACER_SPEND_FRAC = 0.70` carry
> `2.5873 * max(L/240, 0.06) pt` — 21.6 % of the declaration, 10x low. So today a spacer of gap G is
> charged `0.7G + 2.29 x 0.3G = 1.387G`: 39 % over the gap the page drew, on every document with a
> table spacer.
>
> The change capped the declared `w:line` at **23 twips** (1.15 pt, the largest declaration Google
> still charges at its 2.65 pt floor) and moved the rest of the gap into `w:before`. `before + line`
> still equals `spacerTw` to the twip, so LibreOffice and Word lay the byte-identical page.
>
> ## Why it did not land
>
> | document | before | after | delta |
> |---|---:|---:|---|
> | `68_journal_wide_table_spanning` | 40/42 | **42/42** | **CLEAN** (-18_displacement, -59_shape_anchor; med_dy 54.9 -> 1.0) |
> | `390_wide_data_appendix` | 44/47 | 43/47 | **+59_shape_anchor** |
> | `374_org_chart` | 41/42 | 40/42 | **+59_shape_anchor** |
>
> Two documents got worse, so `regress.py --check` would refuse. It is the same rock attempt 90 hit
> on `306_clinical_protocol_synopsis`, and attempt 94's sub-agent searched 26 numeric and 13 boolean
> features and found no docx-visible or source-visible predicate that separates the shape-anchor
> losers from the keepers — the loser depends on a per-run Google dy, not on a byte.
>
> ## What the run bought
>
> * The **2.65 pt knee is the most accurate dose** in the spacer family: Google's over-charge falls
>   from 0.387G to a constant +1.5 pt, and LibreOffice is untouched by construction. Attempt 90 tried
>   1 twip; this tried 23.
> * **68_journal_wide_table_spanning went CLEAN** from the spacer term alone (med_dy 54.9 -> 1.0,
>   two checks cleared) — the first document in this family to do so.
> * The blocker is now precisely named: not the dose, but `59_shape_anchor`, which no predicate
>   predicts. A next run must not retry a spacer dose without a `59_shape_anchor` predicate.
>
> Sub-agent A added the second half of the flat-term picture: the ~13 pt uniform offset on
> `balance-sheet-two-columns-of-figures` is two additive terms — the Heading1 style's `w:sz` 32
> against the run's 24 (+4.73 pt) and the spacer's exact line charged 2.29x (+4.90 pt); sum 13.32
> against the measured 13.49. Sub-agent B could not run (its sandbox had no repo and no corpus).

### The run before this one said

>
>
> Stage C is open (Google refused 0 of 244, LibreOffice refused 0 of 244, snapshot CLEAR), so the slot
> went to the class the gate ranks first: `18_displacement` (190 documents, 47 one check from clean).
>
> **What was measured first.** A synthetic Google probe (release `p2w-probe-linebox-31dec`) settles the
> question the 15:00 run left open. Google's `w:lineRule="auto"` line box is exactly **1.1499 em of the
> written `w:sz`** at every size from 7 to 20 pt, for Times New Roman and Arial, linear, with no 0.1 pt
> quantisation; `w:before` is additive. So the previous finding's "the box looks quantised to a 0.1 pt
> grid" is REFUTED, and attempt 95's box constant is right. The same probe measures the advance from a
> line of one size to the next: `0.2*box_prev + 0.8*box_this`, to 0.03 pt. (Sub-agent A then measured
> the same law for scaled `w:line` values and fitted the true split at 0.1842/0.8157 — Google's
> baseline sits at 0.8157 of its auto box, not 0.8.)
>
> **What was built.** Attempt 98: the attempt-95/97 face box widened to every paragraph AND weighted by
> the previous line's Google box (`boxTw = round(0.2*prevBox + 0.8*boxThis)`), with `prevBox` carried
> from the last auto paragraph written. Engine `b60dd8c7790a41cc`, 244/244 converted, **125 of 244
> `word/document.xml` moved**, all 125 rendered in Google (release `p2w-att98-prevbox-31dec`, suffixes
> `att98prev`..`att98h`).
>
> **What it measured.** 5 improved, **2 gained CLEAN** (`61_two_col_abstract_spanning` 41->42,
> `annual-review-2col-uneven-columns` 41->42) but **3 LOST CLEAN** (`70_magazine_drop_cap_photo_caption`
> 42->41 with med_dy 0.7 -> 9.6, `checkbox-mixed-07`, `legal-pleading-us-01`) and 8 more lost a check.
> Clean **45 -> 44** if landed. Reverted; engine, corpus and store are back at HEAD `7e2fef3ec862abd5`;
> `regress.py --check` PASS.
>
> **Why it fails.** The weighted term is an extrapolation: the probe measured 0.2/0.8 only for
> `w:line=240` on both lines. In 70 the previous line is the 34 pt drop cap written `w:line="60"` and
> the body follows a floored `w:line="208"` line; weighting by those scaled boxes moved the page +9.6 pt
> where attempt 97 had moved it +3.6. And both attempts gain and lose the same kind of document: they
> gain two-column abstracts whose engine pitch is exact at HEAD and whose Google advance is short by
> the half-point floor, and lose documents whose HEAD advance already cancelled an engine pitch that
> overshoots by the same amount. Sub-agent B tested that on the store: no docx-visible feature
> separates them, but `k = -med_dy / (per-line shortfall)` does, 16/16 with the threshold between 41.8
> and 51.5 lines. The box is not the discriminating variable; whether the engine's own pitch model
> equals the page's pitch is.
>
> **Stage D.** `selfcheck.py`: 221 tools, 221 parse clean, 0 broken; nothing in the pipeline was
> repaired because nothing was broken.

Accounts share 20% of their significant words - a different account (the cut is 50%).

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
| `18_dA-03` | why is balance-sheet-two-columns-of-figures uniforml | 17:33 | - | - |
| `18_dB-07` | is there a docx-visible discriminator for the 59_sha | 17:33 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 17:00 → running · 34 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 46 |
| Longest silence | **13.4 min** — from 17:15:52, after `attempt 99: spacer exact-line dose (Google charges max(2.65pt, 2.29x) ` |
| Silences over 2 min | 4 |
| Time with no tool call | **28 min of 34 = 83%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **21 min** | `################` |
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
