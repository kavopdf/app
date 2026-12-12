# P2W Fixer - Run Report

**13 Dec 2026 · slot 02:19 → running IST · 58 min**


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
| **Self-check** | **1 disagreement(s)** - .txt age: measured 15.0 h ago vs nothing re-measures it on a schedule |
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
| The rotation says | `18_displacement` - the run chose `page-count:363_warranty_card` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:16 | **lead** | 2/244 | guard pinned at its own box (GUARD_BOX_EM 1.15) + AUTO_LINE_EM 1.45: Google refused 20->18 (363_warranty_card 2->1, 59_landscape 3->2), LibreOffice 7->6 (newspaper-2col 2->1), 0 worse on either render |

## Why nothing moved, in this run's own words

> The row was not the wrong row and the arm was not refuted - **the arm worked and the slot ran out of
> the measurement that landing it needs.**
>
> `363_warranty_card` is 1 page in the source, 1 in LibreOffice and 2 in Google, and the hand-off from
> the 21:25 run said why: a bigger auto box makes the rewritten page's own sum legitimately shorter and
> the abandon guard reads that as "the rewrite paid nothing", so the correct rewrite is thrown away.
> That diagnosis was right. Pinning the guard's discriminator at its own constant and raising the box to
> 1.45 clears `363_warranty_card` 2 -> 1 and `59_landscape_mixed_portrait` 3 -> 2 in Google and
> `newspaper-2col-fullwidth-headline` 2 -> 1 in LibreOffice, with **0 documents worse on either
> renderer**, measured on all 244 both ways. The eleven documents the 21:25 run measured as broken are
> all still correct, because their rewrites are no longer abandoned.
>
> What stopped it is the price of an engine commit, not the arm: `regress.py --check` will not pass a
> tree whose 243 documents have not been re-scored on the new engine, and that re-score is ~43 minutes of
> `score-slice.py` plus a full `gverify.py` Google leg. This slot spent its measuring budget on the two
> 185-document Drive renders that prove the arm, and had 58 minutes.
>
> Two smaller things are also true and neither is a reason not to land it. `google_safe.py` records a
> one-instance rise of a construct Google ignores in two documents that are refused before and after
> with the same page count on both renderers - `w:before-after-pagebreak` 8 -> 9 in
> `Prakashan_Print_Fidelity_Handbook`, `w:before-any` 117 -> 118 in `newsletter-3col-header-footer`.
> And the first draft of the guard patch had a real bug - the floor test ran before the first-line
> bonus, so it would have abandoned rewrites HEAD keeps - which an audit caught and which was fixed
> before a single document was measured.
>
> The slot itself was taken from a holder that had finished and not released: its `LAST-MESSAGE.md` was
> committed at 20:32:11Z and its last beacon is 20:11:54Z, so it was released with `--force` on that
> evidence rather than left to block the next two fires.

### The run before this one said

> Three arms on the page-count class, all measured through Drive over the 20 documents Google refuses,
> and none of them landed on the engine. Two failed outright. The third cleared four documents and
> broke two, and breaking two is not a trade this pipeline is allowed to make.
>
> **The first arm is refuted by its own arithmetic.** The per-page rewrite writes a rewritten page's
> flow with `lineRule="auto"` and left its table cells on the hairline; making the cells auto took
> `cellGrow` from 3308 to 0 on `320_balance_sheet_statutory`, the page's own sum then fitted with 828
> twips to spare, and Google still answered two pages. A cell's paragraph box cannot shrink a row that
> `w:trHeight w:hRule="atLeast"` has pinned, and that is the whole of why the line box is the wrong
> lever on a table page.
>
> **The second arm is not a result, it is a lesson about the instrument.** `refresh-google.py` resolves
> a stem with `GOOGLEDRIVE_FIND_FILE(...) -> fs[0]` and the staging folder is never emptied, so a
> second upload under the same name is never rendered. Three different engine builds were uploaded
> under the same 20 names and all three reported 19 / 21 / 4 / 3 / 3 - the first upload. Two constructs
> came within one line of being recorded as refuted having never been rendered. `gpage.py` is now the
> tool for this: unique name per arm, export exactly that, delete only its own copies.
>
> **The third arm found the defect and then paid for it twice.** On `320_balance_sheet_statutory` the
> source draws its last body line at 560.3 pt of an 842 pt sheet and its signature band at 746.2 - a
> 186 pt gap. The engine wrote `w:before="6847"`, 342 pt, because its own flow sum puts the last body
> line at 404 pt: the table's rows grow in the renderer by `cellGrowTw` (3507 twips) and the model does
> not know it. LibreOffice clamps a space-before that would overflow the sheet and lays the band at
> 751, one page. Google does not clamp; it moves the paragraph to sheet 2, and sheet 2 carries three
> blocks of signature text while sheet 1 has 282 pt of empty paper. That is the refusal, whole.
> `shaveLastGap` was handed that debt and gave back 199 twips, because the last `w:before` on the page
> is the gap between the two signature lines, not the gap that places the band.
>
> Shaving the gap that places the band cleared four refusals - 320, 341, 360 and 390, all from two
> pages to one - and made two scored documents worse, `25_signature_block_underscores_txtpos` and
> `301_lab_report_panel`, one page to two. The mechanism is the squeeze ladder, not the shave: the
> shave takes the page's sum under budget, which skips the squeeze on a page that was written scaled to
> fit, and the unscaled page spills. The patch and its numbers are on branch
> `fixer/page-count-band-gap-13dec`, and the next attempt should scope the shave to the first paragraph
> after the page's last `</w:tbl>` and re-measure those two documents first.
>
> The whole corpus was converted twice, once with HEAD and once with the arm, and `word/document.xml`
> hashed: 27 of 244 differ and the other 217 are byte-identical, so the two regressions could not hide
> in a document nobody rendered.
>
>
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
>
>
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
>
> Accounts share 19% of their significant words - a different account (the cut is 50%).
>
> Accounts share 21% of their significant words - a different account (the cut is 50%).

