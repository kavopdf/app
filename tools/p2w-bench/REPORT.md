# Fixer report - 2027-01-02 19:04

```
# P2W Fixer - Run Report

**02 Jan 2027 · slot 19:04 → running IST · 39 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **49** |
| **Clean - every check offered, derived by truthnow.py** | **49** of 244 |
| Engine the count describes | 2b499e4bd64c16df |
| Age of that measurement | 255 min |
| Clean across **all** engines | **49** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **81** on the engine in the tree, **81** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **43** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9926** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **713** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **49** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **49** of those 49 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (147 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.38%** — mean 6.71 → 14.26 |
| Regressions | **147** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **49** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:41 | **reverted** | None/None | attempt 143 (2 Jan, this run): THE LIBREOFFICE PROPORTIONAL-LINE CLAMP AT 50 % (w:line 120) WRITTEN INTO THE DOCX. A sub-agent decomposed annual-review-2col-uneven-columns (Google 41/42 failing only 18_displacement, LibreOffice 42/42 clean) and found the Google-only part: w:line under lineRule=auto  |

## Why nothing moved, in this run's own words

> Stage C, class `18_displacement`. Google 49 of 244 clean, LibreOffice 81 of 244, page-count refusals 0 on both, snapshot CLEAR, .txt at its goal (243 of 244). One attempt this run — attempt 143 — built, converted, measured in Google on 61 documents, and REFUTED. Nothing landed; the engine is back at HEAD (`2b499e4bd64c16df`), 244 of 244 reconverted, `regress.py --check` PASS.
>
> **What this run tested, and why.** I started from the two documents closest to clean: `annual-review-2col-uneven-columns` (41/42, failing only 18_displacement) and `report-2col-table-spanning-both-columns` (46/47). The first is **clean in LibreOffice (42/42) and fails only in Google**, with a constant −4.24 pt median offset: 42 of 44 runs out against a budget of 3, worst −6.91 pt on the 22 pt title. A sub-agent decomposed it to 0.01 pt and found a term nobody had written down.
>
> **The law: LibreOffice clamps a proportional line spacing at 50 % (w:line 120) and Google does not.** Under `lineRule="auto"` the value of `w:line` is in 240ths of a line. The engine's floor line — the `b < 0` branch of the auto spacing emitter — writes `w:line = the pitch in twips`, so this document's header paragraphs carry `w:line="117"` (8.5 pt) and `w:line="82"` (7.5 pt). LibreOffice clamps both to 120 and lays 0.50 em; Google honours the fraction literally — 0.4875 and 0.3417 em — and lays the 7.5 pt line at 2.947 pt against LibreOffice's 4.312. Everything under that header stack then sits high in Google and only in Google. The Google-only part of the −4.24 is −1.49 pt; the rest (−2.48 at the first baseline, `w:pgMar/@w:top` 874 tw) is shared with LibreOffice, which is why LibreOffice is clean.
>
> I verified the clamp myself rather than taking it: rewriting that document's 117 and 82 to 120 and rendering both through `soffice` + PyMuPDF leaves **all 45 LibreOffice baselines identical to 0.00 pt**. The clamp is LibreOffice-neutral **by construction** — LO already applies it — which makes this a rare shape: a Google-only lever that needs no compensation on the secondary leg.
>
> **Attempt 143 — the clamp written into the docx.** `DocxWriter.java`, the `b < 0` branch: `lineOut = Math.max(lineOut, 120)`, gated `-Dp2w.autoClamp120`. Built engine `3f34aa200a118439`, 244 of 244 converted, **61 of 244** `word/document.xml` moved (12 of the 43 solo-18). All 61 measured in Google through `gcheck.py` (release `p2w-att143-autoclamp-02jan`, suffix `att143ac`, 61 of 61 scored, 0 unmeasured).
>
> **Result: the document it was built for cleared, and the arm is still a loss.** `annual-review-2col-uneven-columns` went 41/42 → **42/42**, n_out 42 → 1 against a budget of 3 — exactly as the decomposition predicted. But Google clean went **49 → 46** and page-count refusals went **0 → 3**. Three clean documents were lost (`315_gazette_notification` 42/42 → 41/42, `70_magazine_drop_cap_photo_caption` 42/42 → 41/42, `checkbox-mixed-07` 42/42 → 39/42) and three page-count refusals were added (`78_mixed_english_devanagari_line` 2 sheets for a 1-sheet source, `legal-pleading-us-01` 3 for 2, `script-tamil-01` 2 for 1).
>
> **The narrowing was tested on the bytes and also fails.** The pre-clamp values separate the gain from the six clean-arm losers almost perfectly: the gain is `[82, 117]`, and every loser is a hairline spacer — 9, 12, 13, 25, 60. A floor of 80 (clamp a real proportional line, never a spacing device) therefore excludes all six. But recensused across the 61 moved documents, 27 carry a value ≥ 80, and in the measured full arm **ten** of those 27 changed verdict: 1 clean gain (annual-review), 3 check gains (`406_passport_mrz_page`, `delivery-challan`, `gst-invoice-with-qr-code` each lost `26_text_overlap`) and **6 documents worse** — `12_stamp_across_page_break` (+18_displacement), `374_org_chart` (+59_shape_anchor), `382_architecture_diagram` (+59_shape_anchor), `46_chart_coloured_labels_body_text` (+23_line_pitch), `newsletter-3col-header-footer` (+23_line_pitch), `payslip-label-left-amount-right` (+47_margins). No docx-visible cut separates those six from the gain: `374_org_chart` is a single value, 100, and it loses; annual-review is 82 and 117 and it gains. Under OWNERSHIP 4d (no document gets worse) the arm does not land in either form.
>
> **Where the class stands.** The clamp is real, it is Google-only and LibreOffice-neutral by construction, and it is the first lever found in this class that costs nothing on the secondary leg. What blocks it is not the law but the engine's use of `w:line` as a twip measure of a pitch under `lineRule="auto"`, which conflates a pitch in twips with a fraction of a line. Attempt 89's construct (`w:line = 240 × pitchTw / (r_face × size × 20)`) is the same question asked in the right units; its record — unscoped 8 gains / 3 losses, scoped to `pitchEm >= 0.90 && size >= 10` — is what a next run should re-read before re-taking it with the clamp in hand. Written up in `FINDINGS/02JAN-LO-CLAMPS-PROPORTIONAL-LINE-SPACING-AT-50PCT-AND-GOOGLE-DOES-NOT-02JAN-fixer.md`.

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 14:21** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-03` | decompose the Google-only -4.24 pt offset on annual- | 19:43 | - | - |
| `18_dB-03` | does any docx-visible predicate separate the 6 clamp | 19:43 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 19:04 → running · 39 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 21 |
| Longest silence | **20.7 min** — from 19:06:09, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **35 min of 38 = 90%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **35 min** | `####################` |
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. 18_displacement: the LibreOffice leg is now measured and the rung is its carrier. A rung change that keeps script-tamil-01's 25_invisible_text is the open question - do NOT re-take attempt 123 unchanged. Do NOT extend attempt 138 to other tables (measured: same 4 documents). The 43 solo-18 Google documents have a measured compensation ceiling of 2 of 44 (73_marksheet landed, 303_discharge_summary left).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
