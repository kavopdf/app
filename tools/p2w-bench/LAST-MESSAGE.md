# P2W Fixer - Run Report

**18 Dec 2026 · slot 17:02 → 17:27 IST · 24 min**


## Stage A — the two numbers that decide it

**Google refused 4, LibreOffice refused 0.** While either is above zero the only legal row is
`[page-count]`, and that is the row this run took. Engine in the tree `4c4ab5349244b4f2`, and every
one of the four refused documents carries a store verdict on exactly the bytes this tree builds
(`word/document.xml` `a8490b6be4af908c`, `eb49bacc387c0f0b`, `69cbd546c14aa094`, `e26d74a2601b269a`) —
checked this run, not assumed. The four: `041122-Account_Opening_Form` 12 pages for 9,
`Account_Opening_Form_Fillable_filled` 12 for 9, `Prakashan_Print_Fidelity_Handbook` 11 for 10,
`eq-matrix-05` 2 for 1. Pending list: 200 rows, none blocked on a decision.

## What this run established, in numbers

**1. `eq-matrix-05`, measured end to end.** Re-measured through Drive this run and reproducing the
store exactly (2 pages; page 2 carries 49 words, 1 drawing, 17 images). Against its source: source 1
page, 75 text lines, first line y 68.8, last line y 496.8 — **428 pt of content**. Render: 2 pages,
100 text lines, last line y 744.8 on page 1 plus 183.3 on page 2 — **768 pt of flow**. The source
lays its formulas at a 6.7 pt pitch; Google does not implement `w:lineRule="exact"` and floors a
10.5 pt face near 10.6 pt, so the 56 paragraphs the writer emits for 44 drawn baselines are laid as
56 stacked lines. Page 1 also carries a **175.5 pt hole** between y 438.8 and 614.35 — the two table
spacers (1469+631 tw and 590+254 tw).

**2. The spacer arm refuted with a displacement number, not with arithmetic.** The 18 Dec finding
refused v5 (drop both spacers) with "the table moves 73.45 pt up off the y the page drew it at" —
that sentence is the model talking, and the ink was never measured. Rebuilt from the tree's own
`.docx` and rendered through Drive: **1 page**, last-page ink bottom 746.1 pt, reproducing the 18 Dec
reading exactly. Then measured properly:

    HEAD       2 pages   matched 31 of 75 source lines   mean|dy| 196.33 pt   median 160.44
    no-spacer  1 page    matched 31 of 75 source lines   mean|dy| 259.76 pt   median 261.78

So the spacers hold the tables **63 pt closer** to where the page drew them, and the arm buys its
page with ink. **Attempt 171** on `00_page_count`, `reverted`, 0 of 4 moved. Two further arms on the same document, both built from the tree's own `.docx` and both refuted by the same instrument (attempts 172, 173): folding every sub-floor `w:line` up to 240 with `w:before` reduced by the same twips is still 2 pages and **318.02 pt** mean|dy|; taking the two spacers' phantom line down to a hairline is still 2 pages and **286.81 pt**. The declaration is not the lever, because Google is not reading it.

**3. The instrument gap that let that go unmeasured, closed.** A `gverify` record is only written for
a build whose `word/document.xml` hash the tree emits — `gcheck.py` refuses anything else
(`asset-is-not-this-build`; this run hit it trying to measure a probe). So a probe `.docx` had **no
displacement reading at all**, and every page-count arm in December was judged on the page count plus
the engine's own arithmetic. `tools/p2w-bench/gdisp.py` is that reading: matched-line displacement of
any render against its source, with `missing` and `on-extra-page` counted and exit 1 for "worse than
the reference". Sanity: a file against itself gives `matched 75 of 75, mean|dy| 0.0`.

## Patches in hand, and what landed

No engine patch is in hand. **Landed: one instrument, `gdisp.py`, plus its finding** (`43316ae22`,
pushed) — `regress.py --check` PASS on the full corpus before the commit. **Rows closed: 0.**
**Documents made clean: 0.** The refusal count is unchanged at 4 and this report does not claim
otherwise.

## What remains on Stage A

