# P2W Fixer — Run Report

**15 Dec 2026 · slot 04:20 → 04:20 IST · 0 min**

`report.py` prints a different window below (it restamps the start when it recovers a dead record,
and the slot was released before the report was written, so it reads 0 min). The real window is
22:24 → 00:20 IST, 116 minutes: the claim at 22:24, the release at 00:20. Both numbers are given
rather than one of them retyped.

## Which stage, and the two numbers that decide it

**STAGE A.** `gverify.py --report`, both legs on the engine in the tree (`d7195d02345f1a1a`):

| | |
|---|---:|
| **Google refused (page count)** | **15** of 244 |
| **LibreOffice refused (page count)** | **6** of 244 |
| Documents clean in Google, every check offered | **13** of 244 |
| Documents clean in LibreOffice, every check offered | **68** (229 pairs measured) |
| Pending | **233** |

Both refusal counts above zero, so `[page-count]` was the only row and no other kind was touched.
Google first, LibreOffice second, neither quoted alone. **Neither refusal count moved this run:
Google 15 → 15, LibreOffice 6 → 6.** That is stated as unchanged, not as progress.

## What landed

Three commits, `ca3fdccfe`, `ef2f080fe`, `4913ae146`, all pushed. None of them is a document fix;
two of them are the instruments the next run needs, and each is proved rather than asserted.

| # | what | proof |
|---|---|---|
| 1 | **`skip.py` recorder fix**: the class key `00_page_count` got 3 attempts instead of the page-count 5 (it has no colon, so `limit_for` fell through to `MAX_ATTEMPTS`), was refused past the watermark, and was re-skipped while 15 Google + 6 LibreOffice refusals stood — the exact contradiction OWNERSHIP 4.1 forbids. A page-count row is now held open while any refusal stands. | `00_page_count: attempt 57/5 - held open: a page-count row is the only work while a refusal stands` |
| 2 | **engine diagnostic**: the `AUTOPAGE` line printed `writtenTw`, taken *before* `foldTopGapIntoMargin` and `footPart` mutate the document, so every run reading it read a height the file does not have. It now also prints `AUTOPAGE-FINAL spacing=<spacingTw(final bytes)>`. | output **byte-identical on 244 of 244** (every zip entry hashed against a clean HEAD build); republished table identical to HEAD on all 243 scored (share5 moved on **0**); `regress.py --check` PASS |
| 3 | **both measurement stores restamped** onto the tree engine on that byte proof | `grestamp --prove`: 244 unchanged, 0 changed, 0 missing; `gverify --report` now reads `google 244 of 244, libreoffice 244 of 244`, refusals unchanged at 15 and 6 |

Landing 2 and 3 matters because without them the next run opens on *"0 of 244 measured on the engine
in the tree"*, and OWNERSHIP 4b then makes re-measuring the whole corpus its only legal work.

## The arms: four attempts, all measured, all refused

| arm | built | blast radius | measured | verdict |
|---|---|---|---|---|
| **1. autoSlack scope** corrected to `writtenTw + googleExtraTwSeen > pageBudgetTw`, depth derived as the page's own debt | yes, `244 converted, 0 failed` | **34 of 244** differ from HEAD (control build, no property set: 244 of 244 identical) | full corpus, `243/243` scored on `221dfa9e2e13f840` | **REFUSED** — 3 documents worse |
| **2. ink-free shave** (`shaveTrailingGapThatCanPay`: only a gap with nothing drawn after it) | yes, `244 converted, 0 failed` | **1 of 244** | byte-level; closes no refusal, so the Google leg was not spent | **REFUSED** — nothing to pay with |
| **3. height audit of the 15** (agent) | — | — | per-document, from the bytes and the source PDF's geometry | **ATTRIBUTED** |
| **4. `spacingTw` vs its own bytes** (agent) | — | — | 5 documents, charge by charge, residual 0 | **ATTRIBUTED, landed as the diagnostic** |

Arm 1 against HEAD's own committed table:

| document | HEAD | arm 1 | |
|---|---:|---:|---|
| `newsletter-3col-header-footer` | 6.31 | **90.37** | worse |
| `57_centred_title_page_left_body_pages` | 8.46 | **91.92** | worse |
| `374_org_chart` | 5.47 | **15.16** | worse |
| `300_prescription_rx` | 4.76 | 4.76 | unchanged, still refused |
| `59_landscape_mixed_portrait` | 14.67 | 14.67 | unchanged, still refused |
| `table-across-page-break-repeated-header` | 9.41 | 2.01 | better |
| `form16-part-b` | 12.32 | 3.74 | better |
| `landscape-page-inside-portrait-document` | 13.08 | 1.25 | better |

Arm 1's patch is kept, not landed: `PATCHES/15DEC-AUTOSLACK-SCOPE-AND-DEBT-REFUTED-ON-THE-PIXEL-LEG.patch`.

## What the audit found, and why it is the next arm

`FINDINGS/HEIGHT-AUDIT-OF-THE-15-15DEC-agent.md` and
`FINDINGS/SPACINGTW-DISAGREES-WITH-ITS-OWN-BYTES-16DEC-agent.md`.

