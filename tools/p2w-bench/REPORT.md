# Fixer report - 2026-12-12 23:17

```
# P2W Fixer - Run Report

**12 Dec 2026 · slot 23:17 → running IST · 26 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 39 documents |
| 3 or more | 140 documents |

## Progress

| Check-instances passing | **8946** of 9749 (91.8%) on 224 documents |
| Check-instances still failing | **803** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 11.4 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.01%** — mean 6.71 → 14.64 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **224** re-measured on this engine - **0** of the 224 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **20** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:39 | **reverted** | 0/0 | the body-gap arm's double-counted Google excess made it unable to fire; fixed and it fires, and at 2400 it clears 300_prescription_rx and 341_shipping_manifest through Drive, but it changes 72 of 244 |
| 23:55 | **reverted** | 0/0 | JUDGED SLACK DOUBLE-COUNT. The BODYGAP arm read pageBudgetTw - (writtenTw + googleExtraTwSeen) AFTER the rewrite had already put Google's excess into writtenTw, so on every rewritten page the slack came out deeply negative and the arm returned. Measured with -Dp2w.debugFlow=1: 300_prescription_rx AU |

## Why nothing moved, in this run's own words

> The refusal count did not move because the one arm that can pay this class was unreachable by
> arithmetic, and once it was reached the only size that clears a page is the size already measured to
> displace 40 documents.
>
> **1. The defect, measured.** The body-gap arm exists for exactly this class: it pays the known Google
> undercount (`GOOGLE_UNDERCOUNT_TW` = 1531 twips) out of the page's own gaps. It read its slack as
> `pageBudgetTw - (writtenTw + googleExtraTwSeen)` - but `writtenTw` had already been assigned `autoTw`
> by the rewrite above it, and `autoTw` is the page's height *with* Google's line boxes in it, while
> the same block then zeroes `ctx.googleExtraTw`. On `300_prescription_rx`, `-Dp2w.debugFlow=1` prints
> `AUTOPAGE auto=16664 extra=2751 budget=16836`, so the true slack is +172 and the arm read -2579 and
> returned. Nine of the seventeen +1-page refusals are in that state. Its subject was wrong too:
> `shaveLastBodyGap()` reads the *second-to-last* `w:before`, which on these pages is ordinary line
> spacing (31 twips on `300_prescription_rx`), not the footer-scale pin that has the room.
> `shaveGapThatCanPay()` already existed and is the right subject.
>
> **2. Fixed, it fires - and at 1531 it buys nothing.** With the double-count removed and
> `shaveGapThatCanPay()` as the subject, the arm fires on 7 pages of the 17. Four real Drive round
> trips (upload -> `GOOGLEDRIVE_CREATE_FILE` as a Google Doc -> export PDF -> page count) say all four
> are still 2 pages: `300_prescription_rx` page 1 ink 768.5 of 841.9 with the two-line disclaimer still
> on sheet 2, `341_shipping_manifest` 469.2 of 595.2 with its 122 pt trailing pin 8 pt too tall,
> `330_cad_drawing_sheet` already full at 593.9 of 595.2, `price-list-right-aligned-amounts` 831.6.
>
> **3. At 2400 it clears two - and changes 72 documents.** `BODY_GAP_TARGET_TW` = 2400 (the number the
> 12 Dec reserve sweep measured on this document: 2000 -> 2 pages, 2400 -> 1). Three more round trips:
> `300_prescription_rx` 2 -> **1** (ink 820.8), `341_shipping_manifest` 2 -> **1** (564.9 of 595.2),
> `price-list-right-aligned-amounts` still 2. The 820.8 is byte-for-byte the number the refused
> `fitreserve=2400` sweep produced, which is the tell: at this size the arm *is* that sweep. The corpus
> diff confirms it without Drive - a full `ConvertAll` of 244 against the corpus `pod-prep` built from
> HEAD shows **72 of 244 `word/document.xml` changed**, because `shaveGapThatCanPay` is not a
> refused-page test: it matches any page within 2400 twips of the paper that carries a footer-scale gap,
> and 65 such pages belong to documents Google already renders correctly. Shaving their trailing pin
> moves that block up by up to 120 pt. Two pages bought with 72 documents displaced is the trade
> `OWNERSHIP.md` §5 forbids, so the change was reverted whole and the tree rebuilt to
> `30b5fab92ee3657c` - verified by fingerprint and by the absence of any `BODYGAP` line on a fresh
> conversion.
>
> **4. Two things settled for the next run.** The size is not the lever: every reserve that clears a
> page moves the page's trailing block, and the trailing block is what Google pushes to the next sheet -
> the reserve and the shave are one knob at two settings and both are now swept. The next arm is *where*
> that block is written: `footPart()` already turns a running foot into a section footer, but only for a
> one-page document (`DocxWriter.java:2589`), and on `300_prescription_rx` the disclaimer is still a
> body paragraph with `w:before="1371"` that Google can push - and does. A block written as a section
> footer cannot create a sheet. Also measured and refuted this run: `<w:docGrid>` is not Google's
> height - stripping it from `eq-matrix-05` and pushing it through Drive gives 2 pages and the identical
> ink at 841.2.
>
> Everything is written up in
> `FINDINGS/BODYGAP-DOUBLE-COUNT-AND-THE-SIZE-THAT-DISPLACES-12DEC-relay.md`.

### The run before this one said

> The refusal count did not move because the one row this run was given - `page-count:390_wide_data_appendix`, the first page-count row with zero attempts - was measured end to end, live through Drive, and the arm its own guidance points at cannot reach it.
>
> 1. **What the surplus sheet carries, measured not inferred.** The document was put through Drive
> (upload -> `GOOGLEDRIVE_CREATE_FILE` as `application/vnd.google-apps.document` -> export PDF).
> Google draws 2 pages. Page 2 carries 188 characters: the page's last two lines, `Units: ...` and
> `Below detection limit ...`, at y 544.7 and 556.7 - exactly the source's own y. Page 1's lowest
> ink is 360.4 pt of a 595.3 pt sheet. **The sheet is 60 percent full and the document is refused
> anyway**, so this is not a page that overflows by a hair and it is not a footer, a trailing empty
> paragraph or a stray break.
>
> 2. **The mechanism, in the writer's own numbers.** `-Dp2w.debugBudget=1` gives
> `written=11227 flow=11227 extra=727 pinned=1311 cellGrow=2280 budget=11904`. The model ends the
> page at 561.35 pt and is right. Every cell paragraph is `w:before="202" w:line="7"
> w:lineRule="exact"`; LibreOffice honours `exact` and the row holds at its `w:trHeight
> w:val="260" hRule="atLeast"`, Google does not implement `exact` and charges its own line box on
> top of `before`, so 19 rows lay about 73 pt lower and the 257.65 pt positioning gap after the
> table - spent in full because `inFootBand()` is true - runs past the foot of the sheet.
>
> 3. **The arm, built and measured, and why it cannot fire.** The row's guidance says the next arm is
> to correct the height the page is judged against, not to rewrite the page. The patch: in
> `flowFromBox`'s `afterTablePt` branch, clamp the positioning gap so
> `flowTw + cellGrowTw + beforeTw + lineTw <= budgetTw`. It compiles and builds. It does not fire:
> the emitted gap is still `w:before="5153"`, byte for byte HEAD's, because `ctx.cellGrowTw` is
> zero at that paragraph - the page is already an auto page and the rewrite zeroes `cellGrowTw` at
> `DocxWriter.java:2181` before writing it again. The 2280 twips belong to the first, measuring
> pass and are gone by placement time. Reverted and rebuilt; the tree is exactly as measured.
>
> No engine change was committed, and that was verified rather than assumed: the verdict is stamped
> per engine, so any engine commit resets all 244 Google verdicts to unmeasured at once, and
> OWNERSHIP 4b forbids landing a change that leaves the tree unmeasured. The tree is left exactly as
> it was measured: 244 of 244 on `30b5fab92ee3657c`.
>
> The finding is written up in
> `FINDINGS/PAGECOUNT-390-THE-SURPLUS-SHEET-CARRIES-THE-TWO-FOOTNOTES-12DEC-fixer.md`, including the
> one arm this leaves - carry the Google cell excess across the page rewrite in a field that `:2181`
> does not reset - so the next run does not have to find it again.

Accounts share 19% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **11.4 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 23:17 → running · 26 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 40 |
| Longest silence | **10.8 min** — from 23:18:46, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **18 min of 23 = 81%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **7 min** | `#######` |
| fix - diagnose and change the engine | **3 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `##########` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 242 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