The mechanism that addresses the measured cause on `eq-matrix-05` is the same-baseline fragment
merge, and it must be said plainly that it has been **tried and refused four times** — 12 Dec (4
LibreOffice regressions), 13 Dec (LibreOffice share5 25.48 → 42.20), 18 Dec (29 documents failing more
of Google's 42 checks), and 16 Dec as a spec only. Every one of those was a **post-write transform on
the `.docx`**, and none of them could be scored on displacement, which is the reading this run has
just supplied. What has never been built is the same grouping **inside the writer**: `flowRow`
(`:5943`) already renders boxes standing on one baseline with tab stops at the measured x, and
`isRow` (`:5925`) already tests for it within one `Para`; what does not exist is that test **across
consecutive `Para` objects**, where the grouping is decided in `PdfToWord`. If a fifth attempt is
made, it should be that one, and it should be judged by `gcheck.py` and `gdisp.py` together.

**How long this run took.** Claimed 17:02; the work ran to 19:05 IST — **2h 03m** across three
attempts, four Google renders and a full-corpus gate. The header above reads 24 min because `round.py` restamps the start when a run inherits a dead record; that is
`FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`, still open, and it is why the
header is quoted from `report.py` rather than written by hand.

## Why nothing moved — in this run's own words

Three arms, three refusals, and each one was already in the tree as a finding or a hunch that could
not be scored. What is new is that each refusal now carries a displacement number and the pipeline has
a tool that produces one — a page-count arm judged on page count alone would have landed the spacer
change today and moved every line of that document 63 pt further from where the page drew it. The
engine was not touched, and the count is still 4.

**The four refusals, in one table, each with a displacement number** — all four re-rendered through
Drive this run on the tree's own bytes, exports kept:

| document | source | render | matched | missing | mean\|dy\| | median | on-extra-page |
|:--|--:|--:|--:|--:|--:|--:|--:|
| eq-matrix-05 | 1 page | 2 | 31 of 75 | 44 | 196.33 pt | 160.44 | 16 |
| 041122-Account_Opening_Form | 9 | 12 | 920 of 1255 | 335 | 146.54 pt | 114.01 | 109 |
| Account_Opening_Form_Fillable_filled | 9 | 12 | 922 of 1269 | 347 | 139.90 pt | 101.61 | 109 |
| Prakashan_Print_Fidelity_Handbook | 10 | 11 | 509 of 834 | 325 | 85.84 pt | 31.19 | 47 |

Any arm on these must beat that `mean|dy|` and must not raise `missing`. **Prakashan is the closest
and the most informative:** its per-page ink bottoms in the render are 693.5, 269.4, 308.6, 499.8,
774.8, 172.1, 832.7, 817.3, 101.8, 692.2, 835.0 against a source that fills every page to 828.2 —
**2 597 pt of dead space across the document** for one page of overflow. That is a block that will
not split, not a line-box deficit, and it is where the next run should go.


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 44 documents |
| 3 or more | 134 documents |

## Progress

| Check-instances passing | **9662** of 10456 (92.4%) on 240 documents |
| Check-instances still failing | **794** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - gverify-lo engines: 1 engine over the 231 row(s) that are not this tree's document vs 13 row(s) are the tree's document and were measured for it; gate snapshot: taken 2026-12-07 17:06 (264 h ago) vs the gate is answering with a snapshot older than two days; subagents: 2 deployed vs no FINDINGS filename carries explA-01, explB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.56%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **240** re-measured on this engine - **0** of the 240 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **4** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:16 | **reverted** | 0/4 | v5 reproduced on the tree bytes through Drive: dropping the two table-spacer paragraphs (1469+631 and 590+254 tw) takes eq-matrix-05 from 2 pages to 1, but matched-line displacement against the source |
| 17:25 | **reverted** | 0/4 | FOLD EVERY SUB-FLOOR w:line INTO w:before (line<240 -> 240, before reduced by the same twips, so before+line is invariant for a reader that honours exact; 121 declarations changed). Built from the tre |
| 17:25 | **reverted** | 0/4 | THE TWO TABLE SPACERS' PHANTOM LINE HEIGHT (w:line 631 and 254 -> 1, w:before untouched), on the tree's eq-matrix-05.docx. Still 2 pages; last-page ink bottom 183.3 -> 125.7 pt, so it recovers about 5 |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Three arms, three refusals, and each one was already in the tree as a finding or a hunch that could
> not be scored. What is new is that each refusal now carries a displacement number and the pipeline has
> a tool that produces one — a page-count arm judged on page count alone would have landed the spacer
> change today and moved every line of that document 63 pt further from where the page drew it. The
> engine was not touched, and the count is still 4.
>
> **The four refusals, in one table, each with a displacement number** — all four re-rendered through
> Drive this run on the tree's own bytes, exports kept:
>
> | document | source | render | matched | missing | mean\|dy\| | median | on-extra-page |
> |:--|--:|--:|--:|--:|--:|--:|--:|
> | eq-matrix-05 | 1 page | 2 | 31 of 75 | 44 | 196.33 pt | 160.44 | 16 |
> | 041122-Account_Opening_Form | 9 | 12 | 920 of 1255 | 335 | 146.54 pt | 114.01 | 109 |
> | Account_Opening_Form_Fillable_filled | 9 | 12 | 922 of 1269 | 347 | 139.90 pt | 101.61 | 109 |
> | Prakashan_Print_Fidelity_Handbook | 10 | 11 | 509 of 834 | 325 | 85.84 pt | 31.19 | 47 |
>
> Any arm on these must beat that `mean|dy|` and must not raise `missing`. **Prakashan is the closest
> and the most informative:** its per-page ink bottoms in the render are 693.5, 269.4, 308.6, 499.8,
> 774.8, 172.1, 832.7, 817.3, 101.8, 692.2, 835.0 against a source that fills every page to 828.2 —
> **2 597 pt of dead space across the document** for one page of overflow. That is a block that will
> not split, not a line-box deficit, and it is where the next run should go.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `explA-01` | diagnose why Google paginates the four refused docum | 17:23 | - | - |
| `explB-01` | synthesise the whole page-count history: 43 distinct | 17:23 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 17:02 → 17:27 · 24 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 46 |
| Longest silence | **8.9 min** — from 17:03:16, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **14 min of 24 = 60%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `############` |
| record - attempt, handoff, class rows | **1 min** | `##` |
| other - not attributed to a tool | **2 min** | `###` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `stage A: 4 google refusals; corpus warm on tree engine; measuring eq-matrix-05 with debugFlow`
- `stage A: verified store verdicts match tree bytes for all 4 refusals; designing the charge experiment`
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 202 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A, AND THE NUMBER IS STILL 4 (Google 4 refused / LibreOffice 0, all 244 current on 4c4ab5349244b4f2). TWO ARMS WERE MEASURED THROUGH DRIVE THIS RUN AND BOTH ARE WORSE - DO NOT REBUILD THEM: hRule=exact on the ruled/recut rows gives 14/14/19/2, and removing w:cantSplit from the same rows gives 14/14/19/2, against a base of 12/12/11/2 (attempts 168, 169). The exact numbers reproduce attempt 148, which already ran that family at 08:22 today. The 1.158 em Google line floor was confirmed a fourth time on seven purpose-built documents (70 paragraphs declared at 0.65 pt still take 2 pages; 57 take 1, 58 take 2; at 20 pt, 32 already overflow) - it is a CONFIRMATION of FINDINGS/18DEC-GOOGLES-LINE-BOX-IS-1-158-EM-MEASURED-... and not a discovery. WHAT IS ACTUALLY LEFT, read from the record: eq-matrix-05 has seven measured clearing arms and every one either creates a new refusal or costs the pixel leg (lineRule=auto puts 300_prescription_rx on 2 pages; autoBox=advance takes the corpus 4 -> 20 refused; the 240pt w:before shave costs eq-matrix share5 23.67 -> 38.79) - so its page count is KNOWN and the blocker is the new refusal, not the count. The same-baseline fragment merge is NOT the next lever: it clears eq-matrix 2->1 four times and has been refused four times (12 Dec 4 LO regressions; 13 Dec LO share5 25.48->42.20; 18 Dec 29 documents failing more of Google's 42 checks; 16 Dec spec only). The open question is the CHARGE MODEL, not the constant: attempt 148 replaced GOOGLE_LINE_EM 1.18 with the measured 1.158 and made all three forms worse. Full numbers and every source: FINDINGS/18DEC-GOOGLES-LINE-FLOOR-IS-1.16x-THE-FONT-AND-TWO-ROW-ARMS-ARE-WORSE-18DEC-relay.md

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