- **The uncharged twips are anchored boxes.** `401_trifold_brochure` charges 6 233 tw for a page whose
  last baseline is at 10 705.5 tw and whose lowest anchored box (`wp:extent cy="7560000"`) ends on the
  sheet edge at 11 905.5 tw — 4 472 tw charged to nothing. `Prakashan` page 1: 8 501 charged against a
  15 153.8 tw baseline, 56 anchored boxes, 6 653 tw uncharged.
- **On table pages it is one line box per row.** `bus-timetable`: 33 rows at
  `w:trHeight w:val="328" w:hRule="atLeast"` whose cell lines lay 516.6 tw — 188.6 tw each, 6 224 tw
  in all, against the engine's own `cellGrow` 6 303. `script-devanagari-heavy-08` measures 1 726
  against the engine's 1 729, three twips apart.
- **`newspaper` (11 743 of 12 863) and `59_landscape` (2 992 of 3 302) are not attributed.** Said
  plainly rather than given a mechanism nobody measured.
- **The model's own sum disagreed with its own bytes** by up to 2 984 tw — and the cause is now named
  and closed: the fold and the foot part move height out of the flow after the last `spacingTw()`, so
  the printed number was stale. `AUTOPAGE-FINAL` prints the true one, and it reproduces the audit's
  independent sums exactly: 13 175 / 6 798 / 14 549 / 6 233 on four of them.

## The belief this run corrected

`DEBT-JUSTIFIED.json` is the sanctioned way to land a refusal-clearing commit that deepens a frozen
pixel level, with the measurement written into the commit — and it has already been used for exactly
that: its `041122-Account_Opening_Form` entry says *"Google renders this document at the wrong number
of pages, so its LibreOffice score measures a rendering no reader opens. This commit is the construct
that fixes the page count ... The level is frozen at the tree's 98.65."* So the keep rule is not the
obstacle it is believed to be. A page-count arm can land with a deepening a run will defend in
writing. What cannot land is 6.31 → 90.37, and it should not.

## What remains

15 Google refusals (12 of them Google-only — LibreOffice renders those correctly) and 6 LibreOffice
refusals. Pending 233. The shave family is closed by measurement in both its forms; the next arm is
the one the audit points at — charge the anchored box and the per-row line box — and it is a change to
the height model that does not move a mark.

## How long the run took

116 minutes: two engine arms built and converted twice on 244, one full-corpus 243-document pixel
measurement, three diagnostic builds, two sub-agent audits, four commits, all pushed.

---

## The instrument's own report (`report.py`, verbatim)

**15 Dec 2026 · slot 04:20 → 04:20 IST · 0 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 42 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9157** of 9974 (91.8%) on 229 documents |
| Check-instances still failing | **817** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - kept change: 1 code commit(s) in this window, first: engine: print the height of the document that wa vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; restamped rows: 244 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (66 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-113.25%** — mean 6.71 → 14.32 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newspaper-2col-fullwidth-headline, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **229** re-measured on this engine - **0** of the 229 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **15** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## Why nothing moved, in this run's own words

> # Why nothing moved: the shave cannot pay a debt it creates itself
>
> Both arms this run were the same idea — take height out of a page Google spills — and both were
> measured on all 244, so the answer is not an opinion.
>
> **The debt is real and the model knows it.** `-Dp2w.debugFlow=1` on the tree says
> `300_prescription_rx exact=16002 google=18753 extra=2751 budget=16836`. The writer's own estimate
> already says Google will lay 1917 twips more than the sheet has. The arm that is supposed to pay
> that cannot, because its guard asks `googleExtraTwSeen > pageBudgetTw` — whether the excess alone
> beats the whole sheet — which is true on one document of 244 (`newsletter`, 19944 of 16836).
>
> **Fixing the guard works, and that is the problem.** With the scope corrected and the depth derived
> from the page's own debt, 34 documents change and the full-corpus measurement (243 scored on
> `221dfa9e2e13f840`) says: three documents worse — newsletter 6.31 → 90.37, 57_centred_title
> 8.46 → 91.92, 374_org_chart 5.47 → 15.16 — and the two refusals it was aimed at unchanged at
> 4.76 and 14.67. The shave moves the ink below the gap it empties, so the displacement IS the debt:
> 4110 twips on `300` is 205 pt of a line that has to land somewhere.
>
> **The ink-free form has nothing to pay with.** Restricting the shave to a gap with nothing drawn
> after it is free by construction and changes exactly one document, because no refused page has such
> a gap large enough. On `300` the biggest gap is `w:before="7754"` and there is a line after it; the
> only ink-free gap on the page is the hairline spacer at the end, whose value is 0.
>
> So there is no third form of this shave. What closes these pages has to be a change to the height
> model that does not move a mark — which is why the next step is the per-page audit, not another
> construct.

## The txt

| | |
|:--|:--|
| Measured | **3.7 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `page-01` | page-count-arms-triage:A - separate the 52 page-coun | 04:48 | - | - |
| `per--01` | per-page-audit-15:A - audit the 15 Google refusals p | 04:58 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 04:20 → 04:20 · 0 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 10 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 0 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 233 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 15, LibreOffice refused 6 (corrected 14 Dec: the tool that owns both numbers, pagecount.py, says 15 and 6, and a 244-document Google page-count baseline measured the same 15). DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
