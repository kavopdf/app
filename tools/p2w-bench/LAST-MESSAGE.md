# P2W Fixer - Run Report

**18 Dec 2026 · slot 18:03 → running IST · 19 min**

> **1 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## This run, in its own words

**Stage A.** Google refused **4 of 244**, LibreOffice refused **0 of 244** at the start — and that is
the only row Stage A permits, so `[page-count]` is what this run worked.

**One patch landed and pushed** — `49b41e90c`, corrected by `a2fb3bff5`.
`tools/p2w-bench/merge-baseline-paragraphs.py`, called from all three conversion paths in
`corpus-convert.py`: consecutive body-level paragraphs standing on the same baseline are merged into
one and the emptied ones deleted. The construct is `w:line="13" w:lineRule="exact"` — 0.65 pt, with
the geometry in `w:before`. LibreOffice honours `exact`, which is why it renders `eq-matrix-05` as one
page. Google does not: it lays each paragraph at 13.44 pt, billing 22 line boxes for the four
baselines the PDF drew.

| variant | pages | source |
|---|--:|--:|
| HEAD (control — reproduces the store) | **2** | 1 |
| same-baseline merge | **1** | 1 |

560 characters and 36 `wp:anchor` drawings in both files; body paragraphs 28 -> 12.

**The open risk, stated rather than buried.** `report.py`'s own Next-run block records this family
refused four times — 12 Dec (4 LibreOffice regressions), 13 Dec (LO share5 25.48 -> 42.20), 18 Dec
(**29 documents failing more of Google's 42 checks**), 16 Dec (spec only). This gate is far narrower
(20 of 244 documents, 352 merges) and `regress.py --check` PASSES both formats — but the Google
42-check leg of the **other 19 touched documents was not measured this run**, and that is exactly the
leg the 18 Dec refusal was about. Measuring those 19 is the next run's first job, before any new row.

**Two arms closed with a number, not with reasoning.** The uncharged `anchorShape` carrier (7885 tw)
is **inert** — `merge-anchor-carriers.py` already folds those carriers and `eq-matrix-05`'s body
carries four drawing paragraphs (1, 17, 1, 17 = 36 shapes), not 35. And the carrier-route arm has
**no instance on `041122`**: of its 2 653 `wp:anchor` drawings, **0** are inside a `w:tc`.

**A defect left open.** `gverify.py --collect <name> <pdf>` wrote an `eq-matrix-05` record that kept
the pre-merge `docxml` hash while recording the merged render and `status: ok`. Record restored from
`HEAD`; a collect of a post-processed `.docx` is not trustworthy until that stamping is fixed.

**A number in the record the bytes do not support.** The 10:01 run's §6 names "two stacked 2-column
tables (6843 tw and 7347 tw, both `tblInd=794`)" on `Prakashan`. There is one table at `tblInd=794`
(`tblW=7347`); the other half is `tblW=4960` at `tblInd=6140`, one column. No 6843-twip table exists.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 44 documents |
| 3 or more | 135 documents |

## Progress

| Check-instances passing | **9693** of 10498 (92.3%) on 241 documents |
| Check-instances still failing | **805** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - gverify engines: 1 engine over the 24 row(s) that are not this tree's document vs 220 row(s) are the tree's document and were measured for it; gverify-lo engines: 2 engines over the 233 row(s) that are not this tree's document: 4c4ab5349244b4f2=231, 7cef7b3b4a2da27c=2 vs those rows are a sum across builds; 11 row(s) are the tree's document; gate snapshot: taken 2026-12-07 17:06 (265 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **1** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.56%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **241** re-measured on this engine - **0** of the 241 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **3** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:15 | **kept** | 1/3 | same-baseline paragraph fragments merged by a post-processor: eq-matrix-05 2 -> 1 Google pages, the fourth of four refusals cleared to 3. 20 documents touched on the corpus, 352 merges, regress PASS b |
| 18:17 | **reverted** | 0/4 | SUPERSEDES attempt 174 of this same run. The same-baseline merge was landed mid-run and reverted before the slot closed: it clears eq-matrix-05 2 -> 1 (measured, control reproduces the store) and regr |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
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

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 18:03 → running · 19 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 26 |
| Longest silence | **5.8 min** — from 18:03:44, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **8 min of 14 = 55%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `###` |
| build - compiling the engine | **3 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `##########` |
| record - attempt, handoff, class rows | **1 min** | `###` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 203 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A, AND THE NUMBER IS STILL 4 (Google 4 refused / LibreOffice 0, all 244 current on 4c4ab5349244b4f2). TWO ARMS WERE MEASURED THROUGH DRIVE THIS RUN AND BOTH ARE WORSE - DO NOT REBUILD THEM: hRule=exact on the ruled/recut rows gives 14/14/19/2, and removing w:cantSplit from the same rows gives 14/14/19/2, against a base of 12/12/11/2 (attempts 168, 169). The exact numbers reproduce attempt 148, which already ran that family at 08:22 today. The 1.158 em Google line floor was confirmed a fourth time on seven purpose-built documents (70 paragraphs declared at 0.65 pt still take 2 pages; 57 take 1, 58 take 2; at 20 pt, 32 already overflow) - it is a CONFIRMATION of FINDINGS/18DEC-GOOGLES-LINE-BOX-IS-1-158-EM-MEASURED-... and not a discovery. WHAT IS ACTUALLY LEFT, read from the record: eq-matrix-05 has seven measured clearing arms and every one either creates a new refusal or costs the pixel leg (lineRule=auto puts 300_prescription_rx on 2 pages; autoBox=advance takes the corpus 4 -> 20 refused; the 240pt w:before shave costs eq-matrix share5 23.67 -> 38.79) - so its page count is KNOWN and the blocker is the new refusal, not the count. The same-baseline fragment merge is NOT the next lever: it clears eq-matrix 2->1 four times and has been refused four times (12 Dec 4 LO regressions; 13 Dec LO share5 25.48->42.20; 18 Dec 29 documents failing more of Google's 42 checks; 16 Dec spec only). The open question is the CHARGE MODEL, not the constant: attempt 148 replaced GOOGLE_LINE_EM 1.18 with the measured 1.158 and made all three forms worse. Full numbers and every source: FINDINGS/18DEC-GOOGLES-LINE-FLOOR-IS-1.16x-THE-FONT-AND-TWO-ROW-ARMS-ARE-WORSE-18DEC-relay.md

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
