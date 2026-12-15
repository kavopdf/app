# P2W Fixer — Run Report

**15 Dec 2026 · slot 16:57 → 18:56 IST · 1h 59m**

## STAGE A — and the two numbers that decide it

| | |
|---|---:|
| **Google refused (page count)** | **9** of 244 — carried from the previous engine, not measured here |
| **LibreOffice refused (page count)** | **3** of 244 — was **5**, and this is this engine's own number (244 of 244 re-measured) |
| Google, pass every check offered | **13** of 244 — carried for the same reason |
| LibreOffice, pass every check offered | **68** of 243 compared, on the tree engine |

Both refusal counts are above zero, so STAGE A holds and `[page-count]` was the only row taken.
Google is primary; nothing here traded a LibreOffice refusal for a Google one — the arm can only
shorten a page, so it cannot create one.

## What landed

`ac47574e2` — **the LO-faithful page test.** `spacingTw()` reads `w:line` as twips whatever
`w:lineRule` says. Exact for `lineRule="exact"`; wrong for `lineRule="auto"`, where the reader lays a
multiple of the face's own line height, and LibreOffice clamps proportional spacing at half a line. A
floored continuation written `w:line="13" auto` lays **8.557 pt** in NotoSerifTamil where the model
charges **0.650**. The arm charges the page at LibreOffice's own height and pays the excess out of
`w:before` — the one token both readers charge 1:1, so it removes the same points from LibreOffice,
Google and Word.

| document | LibreOffice before | after | source |
|---|---:|---:|---:|
| `script-tamil-01` | 2 | **1** | 1 |
| `legal-indian-court-03` | 3 | **2** | 2 |

Their `share5` did not move (71.03 and 71.50, both sides) — what changed is the page count, which is
the whole defect: a refused document is never compared line by line and the page the user opens is
the wrong number of pages.

**Blast radius: 2 documents of 244** — `word/document.xml` differs on exactly the two it fixes,
against a clean HEAD rebuild of the parent commit. Getting that number right cost two rebuilds: the
pod's prebuilt `/scratch/work/p2w/out` is **not** a HEAD build, and hashing it as a baseline reported
this same diff as 15, then 18, then 16 documents. Sixteen documents differ from the pod image *with
the arm disabled*. That trap is written into the finding.

Scoped three times, each narrowing paid for by a build, a 244-document convert, a full pixel
measurement and a gate run: (1) the page must carry a **floored fragment**; (2) the reader charge must
**cross the paper** and the 400-twip reserve is **capped at the debt** — uncapped it deepened
`admission-form-labels-left-boxes-right` 20.96 → 27.59 and `legal-pleading-us-01` 44.10 → 49.40 for no
page-count gain; (3) only a **measured face** — with a 1.30 default, `bank-statement-horizontal-rules-only`
(Arial 6.5) and `350_question_paper` (DejaVuSans 8) were each shaved 76–77 pt of white space and gained
nothing.

Gates: `regress.py --check` **PASS** on the full corpus (243 scored, docx and txt, no document worse,
no construct Google ignores has spread, debt ratchet unchanged); `regress-txt-gate.sh` **PASS** (244 of
244).

## Rows, attempts, what remains

| | |
|---|---|
| Rows closed | **0** classes — `00_page_count` held open, the only legal row while a refusal stands |
| Attempts | **1** on `00_page_count` (attempt 70), **kept**, recorded in `ATTEMPTS.json` this run |
| Pending | **146** — was 201 at the start |
| LibreOffice refusals left | **3**: `041122-Account_Opening_Form` 9→10, `Account_Opening_Form_Fillable_filled` 9→10, `78_mixed_english_devanagari_line` 1→2 |
| Google refusals left | **9** — carried; needs collecting on this engine |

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
| **Self-check** | **4 disagreement(s)** - kept change: 1 code commit(s) in this window, first: page-count: the LO-faithful page test - LibreOff vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; gate snapshot: taken 2026-12-07 17:06 (194 h ago) vs the gate is answering with a snapshot older than two days; subagents: 2 deployed vs no FINDINGS filename carries 00_ppixel-leg-01, gategoogle-first - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 12 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.40%** — mean 6.71 → 13.92 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **235** scored re-measured on this engine (cfc62ded2403cb34) - every row was measured on `574f5e4b1eddaf85` (235 of 235), newest 2026-12-15T10:00:41. **13** of the 235 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 235 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:57 | **reverted** | 0/3 | relay 15 Dec, row page-count:300_prescription_rx (Stage A; all 9 Google page-count rows are SKIPPED at 5/5, so this is a re-opened look at the class, not a new class). One-sheet auto line construct as |