Accounts share 11% of their significant words - a different account (the cut is 50%).

## Which stage, and the two numbers that decide it

**STAGE A.** `pagecount.py` on the engine in the tree (`30b5fab92ee3657c`) printed:

    Google refused 20, LibreOffice refused 7, refused by both 4, Google-only 16

Both above zero, so the only row this slot could take was `[page-count]`, and it took the one the
12 Dec 21:25 hand-off named: **the guard, not the box**.

## The arm, and what it measured

One change, three parts, saved whole as `PATCHES/auto-box-1.45-guard-pinned.patch`: `GUARD_BOX_EM`
(new, `p2w.guardEm`, default 1.15) so the rewrite-abandon guard is judged at its own box instead of
the box the page is written with; the abandon branch now restores the counters the rewrite pass
consumed; `AUTO_LINE_EM` default 1.15 -> 1.45.

| Measured on all 244, both renderers | HEAD | 1.45 + pinned guard |
|---|---:|---:|
| **Google refused** | **20** | **18** |
| **LibreOffice refused** | **7** | **6** |
| documents worse, either renderer | - | **0** |

Google: `363_warranty_card` 2 -> 1 and `59_landscape_mixed_portrait` 3 -> 2. LibreOffice:
`newspaper-2col-fullwidth-headline` 2 -> 1. 185 of 244 documents changed; all 185 were rendered
through Drive **at both builds** and through `soffice` **at both builds**, 0 failures each way, and
the other 59 are byte-identical so they cannot move. At the default box the patch is a byte no-op:
**244 of 244 `word/document.xml` identical to HEAD**, which is what makes the difference the box and
not the guard.

## Patches in hand, and which landed

**One in hand, none landed.** `regress.py --check` refused it twice over: `google-leg` and `lo-leg`
both BLIND, because an engine change needs 243 documents re-scored on the new engine (~43 min of
`score-slice.py`) plus the Google check table re-measured; and `google_safe.py` recording the two
one-instance rises named in the reasoning above. The tree was returned to HEAD and the corpus
reconverted on HEAD's engine, so the numbers in the tables above are the tree's numbers, not the
arm's. The commit that landed carries the finding, the patch and the attempt - not the engine.

## What remains

Apply the patch to a clean tree, `score-slice.py` to DONE, `rank.py`, `gverify.py` for the Google leg,
then `regress.py --check`; if the only refusal left is those two one-instance rises, re-stamp
`google_safe.py --corpus --mark --reason` naming
`FINDINGS/GUARD-PINNED-1.45-CLEARS-2-GOOGLE-1-LO-13DEC-relay.md`. Expect **Google 18, LibreOffice 6**
after that commit. If the re-measure does not reproduce the two fixes, the finding is wrong and its
numbers are what to check it against.

## Two defects this run hit and did not fix

* `round.py --heartbeat` sweeps the **whole working tree** into a `beacon: fixer beat` commit and
  pushes it. It committed this run's `FINDINGS` file and `PATCHES` patch inside a beacon commit before
  they had been reviewed or gated. A heartbeat must stage nothing but its own state.
* `fixer_started` was re-stamped 21:46:49Z during a mid-run `git pull --rebase`, so `runclock.py`
  printed "claimed 21:46, elapsed 0 min" for a run that had been working 57 minutes - the same
  understatement `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md` records, reached
  by a pull rather than a claim.


## The txt

| | |
|:--|:--|
| Measured | **15.0 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 02:19 → running · 58 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 67 |
| Longest silence | **29.3 min** — from 02:35:06, after `corpus-slice: 20 of 201 converted` |
| Silences over 2 min | 4 |
| Time with no tool call | **48 min of 57 = 83%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **2 min** | `#` |
| fix - diagnose and change the engine | **5 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **47 min** | `##################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `fixer released (forced)`
- `dead claim cleared by force release`
- `measuring 185 changed documents through Drive at patched-guard 1.45`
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

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
