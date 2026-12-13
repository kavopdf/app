# P2W Fixer - Run Report

**14 Dec 2026 · slot 03:59 → running IST · 44 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9117** of 9932 (91.8%) on 228 documents |
| Check-instances still failing | **815** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - .txt age: measured 21.4 h ago vs nothing re-measures it on a schedule; restamped rows: 239 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (41 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.41%** — mean 6.71 → 14.66 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **0** of the 228 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **16** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:43 | **reverted** | None/None | autoEm arm: built the tree engine, converted all 16 refusals, ran -Dp2w.autoEm=1.18 (the measured Google line box) against the default 1.15. This document's judged sum moved 16465 -> 16406 - 59 twips |

## Why nothing moved, in this run's own words

> The atLeast arm is refuted, so this run did not re-run it. What it did instead was stop trusting
> the numbers the class is measured against, and two of them did not survive.
>
> FIRST: a HEAD control render of all 16 Google refusals, today, through Drive, with unique names and
> two separate suffixes. 13 of the 16 came back exactly as the store said, and all 13 are one-page
> documents Google lays as two - so the class is not a scattering of causes, it is one page that is one
> line too tall, thirteen times.
>
> SECOND: the other three did not come back the same. 041122-Account_Opening_Form rendered 14 pages
> today where the store held 12; Account_Opening_Form_Fillable_filled 14 against 12; Prakashan 19
> against 13. The document.xml inside yesterday's release asset and inside today's build is
> byte-identical (md5 d630223987a8ce25b04cfd80148501b8 and 036d731247242c7f0503c8fadd123ae4), so this is
> not a build difference and not a stale name: the same bytes rendered on two days give different page
> counts, and today's number repeated twice. Yesterday's "fresh" 12/12/13 is not more trustworthy than
> today's 14/14/19, and any arm measured against either is measuring the instrument.
>
> That is why the store's three counts were corrected by tool (pagecount-fix.py, with both renders and
> the md5 equality in the provenance) rather than left alone, and why the next measurement on those
> three is a repeatability test - render one of them three times in one slot - not another engine arm.
>
> THIRD, and this is the part that says where the next lever is: the judge/owed table for all 16, taken
> with -Dp2w.debugFlow=1 -Dp2w.debugBudget=1. It shows the rewrite landing 172 twips UNDER budget on
> 300_prescription_rx and Google still breaking the page; autoScopeTw reading total=0 on nine of the
> thirteen because the cell term is zeroed whenever the box term is zero; and the gaps already exhausted
> (FOOTERGAP gave=0 on 300 and 330, gave=1088 then no payment at all on price-list-2col). A page with no
> gap left cannot be shaved into fitting, so the next lever has to reduce the charge, not move a gap.
>
> The one arm built and measured was -Dp2w.autoEm=1.18, the measured Google line box against the default
> 1.15. It moves the judged sum the wrong way - 16664 to 16605, 59 twips - because the constant is
> consumed as pitch minus box. Reverted, with no Google render: the model's own number refuted it first.

### The run before this one said

