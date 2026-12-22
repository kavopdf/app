# P2W Fixer - Run Report

**22 Dec 2026 · slot 17:20 → running IST · 29 min**

## Stage, and the arm this run carried

**STAGE B - pending.** Google refused **0** of 243 and LibreOffice refused **0** of 244 on the page
count, so no [page-count] row is the work; the pending list is, and it printed **183** rows. Row 1,
`open:balance-sheet-and-profit-loss`, is what this run took.

**The row.** 2 source pages, 2 in Google, **45 of 47** checks, failing `18_displacement` and
`44_header_footer` - and both are one number: the footer lands **184.09 pt** above the y the page
drew it at, on both pages.

**The change** - one condition at `DocxWriter.java:2789`. The FOOTERGAP arm pays a page's estimated
table growth out of the page's own footer gap, and refuses the charge when the growth is invented
(`cellGrowPinnedTw * 4 >= cellGrowTw`, the quarter rule the comment at `:2772` derives from
`375_attendance_register`). The fallback twelve lines below it, `shaveLastGap`, never read that
discriminator. On this document the engine's own trace reads `pinned=62 cellGrow=4000` - 1.55
percent - and both pages were **under** budget before the shave (`flowTw 16584 of 16836`): the band
arm refused the 4000 twips and the fallback took them anyway.

**Measured, Google (primary), same source PDF, both builds through Drive:**

| | HEAD `bd92cc904` | patched `dd2570e9` |
|---|---|---|
| pages source -> Google | 2 -> 2 | 2 -> 2 |
| checks, Google | **45 / 47** | **44 / 47** |
| checks, LibreOffice | 45 / 47 | 45 / 47 |
| `18_displacement` med_dy | -14.4 pt | -8.0 pt |
| footer run dy | -184.09 pt | -42.49 / -63.87 pt |
| Google ink, page bottom | 646.4 / 640.4 pt | 776.3 / 754.9 pt (source 817.8) |
| emitted footer `w:before` | 530 / 1294 tw | 3128 / 3574 tw |
| failing checks | 18, 44 | 18, 44, **23_line_pitch** |

**The footer moves 130 pt back towards its own y and the document loses one check**, so it does not
land: 45 -> 44 is a document getting worse, whatever the geometry says. Engine reverted, corpus
reconverted at `bd92cc904b0c3beb` (244 of 244 `.docx`), `regress.py --check` reads **no document got
worse** again.

**Patches in hand: 1. Landed: 0.** The mechanism is banked as a finding -
`tools/p2w-bench/FINDINGS/22DEC-THE-FOOTERGAP-FALLBACK-PAYS-INVENTED-GROWTH-22DEC-relay.md` - and the
row keeps its two remaining attempts.

**What remains is one number, and it is not the footer.** With the shave refused the page reads
`flow=16584 budget=16836` (it fits) but `google=17564` - `exact 16314` + `extra 1250` - is 728 twips
over, and `fitPage` spends those 728 twips out of the footer's gap. `googleExtraTw` is the same kind
of charge as `cellGrowTw`: a body-line box excess billed to the page's height that Google is not
applying here, since the body's own displacement is `med_dy -8.0`. The next attempt asks the pinned
question of `googleExtraTw` on body lines (`:6337`, `:7301`).

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 127 documents |

## Progress

| Check-instances passing | **9785** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 1 deployed vs no FINDINGS filename carries openA-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       0 clean of 30 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 31 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Restamp proof | 153 restamped row(s): 153 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (99 h ago); gate watermark: 21 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `open:balance-sheet-and-profit-loss` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:48 | **reverted** | 1/1 | The FOOTERGAP fallback (DocxWriter.java:2789 shaveLastGap) pays cellGrowTw without the pinned-growth discriminator the band arm above it applies, so a page whose growth is invented has its own footer gap taken anyway. Measured in Google through Drive on both builds: BEFORE 45/47, med_dy -14.4, foote |

## Why nothing moved, in this run's own words

> Nothing moved because the change was measured and then refused by the document itself, not by the
> gate.
>
> The row's defect is not in the footer. `balance-sheet-and-profit-loss` renders at the right page
> count in Google (2 -> 2) and 45 of 47 checks, and its two failures are one number: the footer lands
> 184.09 pt above the y the page drew it at, on both pages.
>
> The engine's own instrumentation says where the 184 pt went. `-Dp2w.debugFlow=1
> -Dp2w.debugBudget=1` reads, on page 1:
>
>     BUDGET written=16314 flow=16584 extra=1250 pinned=62 cellGrow=4000 budget=16836
>     FOOTERGAP grow=4000 gave=4000 auto=12707
>     FLOW page=1 flowTw=16584 budgetTw=16836 overTw=-252 needTw=16584 writtenTw=12707
>
> The page was UNDER its budget by 252 twips before anything was shaved, and it still gave up 4000
> twips of its footer gap. The 4000 is a charge the engine invents: 25 rows of `w:trHeight
> w:val="360" hRule="atLeast"` whose cell paragraphs declare `w:line="10"` at 7 pt, so
> `googleLineExcessTw` charges Google's 8.05 pt box less the 10-twip exact line - about 151 twips a
> row - for a row that cannot grow by it. `cellGrowPinnedTw` knows this and reads 62, i.e. 1.55
> percent, which is the reading the code's own comment already calls "the growth is invented".
>
> The band arm reads that number (`pinned * 4 >= cellGrowTw`) and refused the charge. The fallback
> twelve lines below it, `shaveLastGap`, did not read it, and took the 4000 twips anyway.
>
> So the fix looked certain, and the measurement refused it. With the fallback held to the same
> discriminator, the footer moves 130 pt back towards its own y - dy -184.09 -> -42.49 on page 1 and
> -63.87 on page 2, med_dy -14.4 -> -8.0, Google's page-1 ink 646.4 -> 776.3 against the source's
> 817.8, page count 2 -> 2 - and the document goes **45/47 to 44/47**, because one gap moving from
> -207 pt to -77 pt re-pairs which lines `23_line_pitch` groups into a column and pushes that median
> past its 1.0 pt limit.
>
> A document that gets worse is not a fix, whatever the geometry says, so the engine went back to
> HEAD and the corpus was reconverted. The 130 pt is real and the mechanism is proven; it is banked as
> a finding and the row keeps its two remaining attempts.
>
> What the next attempt should not do: build another footer arm. The residual 42 pt is not the footer.
> With the shave refused the page reads `flow=16584 budget=16836` - it fits - but `google=17564`, i.e.
> `exact 16314` plus `extra 1250`, is 728 twips over, and `fitPage` spends those 728 out of the
> footer's gap. `googleExtraTw` is the same kind of charge as `cellGrowTw`: a body-line box excess
> billed to the page's height that Google is not applying here, since the body's own displacement is
> med_dy -8.0. Ask the pinned question of `googleExtraTw` on body lines (DocxWriter.java:6337, :7301).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 17:30** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `openA-01` | which engine code places the header band, the body t | 17:50 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 17:20 → running · 30 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 45 |
| Longest silence | **8.6 min** — from 17:20:49, after `attempt.py: recording an attempt` |
| Silences over 2 min | 3 |
| Time with no tool call | **18 min of 30 = 61%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `####` |
| build - compiling the engine | **3 min** | `###` |
| fix - diagnose and change the engine | **5 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **8 min** | `#######` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **2 min** | `##` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `heartbeat from a run that does not hold fixer: gverify: measuring 3 remaining documents through Google`
- `heartbeat from a run that does not hold fixer: gverify: LibreOffice backlog, 11 pairs not on the tree engine`
- `fixer released (forced)`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 183. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 183 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
