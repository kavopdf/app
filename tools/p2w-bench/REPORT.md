# Fixer report - 2026-12-15 06:02

```
# P2W Fixer - Run Report

**15 Dec 2026 · slot 06:02 → running IST · 1h 36m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Clean on an engine that is not in the tree | **13** - not counted above, and not this engine's number |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - .txt age: measured 6.3 h ago vs nothing re-measures it on a schedule; restamped rows: 243 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (68 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-109.63%** — mean 6.71 → 14.07 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **230** scored re-measured on this engine (877bcc93804498a0) - every row was measured on `1f222952ba07cfbe` (230 of 230), newest 2026-12-15T00:11:51. **13** of the 230 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 230 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **14** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 06:24 | **kept** | 1/None | LANDED (bd8c9754b, engine 1f222952ba07cfbe). An anchored drawing written inside a column-page table cell is emitted into the page's carrier paragraph, carrying the cell's left edge into its offset. Go |
| 06:46 | **reverted** | None/None | narrowed floored-line unit arm (surplus>=1370tw, one pitch) rewritten to lineRule=exact on the 6-doc selection set; BUILT and converted 244, measured both legs. LO 6->3 refusals, this doc CLEARED. GOO |
| 06:46 | **reverted** | None/None | narrowed floored-line unit arm (surplus>=1370tw, one pitch) rewritten to lineRule=exact on the 6-doc selection set; BUILT and converted 244, measured both legs. LO 6->3 refusals, this doc CLEARED. GOO |
| 06:46 | **reverted** | None/None | narrowed floored-line unit arm (surplus>=1370tw, one pitch) rewritten to lineRule=exact on the 6-doc selection set; BUILT and converted 244, measured both legs. LO 6->3 refusals, this doc CLEARED. GOO |
| 07:38 | **reverted** | None/None | LANDED f09111520: a placed picture's band is no longer charged twice in a column cell. Row 11667->8379 tw; LO 2->1 page; Google 2->1 page (gpage.py, docx sha256 recorded); 1 body changed of 244; regre |

## Why nothing moved, in this run's own words

> # Why nothing moved, in this run's own words
>
> The one row I took is a `page-count` row, and this run's job on it was to settle the arm the brief
> named as next: the floored-line unit fix, narrowed.
>
> I built it, converted all 244, and measured both renderers before deciding. It is not landable, and
> the reason is not tuning — it is that the two renderers need opposite declarations for the same
> fragment, so every variant of this arm is a choice of which renderer to break.
>
> The arm clears three LibreOffice refusals (LO 6 -> 3) and makes six Google refusals (Google 14 -> 20).
> Google is primary, so it is refused and the engine was reverted. A run that lands a change which
> improves the secondary renderer and damages the primary one has not fixed anything; it has moved the
> defect somewhere the user can see it.
>
> What this run did produce, and committed:
>
> - the six LibreOffice refusals, each with the construct that places its surplus page and a file:line,
>   each proved by a surgery that moves the page count AND a surgery that does not, so the rival
>   explanation is excluded rather than argued away;
> - the 15 Google refusals, each with the engine's own judged height against Google's measured
>   last-ink y, in twips — the measurement the 15 Dec brief named as "the next step is a MEASUREMENT,
>   not a construct";
> - the refutation above, measured on two engines, with the renderer constants that make it structural;
> - and the next arm named: reader-side fragment merge. A floored fragment is a continuation of the
>   line above that the reader split into its own paragraph. The only construct that lays 0.65 pt in
>   both renderers is one where no line box is declared at all.
>
> So the class is not blocked on a construct nobody has found. It is blocked because the writer cannot
> express "this is not a line" through any `w:lineRule` value, and the fix belongs one layer up.
>
> I also fixed a pipeline defect I found by hitting it: `round.py --heartbeat` staged its own state
> files and then ran a plain `git commit`, which commits the whole index — so a run's staged work went
> in under a "beacon" message, past the gate on `--no-verify`. My own findings landed that way in
> commit 993c865f0 before I noticed. The commit now names its pathspec, and I verified the fix by
> staging work and beating: the beacon carried the state files only and left the work staged.

## The txt

| | |
|:--|:--|
| Measured | **6.3 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `measA-01` | the 15 Google page-count refusals: engine's judged h | 06:52 | - | - |
| `measB-01` | the 6 LibreOffice refusals: which construct places e | 06:52 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 06:02 → running · 1h 36m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 212 |
| Longest silence | **22.6 min** — from 06:02:59, after `pending.py: reading the pending gate` |
| Silences over 2 min | 7 |
| Time with no tool call | **60 min of 95 = 64%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **13 min** | `###` |
| build - compiling the engine | **3 min** | `#` |
| fix - diagnose and change the engine | **21 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **56 min** | `#############` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `fixer released (forced)`
- `heartbeat from a run that does not hold fixer: classify stage: lo-stale check + matrix table`
- `classifier released`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 180 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 15, LibreOffice refused 6 (corrected 14 Dec: the tool that owns both numbers, pagecount.py, says 15 and 6, and a 244-document Google page-count baseline measured the same 15). DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