>
>
>
>
>
>
> Nothing moved because the only lead on this class that had a measured Google win behind it — the
> `atLeast` reader-face-guard patch, which clears 6 Google refusals — turns out to move 47 percent of
> the ink on `script-devanagari-heavy-08`, and the ink gate refuses it. The interesting part is not
> that it failed; it is *why*, because the same "why" explains the five arms before it.
>
> Under `lineRule="atLeast"` LibreOffice places the baseline the face's descent above the bottom of
> the declared box; under `exact` it places it at the bottom. A box of `pitch` therefore advances by
> `pitch` in both forms but puts its text 6.7 pt higher, once per page. Measured by rendering both
> `.docx` and diffing every line's y: every delta is the same 6.7 pt and it does not accumulate. The
> construct preserves the pitch, which is what Google needed, and loses the baseline, which is what
> LibreOffice needed. That is a structural conflict, not a tuning error — and it is why replacing the
> PDF descriptor with a per-family table of the reader's real line height (the fix the previous slot
> asked for) changed the number not at all: 47.62 either way.
>
> Two defects made it worse than it had to be, and both are now fixed in a saved patch. The patch's
> own page-first lead — the one correction that would have put the page back where it belongs — is
> dead code: `ctx.newPage` is cleared 77 lines before the `spacing()` call that reads it, so the lead
> fired on 0 of the 153 documents the arm touches. And the lead's formula is `0.2 x pitch` where the
> quantity to give back is the face's descent, `0.4 x naturalEm x size`. With both fixed the arm is
> 19 documents worse instead of 20. Still refused, and I did not land it.
>
> The second attempt did not need a build. The previous finding names "partial payment on the band gap"
> as the next thing to try on `bus-timetable` and `price-list-right-aligned`; the engine's own debug
> budget says their band-placement gaps are 414 and 1898 twips against 4224 and 6128 owed. Ten and
> thirty-one percent. Even `min(gap, debt)` leaves the page over. Those two documents are not waiting on
> the band gap, and a future run does not have to build that arm to find out.

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **21.4 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 03:59 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 26 |
| Longest silence | **43.0 min** — from 04:00:19, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **43 min of 44 = 97%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **43 min** | `#####################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 239 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 16, LibreOffice refused 7. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## The stage, the two refusal counts, and what landed

| | |
|---|---:|
| **STAGE** | **A - refusals are not zero, so `[page-count]` rows are the only work** |
| **Google refused** | **16** of 244 (`gverify.py --report`) |
| **LibreOffice refused** | **7** of 244 (`benchmarks/gverify-lo`) |
| Google, pass every check offered | **13** of 244 verified |
| LibreOffice, pass every check offered | **66** of the 228 scored documents |
| Patches in hand that landed | **0** |
| Rows closed | **0** |
| Attempts | **1** - `page-count:363_warranty_card`, attempt 3 of 5 |

Google is the number that matters; LibreOffice is the second gate and is reported beside it, never
alone. Neither moved this run.

**Landed, all measured and committed in this run:**

1. A HEAD control render of **all 16** Google refusals through Drive (`gpage.py`, unique names, two
   suffixes, release `p2w-head16-14dec-fixer`). **13 of 16 agree with the store exactly**, and every
   one of those 13 is a one-page document Google lays as two.
2. The other three do not agree, and they are the **same bytes**: the `word/document.xml` inside
   yesterday's release asset and inside today's build are byte-identical (`d630223987a8ce25b04cfd80148501b8`
   for `041122-Account_Opening_Form`, `036d731247242c7f0503c8fadd123ae4` for
   `Prakashan_Print_Fidelity_Handbook`). Same bytes, 12/12/13 yesterday, 14/14/19 today twice. The
   Google page count on those three is **not reproducible across days**, and no arm can be measured
   on them until that is settled.
3. The store's three stale counts were corrected **by tool** (`pagecount-fix.py`, both renders and the
   md5 equality written into the provenance): 12 -> 14, 12 -> 14, 13 -> 19. The verdict does not move;
   all three stay refused, and the correction makes the defect look larger, not smaller.
4. The judge/owed table for all 16 is on disk, with the four facts it settles: the rewrite lands 172
   twips under budget and Google still breaks the page; `autoScopeTw` reads `total=0` on nine of the
   thirteen; the gaps are already exhausted so a wider scope pays nothing; and two of the sixteen are
   not this mechanism at all.

**What remains:** the same 16 refusals, now with a measured map. Thirteen are one line short on a page
with no gap left to pay with, so the next lever must **reduce the charge**, not shave a gap. Three
cannot be measured reliably until the render is shown to be repeatable - that test is three renders of
one document in one slot, and it comes before any engine edit.

**Run time:** slot claimed 03:59 IST, released after 44 minutes of work.
