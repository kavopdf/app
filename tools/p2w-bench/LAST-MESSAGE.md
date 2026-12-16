# P2W Fixer — Run Report

**16 Dec 2026 · slot 09:20 → 09:48 IST · 27 min**

> **Read the slot window above with this correction.** The run actually began at 09:17 and ended at
> 10:10, about **53 minutes**. The 09:20 → 09:48 window is what `RUN.json` recorded after the slot was
> re-claimed at 09:20, and `round.py` restamps the start when a claim is retaken, so the first 23
> minutes are missing from it. That is the open defect in
> `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`, and I hit it in this very run:
> my first `--claim-fixer` died on a dirty tree (see below) and the retry reset the clock. I did not
> rewrite the tool's number; I am telling you what it leaves out.

**STAGE A. Google refused 9 of 244, LibreOffice refused 0 of 244** — the pair that decides the stage,
both read live off `gverify.py --report` on `7cef7b3b4a2da27c`, with 244 of 244 rows measured on the
engine in the tree. While either is above zero the only legal row is `[page-count]`, so that is the
only row I took. The pending list (213) and every new class wait behind it.

**The two clean counts, side by side.** Google: **13** documents pass every check offered.
LibreOffice: **68** of the 235 pairs. Google is primary and it is the 13. The `.txt` gate reads
**233 clean, 11 failing** of 244.

**What I did: killed the arm three runs were carrying, on Google, with a control.** The "pitch from
source" rule was built, saved as a patch, and never measured on the primary renderer. I applied it,
added the one-keyword variant that separates the value from the `w:lineRule`, and put all four builds
in front of Google in one Drive session:

| build | `041122-Account_Opening_Form` | `Account_Opening_Form_Fillable_filled` | LibreOffice |
|---|---:|---:|---:|
| source PDF | 9 | 9 | — |
| **HEAD control** | **12** | **12** | 9 / 9 |
| pitch as the box, `lineRule="exact"` | **21** | **21** | 9 / **10** |
| pitch as the box, `lineRule="auto"` | **14** | **14** | 9 / 9 |

The HEAD control reproduced the store's own 12 for both, so the 21 and the 14 are the arms and not
the instrument. **Both writable forms are worse than HEAD on Google**, so the sentence the rule was
built on — *"Google reads `w:line` as twips whatever `w:lineRule` says"*, quoted from
`DocxWriter.spacingTw`'s own comment — is **false**. And the `exact` form turns
`Account_Opening_Form_Fillable_filled` into a **new LibreOffice refusal** (9 → 10), a document clean
in both renderers today; the run that built the arm measured its LibreOffice counts on the two
documents it does nothing for.

**Then I measured the mechanism, from Google's own PDFs**, and it is narrower than either side of the
argument: under `lineRule="auto"` Google's advance is `(w:line / 240) × 1.2 × em`, so **`w:line` is a
proportional lever** (240 → 2.70 pt = 1.20 em; 180 → 2.08 pt = 0.92 em); under `lineRule="exact"`
Google applies the number as a **font-size multiple** (180 → 9.00 em = 20.25 pt a line), which is the
21 pages. So `exact` is unusable on a flow paragraph at any value, and `auto` is a real lever. The 14
pages are **not** a pitch failure — the pitch fell as intended — but page-break effects: two blank
sheets instead of one, a 29.9 pt heading-to-body gap, and a 259-character tail splitting across two
pages. A construct that lowers the pitch can still add a sheet.

**A second arm refuted in the same slot.** The absolute-gap cap was built and measured: the gate holds
(244 of 244 byte-identical with the property off), 2 of 244 change with it on, and
**`330_cad_drawing_sheet` is byte-identical** — its `w:before="2015"` is the *table writer's spacer
paragraph* (`spacerTw = 2880`, split 70/30 at `DocxWriter.java:8744`), and the flow ledger reads 3,798
tw of room against a 2,880 tw spacer, so `min(gap, room − lineTw)` cannot fire on a gap the ledger
says fits. No LibreOffice regression on any rendered document, and it buys nothing.

