# P2W Fixer - Run Report

**18 Dec 2026 · slot 19:21 → 20:06 IST · 45 min**

## The stage, and the two numbers that decide it

**STAGE A** — refusals are not zero on both renderers, so `[page-count]` is the only legal row and
nothing else may run.

| | refused (page count) | pass every check offered |
|:--|--:|--:|
| **Google Docs — PRIMARY** | **3 of 244** | **13 of 244** |
| **LibreOffice — SECONDARY** | **0 of 244** | 68 of 244 (`gverify.py --matrix`) |

Both halves are current on the engine in the tree, `4c4ab5349244b4f2`, 244 of 244 rows. The three
Google refusals are `041122-Account_Opening_Form` (12 pages for 9),
`Account_Opening_Form_Fillable_filled` (12 for 9) and `Prakashan_Print_Fidelity_Handbook` (11 for 10).

**Slot:** the `:50` run claimed at 13:23 UTC and its last heartbeat was 67 minutes old against
`CLAIM_STALE_MIN = 45`. Forced release with the reason in `BLOCKERS.md`, then claimed. It had landed
one patch (same-baseline fragments, `eq-matrix-05` 2 -> 1) and left the Google leg of the other 19
documents it touched unmeasured; that debt is open and is named under "what remains".

**Patches in hand:** `bc80d4973` — `tools/p2w-bench/pgcharge.py` (the measurement),
`fold-zeroparas.py` (committed, NOT wired into `corpus-convert.py`: arm 3 cost a document a sheet),
the finding, and four attempt records. `f33338808` — both agents' findings. **Nothing landed on the
engine** — `DocxWriter.java` is at HEAD. `regress.py --check` PASS, `regress-txt-gate.sh` PASS.

**Rows closed: 0.** `[page-count]` taken four times, now 180 attempts. Pending untouched at 203;
Stage A forbids taking it.

## The charge, measured — the number this repo had been guessing at

`pgfloor.py`'s own docstring: *"the per-paragraph charge Google actually applies is the single
unknown behind every page-count arm in this repo, and nothing has measured it directly."*
`pgcharge.py`, written this run, measures it in one Drive round trip a probe: N identical
paragraphs, then one `MARK` paragraph, and the MARK's own y is N x the charge.

| probe | N=0 | N=100 | N=300 | charge |
|:--|--:|--:|--:|--:|
| empty paragraph, hairline `w:line`, nothing inside | 9.71 | 284.37 | 833.68 | **2.7466 pt** |
| the engine's own carrier (one anchored drawing) | 9.71 | 284.37 | 833.68 | **2.7466 pt** |
| 1 pt text run, hairline `w:line` | 9.71 | 284.37 | 833.68 | **2.7466 pt** |

By run size: 1 / 4 / 6 / 10 / 20 pt -> 2.7466 / 4.8828 / 7.3242 / 12.2070 / 24.4141 pt. A 1 pt run
with `w:before` = 5 pt -> 7.7466 = 5 + 2.7466, so `w:before` adds on top.

**Google advances `w:before + 1.2207 x size`, floored at a 2.25 pt run, and ignores `w:line`
completely.** LibreOffice advances `w:before + w:line`. The engine writes `before = pitch - hairline`
and `line = 1 tw`, so every line is 2.7466 pt too tall in Google — 552 paragraphs on `041122` alone,
1 516 pt of growth on an 842 pt sheet.

## Attempts — four, all on `[page-count]`, all measured through Drive, all reverted

| # | arm | 041122 | twin | Prakashan | verdict |
|--:|:--|--:|--:|--:|:--|
| — | HEAD control (`armA-18dec-relay`, suffix `relayA1`) | 12 | 12 | 11 | reproduces the store |
| 1 | `sz=2` on the 172 paragraph marks that state no size | 12 | 12 | 11 | **no effect** — Google's laid height 9262.0 pt both sides |
| 2 | `-Dp2w.lineRule=auto` | 12 | — | — | **no effect** against a no-flag control also at 12 |
| 3 | delete the 378 paragraphs that declare 0.05 pt and draw nothing | 12 | 12 | **12** | neutral on two, **one sheet worse** on Prakashan |
| 4 | write the measured charge into `w:line` (`chargeinline`) | 12 | 12 | 11 | no page moved; pages 7-10 got **taller** |

