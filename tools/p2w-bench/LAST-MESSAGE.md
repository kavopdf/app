# Fixer run — 16 Dec 2026

**16 Dec 2026 · slot 17:59 -> 18:57 IST · 57 min**

## Which stage, and the two numbers that decide it

**STAGE A.** Google refused **9 of 244**, LibreOffice refused **0 of 244** — read from
`gverify.py --report` at the claim and again at the end. Unchanged: 9 → 9 and 0 → 0. The only row
taken was `[page-count]`; nothing outside it was touched, and no new class was opened.

The LibreOffice clean count is printed by `gverify.py --matrix` as **68 documents passing every check
offered**, and that table is flagged stale by its own tool — measured on `7cef7b3b4a2da27c` while the
tree is `19282927258e6ed6`. It is quoted with that caveat rather than as today's number.

## Patches in hand, and what landed

| patch | state |
|:--|:--|
| `FINDINGS/16DEC-FLOORUNIT-BEHIND-A-PROPERTY-NOT-LANDED-fixer.patch` | **in hand, NOT landed** — behind `-Dp2w.floorUnit=1`, default off, so the tree's default build is byte-identical on all 244 |
| negative `w:before` (`-Dp2w.autoNeg=1`) | **refuted, reverted** |

No engine change landed, and no row closed: all three attempts are on `00_page_count` — attempts 81
and 82 `reverted`, attempt 83 a `lead`, every one of them `moved: 0`.

---

# P2W Fixer - Run Report

**16 Dec 2026 · slot 17:59 → 18:57 IST · 57 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 8 documents |

## Progress