**One pipeline defect found and fixed.** `round.py --claim-fixer` pushed its claim through
`git pull --rebase`, which refuses a dirty tree; `install-gate.sh` — the documented step immediately
before the claim — ends in `pod-prep.sh` → `corpus-slice.py`, which writes `TIMELINE.jsonl` on every
slice beat. **A cold pod could not take the slot at all**, and it failed with a message that reads
exactly like a rival run holding it: *"the claim never reached origin (error: please commit or stash
them.)"* I lost my first claim to it, and my second, because `attempt.py` writes three more state
files nobody had listed. Fixed in `round.py`: the state files the tools write are committed with the
claim, and the rebase now runs `rebase.autostash=true` so no future tool can re-break it. Proven — the
claim landed on a dirty tree as `d9aab4060`.

**Nothing was committed to the engine.** `git status app/` is clean; the tree is still
`7cef7b3b4a2da27c`, the engine every number above was measured against. `regress.py --check` reads
PASS.

# P2W Fixer - Run Report

**16 Dec 2026 · slot 09:20 → 09:48 IST · 27 min**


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
| **Self-check** | **3 disagreement(s)** - .txt age: measured 12.1 h ago vs nothing re-measures it on a schedule; gate snapshot: taken 2026-12-07 17:06 (209 h ago) vs the gate is answering with a snapshot older than two days; subagents: 2 deployed vs no FINDINGS filename carries A2 absolute-gap , Google line adva - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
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
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:29 | **reverted** | 0/9 | pitchfromsource: Google 12->21 with w:lineRule=exact and 12->14 with w:lineRule=auto on 041122 and Fillable_filled, HEAD control reproduced the store's 12 for both in the same Drive session; LO held 9 |

## Why nothing moved, in this run's own words

> **Because the one live arm in the pipeline was aimed at a reader that does not exist, and I proved
> it with three Drive renders instead of a fourth argument.**
>
> Three runs — `eb0373a14`, `d80ac6306` and the 08:03 relay — have carried "put the source's own pitch
> into `w:line`" as the next Stage-A fix. The rule was measured on the `.docx` leg (185 of 244 change)
> and on two LibreOffice page counts, and never on Google, because the run that built it had no Drive
> round trip. Its whole justification was one sentence in `DocxWriter.spacingTw`'s comment: *"Google
> Docs reads `w:line` as twips whatever `w:lineRule` says."*
>
> I applied the saved patch, built it, and put it in front of Google beside a HEAD control in the same
> session. HEAD reproduced the store's 12 pages for `041122` and `Fillable_filled` exactly. The arm
> gave **21 pages** with `w:lineRule="exact"` and **14** with `w:lineRule="auto"` — same twips, one
> keyword apart, so the value is not what moved the page. A twips reading predicts fewer pages than
> 12; a multiple reading predicts fewer too. Google's count went up, twice, on both documents. The
> sentence is false and every arm built on it is dead on arrival.
>
> **A second reason, visible without Google:** the `exact` form takes
> `Account_Opening_Form_Fillable_filled` from 9 LibreOffice pages to **10**. That document is clean in
> both renderers today. The previous run measured the `exact` form's LibreOffice counts on `041122` and
> `Prakashan` — the document the form does nothing for — and not on the one it breaks.
>
> **So nothing moved and that is the result.** 0 of 9 refusals cleared, 1 attempt recorded as
> `reverted` (attempt 78 on `00_page_count`), 0 rows closed. The value is that three runs' worth of
> carried thread is now closed by measurement, and the next run starts from A1 and A2 instead of from
> a rule that cannot work. I also found and fixed a pipeline defect that cost this run its first claim:
> `round.py --claim-fixer` pushes the claim through `git pull --rebase`, which refuses a dirty tree, and
> `install-gate.sh` — the documented step before the claim — leaves `TIMELINE.jsonl` dirty. A cold pod
> could therefore never take the slot, and the failure message reads exactly like a rival run holding
> it, which is the one message a relay must not misread.

### The run before this one said


Accounts share 2% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **12.1 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 09:20 → 09:48 · 27 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 20 |
| Longest silence | **17.3 min** — from 09:30:55, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **24 min of 27 = 91%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| fix - diagnose and change the engine | **7 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **16 min** | `#############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 213 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