Arm 3 broke `Prakashan` because its last page ends at 818.9 of 842.0 pt: 27 pt off the pages above it
moved a `cantSplit` row across a boundary. Arm 4 is right in the body and wrong inside a `w:tc`,
where the row's own `w:trHeight` governs — 55 tw of `w:line` replaced 1 tw and every
`hRule="atLeast"` row grew by it (pages 7-10 of the pair: `686.6 -> 839.3`, `434.4 -> 696.0`).
**Body-only scoping is the untested remainder and the next run's first job.**

## What remains

1. Arm 4 scoped to body flow lines only — the one arm whose mechanism is measured and whose
   LibreOffice output is identical by construction.
2. `Prakashan` is 23 pt from fitting — the cheapest of the three, and the one this run broke.
3. The `:50` run's debt: the Google 42-check leg of the 19 documents its merge touched.



## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 44 documents |
| 3 or more | 135 documents |

## Progress

| Check-instances passing | **9693** of 10498 (92.3%) on 241 documents |
| Check-instances still failing | **805** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify engines: 1 engine over the 24 row(s) that are not this tree's document vs 220 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; gate snapshot: taken 2026-12-07 17:06 (267 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.56%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **241** re-measured on this engine - **0** of the 241 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **3** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:40 | **reverted** | 0/4 | ARM 1 REVERTED - the paragraph mark's own size. 172 empty hairline paragraphs on 041122 carry no w:rPr in pPr, so the mark inherits TableText 10 pt while the paragraph declares 0.05 pt. Writing sz=2 into all 172 (172/194/9 on the three): 041122 12 -> 12, its twin 12 -> 12, Prakashan 11 -> 11 (tag ar |
| 19:50 | **reverted** | 0/4 | ARM 2 REVERTED - -Dp2w.lineRule=auto, documented 08 Dec as clearing 8 of 10 refused documents. On 041122 12 -> 12 (tag armE-18dec-relay, suffix relayE1) against a no-flag control converted from the same tree at 12 (tag armD-18dec-relay, suffix relayD1). The 08 Dec set is not this set. |
| 20:00 | **reverted** | 0/4 | ARM 3 REVERTED - fold-zeroparas.py deletes the paragraphs that declare 0.05 pt and draw nothing. 173/195/10 paragraphs on the three, 475 pt of measured pure charge on 041122: 12 -> 12, 12 -> 12, and Prakashan 11 -> 12 (WORSE - its last page ends at 818.9 of 842.0 pt, so 27 pt off the pages above mov |
| 20:10 | **reverted** | 0/4 | ARM 4 REVERTED - write the measured charge into w:line (chargeinline). w:line is what LibreOffice advances by and Google ignores, so setting it to round(1.2207*max(2.25,size)*20) tw and before = pitch - that makes both readers advance the pitch and leaves LibreOffice byte-identical by construction.  |

## Why nothing moved, in this run's own words

> The number every page-count arm in this repo rests on had never been measured, and this run
> measured it: Google advances w:before + 1.2207 x size, floored at a 2.25 pt run, and ignores
> w:line completely. That is 2.7466 pt a paragraph on this engine's own 1 pt carrier, on an empty
> paragraph and on a 1 pt text run alike - three different paragraph shapes, identical to four
> decimal places.
>
> So the three refusals are not three defects. 552 paragraphs of 041122 are written at w:line="1"
> with the whole pitch in w:before; LibreOffice advances the pitch and Google advances the pitch
> plus 2.7466 pt, which is 1516 pt of growth on an 842 pt sheet. The documents overflow by roughly
> what that arithmetic says they overflow by.
>
> Four arms, and none of them moved a page. The first two are the ones that looked obvious - give
> the paragraph mark its own size, and stop writing lineRule="exact" - and both are now refuted by
> a number rather than by an opinion. The third deleted 378 paragraphs that declare no height and
> draw nothing, which is 475 pt of measured pure waste on 041122, and it bought Prakashan an extra
> sheet: that document's last page ends at 818.9 of 842.0 pt, so 27 pt off the pages above it moved
> a cantSplit row across a boundary. Shorter is not safer here. Any argument of the form "this can
> only reduce the height" is true and does not predict the page count.
>
> The fourth arm is the one with a mechanism: write the measured charge into w:line, so both readers
> advance the pitch and LibreOffice's own output is identical by construction. It is right in the
> body and wrong inside a w:tc, where the row's own w:trHeight governs and 55 tw of w:line replaced
> 1 tw and every hRule="atLeast" row grew by it - pages 7 to 10 of the 041122 pair went from 686 and
> 434 pt of content to 839 and 696. The rule is not wrong, its scope is. Body-only is the untested
> remainder and it is the next run's first job.
>
> Nothing landed on the engine, deliberately. The one change that had a mechanism was measurably
> worse on the documents it was meant to fix, and an unmeasured engine change is what this pipeline
> keeps paying for. What landed is the measurement, the tool that reproduces it in one Drive round
> trip, and four refutations with numbers attached - so that the next arm can be built on 2.7466 pt
> instead of on a guess at it.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Account form page count` | Explore | 20:06 | - | not recorded |
| `Prakashan page count` | Explore | 20:06 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 19:21 → 20:06 · 45 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 42 |
| Longest silence | **31.1 min** — from 19:33:05, after `relay: verifying two page-count hypotheses in DocxWriter` |
| Silences over 2 min | 4 |
| Time with no tool call | **42 min of 45 = 94%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **31 min** | `#################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 203 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A, AND THE NUMBER IS STILL 4 (Google 4 refused / LibreOffice 0, all 244 current on 4c4ab5349244b4f2). TWO ARMS WERE MEASURED THROUGH DRIVE THIS RUN AND BOTH ARE WORSE - DO NOT REBUILD THEM: hRule=exact on the ruled/recut rows gives 14/14/19/2, and removing w:cantSplit from the same rows gives 14/14/19/2, against a base of 12/12/11/2 (attempts 168, 169). The exact numbers reproduce attempt 148, which already ran that family at 08:22 today. The 1.158 em Google line floor was confirmed a fourth time on seven purpose-built documents (70 paragraphs declared at 0.65 pt still take 2 pages; 57 take 1, 58 take 2; at 20 pt, 32 already overflow) - it is a CONFIRMATION of FINDINGS/18DEC-GOOGLES-LINE-BOX-IS-1-158-EM-MEASURED-... and not a discovery. WHAT IS ACTUALLY LEFT, read from the record: eq-matrix-05 has seven measured clearing arms and every one either creates a new refusal or costs the pixel leg (lineRule=auto puts 300_prescription_rx on 2 pages; autoBox=advance takes the corpus 4 -> 20 refused; the 240pt w:before shave costs eq-matrix share5 23.67 -> 38.79) - so its page count is KNOWN and the blocker is the new refusal, not the count. The same-baseline fragment merge is NOT the next lever: it clears eq-matrix 2->1 four times and has been refused four times (12 Dec 4 LO regressions; 13 Dec LO share5 25.48->42.20; 18 Dec 29 documents failing more of Google's 42 checks; 16 Dec spec only). The open question is the CHARGE MODEL, not the constant: attempt 148 replaced GOOGLE_LINE_EM 1.18 with the measured 1.158 and made all three forms worse. Full numbers and every source: FINDINGS/18DEC-GOOGLES-LINE-FLOOR-IS-1.16x-THE-FONT-AND-TWO-ROW-ARMS-ARE-WORSE-18DEC-relay.md

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