| Check-instances passing | **9452** of 10226 (92.4%) on 235 documents |
| Check-instances still failing | **774** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify engines: 2 engines: 7cef7b3b4a2da27c=236, 19282927258e6ed6=8 vs a store must hold one engine, or every count is a sum across builds; gverify-lo engines: 2 engines: 7cef7b3b4a2da27c=236, 19282927258e6ed6=8 vs a store must hold one engine, or every count is a sum across builds; gate snapshot: taken 2026-12-07 17:06 (218 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 18:40 | **reverted** | 0/244 | NEGATIVE w:before (behind -Dp2w.autoNeg=1): a floored fragment written as w:line=240 auto with w:before=drawn-240 gives LibreOffice pitch=before+line=drawn and Google pitch=before+1.18em=drawn, so bot |
| 18:40 | **reverted** | 0/244 | THE FLOOR WRITES A TWIP COUNT INTO A 240THS FIELD (behind -Dp2w.floorUnit=1, min-bounded by the twip reading). lineOut=round(240*pitchTw/natTw), natTw=AUTO_LINE_EM*size*20. MEASURED LibreOffice on 300 |
| 18:56 | **lead** | 0/244 | THE MERGE'S BLAST RADIUS, MEASURED, SO THE NEXT RUN DOES NOT BUILD IT BLIND. With three paragraph-level constructs now refuted on both renderers (exact hairline = a full line in Google; auto with a sm |

## Why nothing moved, in this run's own words

> Nothing moved because the two arms that could serve BOTH renderers were measured and neither can be
> landed, and the reason is a property of the construct rather than a constant to tune.
>
> The construct is now located beyond argument. On eq-matrix-05, same bytes, three renders: the source
> draws its last baseline at 494.2 pt, LibreOffice lays the same document at 494.2 pt, and Google lays it
> at 752.8 pt with a second sheet. LibreOffice reproduces the source to 0.0 pt, so the writer's placement
> is right and the 258.6 pt is Google's charge on the 38 paragraphs written w:line="13" exact - 0.65 pt in
> LibreOffice, a full line in Google, which does not implement exact.
>
> There are only three ways to write a sub-line paragraph, and this run measured the third:
>
>   exact with a hairline   LibreOffice 0.65 pt, Google a full line        (HEAD, the defect)
>   auto with a small line  LibreOffice clamps at half a line, Google tiny  (the floor family, refuted)
>   auto + negative before  LibreOffice breaks the page                    (refuted here, 1 sheet -> 30)
>
> The third was the one shape that gives both readers the drawn pitch with no ink moving in either. It is
> unavailable: a paragraph carrying a negative w:before starts a new sheet in LibreOffice, 108 of them and
> 30 sheets where HEAD has 1. So the fragment cannot be a paragraph of its own, and every remaining fix is
> a merge rather than an attribute - the writer has to append the fragment's runs to the paragraph above
> with a tab stop at the fragment's own left indent. That is a writer change, not a property, and it is
> the only unmeasured arm left in this class that can serve both renderers.
>
> The second arm - the floor writing a twip count into a field that means 240ths of a line - is correct
> and it is measured: it takes 300_prescription_rx's header from 218.0 pt back to 181.7 against the
> source's 181.5, its page last ink from 836.9 to 800.6 against the source's 800.9, and on Google it
> takes page 2 from two footer lines to one, page 1 ending at 837.9 of 842. It is 24 pt from clearing a
> refusal and it does not clear one, and flipping it to default-on changes the engine fingerprint, which
> makes 244 documents owe a Google re-measurement that this slot cannot pay for. Landing it anyway is the
> one thing OWNERSHIP.md 4b forbids.
>
> So: no refusal cleared, no engine change landed, and the two attempts are the evidence. What did land
> is the localisation, the refutation, and a tool that stops a two-build comparison from being answered
> with one build's render - which is how the first table in this run read 36 better and 14 worse and the
> right answer was 9 and 2.

## The txt

| | |
|:--|:--|
| Measured | **3.5 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-03` | same-baseline fragment merge: the exact <w:p> open s | 18:55 | - | - |
| `00_pB-01` | the images-only last sheet on 041122/Fillable/Prakas | 18:55 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 17:59 → 18:57 · 57 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 58 |
| Longest silence | **24.3 min** — from 18:08:49, after `corpus-slice: 10 of 184 converted` |
| Silences over 2 min | 5 |
| Time with no tool call | **50 min of 57 = 87%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `##` |
| build - compiling the engine | **2 min** | `#` |
| fix - diagnose and change the engine | **5 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **39 min** | `################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `STAGE A: measuring Google line pitch vs declared on eq-matrix-05`
- `floorUnit arm: LO 800.6 vs source 800.9, Google 2 pages 1 line over; running corpus regression`
- `00_page_count -> reverted`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 159 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

---

## The two attempts, and what each proved

**Attempt 81 — negative `w:before`. Refuted.** `w:line=240 auto` with `w:before = drawn − 240` is the
one construct that gives *both* readers the drawn pitch for a sub-line paragraph, because LibreOffice
advances by `before + line` and Google by `before + 1.18 em`. Built and measured: `300_prescription_rx`
renders as **30 sheets with 65 rows** (32 sheets in its minimal form) against 1 sheet and 127 rows at
HEAD. A paragraph carrying a negative `w:before` starts a new sheet in LibreOffice — 108 of them, 30
sheets. Dead on the secondary renderer, so dead.

**Attempt 82 — the floor writes a twip count into a 240ths field. Measured, not landed.** `w:line`
under `auto` is a multiple of the reader's single line height; the floor writes the drawn pitch in
twips, which is the same number only at about 10.4 pt text. `300_prescription_rx`'s `Rx` heading is
26 pt with `w:line="477"`, read as 1.99 lines where the page drew 0.80.

```
                               header baseline   page last ink
source PDF                          181.5            800.9
HEAD                                218.0            836.9
the correction (191)                181.7            800.6
```

On Google it takes `300_prescription_rx` from a 2-line second sheet to a **1-line** one, page 1 ending
at 837.9 of 842 — **24 pt from one sheet**. `Prakashan_Print_Fidelity_Handbook`, the only other refusal
it changes, is 12 pages before and 12 after against a 10-sheet source. **It clears no refusal.**

Full corpus on the pixel leg, both builds, one harness (`tools/p2w-bench/pixab.py`, renders keyed on the
docx's own sha256): 25 of 244 documents change, **9 better, 2 worse, 14 unchanged**, every document on
its source page count. `312_affidavit_stamp_paper` 64.13 → 1.99, `390_wide_data_appendix` 4.84 → 0.04,
`300_prescription_rx` 4.76 → 0.39; the two deepenings are `eq-mixed-06` 70.67 → 70.86 and
`eq-display-02` 59.82 → 59.99.

## Three things this run established beyond the arms

1. **Google's surplus sheet is the floored line box, measured from Google's own export.** Same bytes,
   three renders on `eq-matrix-05`: source last baseline **494.2**, LibreOffice **494.2**, Google
   **752.8** with a second sheet. LibreOffice reproduces the source to 0.0 pt, so the writer's placement
   is right and the 258.6 pt is Google's charge on the 38 `w:line="13" exact` paragraphs it lays at a
   full line where the page drew 0.65 pt.
2. **The pod's `/scratch/work/p2w/out` was not the build the store described on 9 of 244 documents** —
   for all nine the store matched a clean build and `out/` did not, so any run using it as its "before"
   leg was measuring two engines. Rebuilt this run and verified: 0 of 244 differ.
3. **`p2w.conv()` caches a render by document NAME**, so a two-build comparison can be answered with one
   build's render for both. Measured: an arm read 36 better / 14 worse through that cache and 9 better /
   2 worse keyed on the docx's bytes. `tools/p2w-bench/pixab.py` is committed so the next run cannot make
   that mistake.


**Attempt 83 — the merge's blast radius, measured. Lead.** With all three paragraph-level
constructs refuted on both renderers, the only arm left for a same-baseline fragment is the merge.
This attempt prices it over all 244 built `word/document.xml`: top-level paragraphs with
`lineRule="exact"` and `0 < w:line <= 13` — **133 of 244 documents carry at least one, 2111 such
paragraphs, 1202 of them merge candidates** (they carry text, have a preceding text paragraph, and
sit at a left indent above zero). `416_many_tiny_pages` alone contributes 1199 and is the exempt
document; without it, 912 fragments and 602 candidates over 132 documents. `eq-matrix-05` carries
**23** top-level floored fragments, not 38 — the other 15 are inside its two tables. **So the merge is
not a six-document arm**, and the next run must scope it to the page the engine already rewrites
before it converts anything.

## Two agents, in the first hour, and what they returned

Both are specs, not patches; neither built or converted anything, and both are committed under
`tools/p2w-bench/FINDINGS/`.

* **A — the fragment merge.** The `<w:p>` is opened at `DocxWriter.java:5928` (`flowRow`) or `:6867`
  (`flowFromBox`), dispatched from `para()` at `:4486` by the page loop at `:3459`, and the previous
  sibling is the `sb.length() - 6` offset that loop records at `:3486` — that offset is the merge's
  insertion point. The guard is the floored branch's own `b < 0` at `:349` **plus** the 0.2 pt
  continuation test at `:6573`, without which an 8 pt-pitch line merges and `18_displacement` fails.
  Two things it found that this run would have got wrong: `04_chars_missing` and `45_char_accuracy`
  are multiset tests that cannot see order at all, and the check that owned reading order
  (`22_reading_order`) is retired at `verify_google.py:6486` — so the reordering is genuinely
  unjudged and `googleExtraTw` at `:6891` must be corrected or the page test keeps charging the 38
  lines the merge removes.
* **B — the images-only sheet.** A shape is written by `shapeRun()` at `:5113` and inserted at the last
  text paragraph's `</w:p>` (`:3458`, `:3486`), so it inherits **that** paragraph's spacing rather than
  the hairline `SHAPE_PARA_PPR` at `:5064-5069`; no vertical clamp exists anywhere (`:8196-8200`
  declines it explicitly). The off-page `posOffset` candidate is **refuted on the bytes** — 0 of 2653
  anchors sit beyond the page — and the surviving construct is a coalesce of a page's stroke-only
  shapes into one multi-subpath `custGeom`, on the `geom()` `:5009-5036` precedent.

## What remains

Google 9 refusals, LibreOffice 0. `FINDINGS/16DEC-THE-FLOORED-LINE-IS-A-FULL-LINE-IN-GOOGLE-AND-NEGATIVE-BEFORE-IS-REFUTED-16DEC-fixer.md`
§7 names the two next questions: the store-scoped dose on `300_prescription_rx` is now affordable because
the arm leaves it at 0.39 and not 4.76, and the only construct left that can serve both renderers is the
merge of a same-baseline fragment into the paragraph above with a tab stop at its own left indent.