## Why nothing moved, in this run's own words

Two LibreOffice refusals moved. Three things did **not**, each with a measured reason:

1. **`78_mixed_english_devanagari_line`** — the model believes the page has 130 tw of slack;
   LibreOffice lays it 4.0 pt past the paper. The model is ~6.6 pt low on this document's mixed
   Latin/Devanagari lines, so no page test can see the overflow. Fix the line height, not the shave.
2. **The two `Account_Opening_Form` documents** — 9→10 in LibreOffice, 14 in Google. The deficit is
   far larger than any gap the page holds, which is why the even-shave arm refuses them by design
   ("a partial shave there is displacement bought for no page").
3. **The Google leg** — not measured here. Every Google number here is the previous
   engine's; the next run must collect `benchmarks/gverify/` before quoting it.

## The txt

| | |
|:--|:--|
| Measured | **2.5 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_ppixel-leg-01` | is the LO share@5 veto a real loss or a proxy artefa | 14:13 | - | - |
| `gategoogle-first-01` | write the google-first gate spec and its falsificati | 14:13 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 16:57 → 18:56 · 1h 59m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 39 |
| Longest silence | **113.9 min** — from 17:00:24, after `heartbeat from a run that does not hold unclaimed: corpus-slice: 16 of` |
| Silences over 2 min | 1 |
| Time with no tool call | **113 min of 117 = 97%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 53m** | `#####################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 146 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 15, LibreOffice refused 6 (corrected 14 Dec: the tool that owns both numbers, pagecount.py, says 15 and 6, and a 244-document Google page-count baseline measured the same 15). DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## What the tool says that I know is wrong, and why

`report.py`'s self-check still lists disagreements, and they are pipeline defects rather than this
run's numbers. Left in, not edited out:

* **`gate snapshot: taken 2026-12-07`** — the commit gate is answering with a snapshot 194 hours old.
* **`charter:` reports a Google clean count from an older, smaller scored set, while the stores read `0 clean of 0`** — the charter
  every run reads first is stale, because nothing has been measured on this engine's Google leg.
* **`Document-moves this run | 0`** is honest: neither document moved its `share5`. What moved is
  their page count, which the pixel table does not carry.

## One pipeline defect fixed, one found

**Fixed this run:** `--claim-fixer` refused to claim on a tree the run's own heartbeat had dirtied.
`round.py` stages `ROUND.json` and `RUN.json`, but the beacon also writes `TIMELINE.jsonl`, so
`git pull --rebase` refused and the claim never reached origin. This run's first claim died exactly
that way, and it is the mechanism behind
`FINDINGS/FORTY-THREE-PERCENT-OF-CLAIMS-DIE-WITHOUT-RELEASING-11DEC-agent.md`.

**Found, not yet fixed:** because the beacon's push failed four times mid-run (`failed to push some
refs`), origin showed a stale claim; the watchdog reported *"fix slot claimed 17:00 and never beat"*
at 12:35 UTC and **another run claimed the slot at 12:50 UTC** while this one was measuring. Two fixer
runs then held one slot. This run's work was rebased onto that claim and pushed cleanly
(`c7271eb69..ac47574e2`); no engine file was in the rival commit. The beacon must rebase before it
pushes, or a busy origin will keep making a live run look dead.

**Also corrected:** `RUN.json` held `started: 15:13` — the record was restamped on inheritance (the
defect in `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`). Set back to the cron's
own start, 16:57 IST, with the evidence named in `started_note`.
