# P2W Fixer - Run Report

**16 Dec 2026 · slot 04:58 → running IST · 26 min**

**STAGE A, and Stage A only.** Google refused **9 of 244**, LibreOffice refused **0 of 244**, both read
live this run off `gverify.py --report` on engine `7cef7b3b4a2da27c`, with 244 of 244 measured on the
engine in the tree. Because Google is above zero, no pending row, no new class and no matrix work was
legal, and none was taken.

**Clean, both renderers, side by side:** Google **13** of 244 pass every check offered. LibreOffice
**68** pass every check offered, over the 235 pairs both renderers were measured on. Google is primary
and it is the 13 that decides.

**Patches in hand: 0. Landed: 0.** One arm was built, measured on all 244 and reverted; its numbers
are below and in `FINDINGS/THE-GOOGLE-DEBT-GAP-CLAMP-CANNOT-REACH-A-REWRITTEN-PAGE-16DEC-fixer.md`.
That file carries a CORRECTION section, because a second agent spent the slot trying to prove it wrong
and succeeded on two of its three claims - the correction is in the report below, not only in the file.

**How long this run took:** claimed at 04:58, released at 06:45 - **107 minutes**. The "26 min" in the
header is `report.py`'s own number and it is wrong, for the reason already open in
`FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`: `round.py` restamped the start
when this run recovered a dead 65-minute claim. The header number is copied from the tool, not
corrected by hand.



## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 128 documents |

## Progress

| Check-instances passing | **9452** of 10226 (92.4%) on 235 documents |
| Check-instances still failing | **774** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - .txt age: measured 7.7 h ago vs nothing re-measures it on a schedule; gate snapshot: taken 2026-12-07 17:06 (204 h ago) vs the gate is answering with a snapshot older than two days; subagents: 2 deployed vs no FINDINGS filename carries pageA-05, pageA-06 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.34%** — mean 6.71 → 13.92 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **0** of the 235 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:14 | **reverted** | None/None | Google-debt gap clamp (fitPage googleGapClamp): room = budget - flow - live googleExtraTw, applied only when the gap crosses the sheet in Google's model. Built, 244 converted on engine 11b3815140a8515 |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said



## What was tried, and why nothing moved

**The arm.** `FINDINGS/THE-BEFORE-CLAMP-IS-PROVEN-ON-GOOGLE-FOR-THREE-OF-SIX-16DEC-relay.md` proved on
the primary renderer that rewriting ONE `w:before` integer clears `300_prescription_rx` 2 -> 1 and
`price-list-right-aligned-amounts` 2 -> 1, and asked for the engine rule `min(before, room - reserve)`
with the reserve taken from the page rather than from a constant. This run built exactly that:
`googleGapClamp()` in `fitPage`, giving up the page's own measured Google excess
(`ctx.googleExtraTw`) out of the gaps that cross the sheet in Google's model.

**It cleared nothing.** Built on engine `11b3815140a85154`, all 244 bodies converted and diffed by
`sha256(word/document.xml)`: **0 of the 9 refusals changed** - `300_prescription_rx`,
`price-list-right-aligned-amounts` and `script-devanagari-heavy-08` came out **byte-identical** to
HEAD. 8 of 244 non-refusal bodies changed; the verifier reproduced the same 8, so they are the arm's.

**Why it cleared nothing, first version (mine), then the correction.** My first answer was that 8 of
the 9 refusals are pages the page test rewrites into the auto construct, and that the excess the clamp
is built on is accumulated by `DocxWriter.java:5887` and `:6851` under `if (!ctx.autoPage)`, so it is
zero on the pass that writes the page. The adversarial agent refuted two thirds of that: only **7 of
9** carry the construct (`eq-matrix-05` prints `AUTOPAGE ABANDONED` and writes the measuring pass
back), `script-devanagari-heavy-08` **does** carry 2717 tw of measured excess (my "no excess" reading
was an instrument error - the `AUTOPAGE` print lives inside the rewrite branch), and the excess is
**not** invisible on a rewritten page: `googleExtraTwSeen` is snapshotted before the rewrite and is
already spent on the written page by `AUTOSLACK` (`:2665`), `BODYGAP` (`:2710`) and `EVENSHAVE`
(`:2751`). `EVENSHAVE` fired on `Prakashan_Print_Fidelity_Handbook` this run and took 995 twips out of
the page the rewrite had just written.

**So the door exists, and it is a post-rewrite byte shave, not a `fitPage` clamp.** That is the arm
the next run should build, and it is now written down as such in the finding's section 7 rather than
left as my wrong generalisation.

**The other lead that survived.** The `probe-top-16dec-relay` release was published at 22:56 by a run
that died before writing its result. It was measured this run through `gpage.py` (Drive, unique name
per arm, Drive copies deleted): `price-list-right-aligned-amounts` is **1 page in Google when its top
margin is 200 tw smaller** and 2 at its own margin; `itr-computation-with-slab-table` is 2 pages at
every margin down to 7 tw. The phantom room the six-mechanisms finding named is real, and on one
document 200 tw of it is decisive - while the page budget is still the whole sheet
(`budgetTw = ph - 2`) and the flow cannot use the top margin.

**Rows closed: 0. Attempts: 1**, on `page-count:300_prescription_rx` (attempt 16 of that row),
outcome `reverted`, moved 0. **Two agents deployed**, both results in this report.

**What remains.** 9 Google page-count refusals - `041122-Account_Opening_Form` 12/9,
`Account_Opening_Form_Fillable_filled` 12/9, `Prakashan_Print_Fidelity_Handbook` 12/10,
`300_prescription_rx` 2/1, `330_cad_drawing_sheet` 2/1, `eq-matrix-05` 2/1,
`itr-computation-with-slab-table` 2/1, `price-list-right-aligned-amounts` 2/1,
`script-devanagari-heavy-08` 2/1. Then 213 pending rows, then new document fixing to 243 of 244 on
both renderers.

**One more defect found and not chased.** The same engine writes different bodies for 8 documents
depending on how the corpus is batched into JVMs (`corpus-convert.py` batch=10 versus `pod-prep.sh`).
Two runs at the same sharding are identical - 0 of 244 differ, measured - so the sharding is what
moves them. Every "changed N of 244" in this repo is untrustworthy until that is fixed.

## The txt

| | |
|:--|:--|
| Measured | **7.7 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageA-05` | measure the 8 top-margin probe assets in release pro | 05:24 | - | - |
| `pageA-06` | adversarial verification of 621168d65 - refuted 2 of | 05:24 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 04:58 → running · 26 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 27 |
| Longest silence | **10.3 min** — from 05:04:18, after `corpus-slice: 30 of 71 converted` |
| Silences over 2 min | 3 |
| Time with no tool call | **20 min of 26 = 79%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `###` |
| build - compiling the engine | **4 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **17 min** | `###############` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 65 min, found dead, no beat`
- `stage A: google 9 refused, finding the 9 page-count docs`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 212 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run