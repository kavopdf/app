# P2W Fixer - Run Report

**31 Dec 2026 · slot 09:02 → 09:46 IST · 43 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **44** |
| **Clean - every check offered, derived by truthnow.py** | **44** of 244 |
| Engine the count describes | 9a9320bcf5d05b07 |
| Age of that measurement | 5 min |
| Clean across **all** engines | **44** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 102 documents |

## This run

**Stage C — new document fixing.** Google refused **0** of 244, LibreOffice refused **0** of 244;
`snapshot.py` CLEAR (68 frozen, 0 still open). `.txt` 243 of 244 (its own goal). Engine
`9a9320bcf5d05b07`.

**Patches in hand:** one attempt on `18_displacement` (attempt 92, refuted and reverted, 8 of 244
documents moved and measured in Google and LibreOffice), one Stage D fix in `round.py` (the claim
now survives a ROUND.json conflict with a moved origin — landed), one store repair (4 `scan-*`
records re-measured — landed). **Rows closed:** 0 (Stage C; no frozen row was open).
**Sub-agents:** 2 (`334 dated-gap mechanism`, `spacer fold below 301`).

## Progress

| Check-instances passing | **9920** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **719** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **44** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **44** of those 44 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 334 dated-gap me, spacer fold belo - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (89 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.50%** — mean 6.71 → 14.67 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **44** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:33 | **reverted** | 8/244 | attempt 92 (31 Dec, this run): THE DEJAVU FACES ON THE FLOOR LINE. Attempt 89's fractional auto-floor line was scoped to Arial/Times New Roman (1.1499 em). autoFloorFaceEm widened to DejaVuSans 1.215 and DejaVuSerif 1.2002 (both measured Google boxes), same guards (pitch 0.90-1.15 em, size >= 10 pt) |

## Why nothing moved, in this run's own words

> One attempt, on `18_displacement` (47 documents fail only that check in Google), and it was
> refuted; one pipeline fix in Stage D; one store repair.
>
> **Attempt 92 (reverted).** Attempt 89 landed the fractional auto-floor line for Arial and Times New
> Roman only (1.1499 em). Attempt 92 widened `autoFloorFaceEm` to the two DejaVu faces whose Google
> line box is measured (DejaVuSans 1.215 em, DejaVuSerif 1.2002 em), same guards (pitch 0.90-1.15 em,
> size >= 10 pt), with a correction bound relative to the pitch (25 %) because the Arial 20-twip bound
> excludes every DejaVu line (the correction there is 12/(r*size) of the pitch: 24 % at 13 pt).
>
> 8 of 244 `word/document.xml` moved, all 8 rendered in Google and LibreOffice. `361_product_catalogue_grid`
> went 40/42 -> 41/42 with `18_displacement` n_out 32 -> 0 — the whole displacement was that one floor
> line — but it gained `27_text_off_page`; `375_attendance_register` 44/47 -> 43/47 and
> `390_wide_data_appendix` 44/47 -> 42/47 also gained `27_text_off_page` (390 also `59_shape_anchor`).
> `341` n_out 274 -> 284. Google clean 44 -> 44, refused 0/0. The 24 % shrink of the line box compresses
> the page enough to push text past the paper. Reverted in full: engine `9a9320bcf5d05b07` rebuilt,
> 244 reconverted, store restored, `regress.py --check` PASS.
>
> **Stage D (landed).** `round.py --claim-fixer` stood down on a FREE slot at 09:04 IST because origin
> had moved ROUND.json (the release commit before it rewrote `fixer_started` and `fixer_last_beat`):
> the retry's `git rebase origin/main` conflicted on ROUND.json and aborted, and the fallback
> `pull --rebase` conflicted again. Fixed: abort the failed rebase, take origin's ROUND.json, put this
> run's claim stamp back on top, reset onto origin/main, re-attach `main` (a detached HEAD made
> `git push origin main` push the old branch), commit and push. Also fixed: `git add -- <list>` staged
> nothing when one name was absent (PROGRESS.md is absent). Tested in a throwaway clone against a
> local bare remote: claim now succeeds against a moved origin.
>
> **Store repair.** The `gverify` cron (c66db572c) stamped one docxml (2578c1fe) on all four `scan-*`
> documents, which is not this tree's build; they dropped out of "verified" and Google clean read
> 40 of 240. Re-measured through Google (release `p2w-att92-scanfix-31dec`): all four 41/41. Google
> clean back to 44 of 244 verified.
>
> **Sub-agents (2).** `SPACER-FOLD-BELOW-301.md`: no docx-visible predicate separates
> `29_dot_leaders_txtpos` from the three fold losers (eq-fraction-03, form16-part-b,
> table-with-no-header-row) — the gap is the only cut with a mechanism, so the landed 301-twip floor
> stands. `334-DATED-GAP-MECHANISM.md`: 334's gap solve is correct (5644 tw); the emitted 4938 tw is a
> 400-tw `shaveToFit` payment plus the squeeze ladder, because the auto-rewritten page's ledger
> over-reads by 1621 tw.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-31 09:21** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `334 dated-gap mechanism` | Explore | 09:46 | - | not recorded |
| `spacer fold below 301` | Explore | 09:46 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 09:02 → 09:46 · 43 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 46 |
| Longest silence | **13.4 min** — from 09:08:30, after `attempt.py: recording an attempt` |
| Silences over 2 min | 3 |
| Time with no tool call | **34 min of 42 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `####` |
| build - compiling the engine | **1 min** | `#` |
| fix - diagnose and change the engine | **8 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **13 min** | `##########` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 108 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 108 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


---
*This run took 44 minutes — claimed 09:02 IST. One attempt (reverted), one Stage D claim-path fix, one 4-document store repair; Google clean 44 of 244, LibreOffice 77, refused 0/0 both.*
