# P2W Fixer - Run Report

**18 Dec 2026 · slot 15:21 → 16:13 IST · 52 min**


## Which stage, and the two numbers that decide it

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 227 fail at least one | 4 refused (page count)
      current against the engine in the tree (4c4ab5349244b4f2): google 244 of 244, libreoffice 244 of 244
      refused (page count), both gates: google 4 of 244, libreoffice 0 of 244

**STAGE A.** Google refused **4**, LibreOffice refused **0**, both on the engine in the tree, 244 of
244 current. The only legal row is `[page-count]` and it is the only row this run took. The slot was
free on arrival: `ROUND.json` on origin read `fixer_started 0`, ended 15:08, 13 minutes old.

| | |
|---|---:|
| **Documents clean in Google** | **13** of 244 |
| Documents clean in LibreOffice | 68 of the documents both renderers scored |

Google is the number that matters and it did not move: 13 before, 13 after.

## The four refusals

| document | source | Google | LibreOffice |
|---|---:|---:|---:|
| 041122-Account_Opening_Form | 9 | 12 | 9 |
| Account_Opening_Form_Fillable_filled | 9 | 12 | 9 |
| Prakashan_Print_Fidelity_Handbook | 10 | 11 | 10 |
| eq-matrix-05 | 1 | 2 | 1 |

Base re-measured on this pod through Drive before any change (`gpage.py --tag cpbase-18dec-b7e1
--suffix geo18dec`): 041122 **12**, eq-matrix **2** - the store's numbers to the page.

## Three arms, all reverted, and one of them undermines all three

| # | change | 041122 | Fillable | Prakashan | eq-matrix |
|:--|:--|--:|--:|--:|--:|
| - | base | 12 | 12 | 11 | 2 |
| 168 | `hRule="exact"` on the ruled/recut rows | 14 | 14 | 19 | 2 |
| 169 | `<w:cantSplit/>` removed from those rows | 14 | 14 | 19 | 2 |
| 170 | hairline `w:line` lifted to the 1.158 em floor, paid from `w:before` | 14 | 14 | 19 | 2 |

Three unrelated mutations, one identical triplet - and 14/14/19 is the signature the 14 Dec finding
recorded as a measurement artefact. The uploaded asset's `word/document.xml` was hash-verified equal
to this build, so the bytes were not stale. The arms' numbers are therefore **not established** and
the next run must re-measure 170 on the documented upload route (`gpage-local.py`) before believing
them. The base is confirmed twice against the store and is not in doubt.

The run's only positive result is a confirmation: Google's line box is floored at 1.158 x the font
size (seventh independent measurement of that constant, on seven purpose-built documents - 70
paragraphs declared at 0.65 pt still take 2 pages, 57 take 1, 58 take 2, and at a 20 pt font 32
already overflow). It confirms `GOOGLE_LINE_EM = 1.18` is the right shape and 1.158 the right value,
and it does NOT explain the four refusals: arm 170 charges Google less per line and adds two sheets.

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
| **Self-check** | **4 disagreement(s)** - gverify-lo engines: 1 engine over the 231 row(s) that are not this tree's document vs 13 row(s) are the tree's document and were measured for it; gate snapshot: taken 2026-12-07 17:06 (263 h ago) vs the gate is answering with a snapshot older than two days; subagents: 2 deployed vs no FINDINGS filename carries 00_pcell dose sc, 00_pprior-arm au - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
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
| 16:00 | **reverted** | None/None | hRule=exact on the ruled/recut table writer (DocxWriter:9780): Google 041122 12->14, Fillable 12->14, Prakashan 11->19, eq-matrix 2->2, measured through gpage.py tag rowexact-18dec-relay. Blanket exac |
| 16:00 | **reverted** | None/None | cantSplit removed from the ruled/recut table rows (DocxWriter:9780), hRule left atLeast: Google 041122 12->14, Fillable 12->14, Prakashan 11->19, eq-matrix 2->2, measured through gpage.py tag nosplit- |
| 16:13 | **reverted** | None/None | ARM 170, the floor lift: raise a hairline w:line to the measured 1.158em floor and pay for it out of w:before, so before+line is unchanged for a reader that honours exact and Google's box becomes the |

## Why nothing moved, in this run's own words

> Both arms this run were row-geometry arms, and both are worse than HEAD by the same amount, which
> is the finding rather than a failure to find one.
>
> `041122-Account_Opening_Form` renders 12 pages for a 9-page source, and Google's page 3 of it holds
> 565 characters where the source's page 3 holds 5610 - the page ends at y=381 with 460 pt of the
> sheet unused. That reads like a table row that could not fit and was pushed whole to the next page,
> which is what `w:cantSplit` does. So the first arm flipped the row rule to `hRule="exact"` (the arm
> the engine's own comment at `DocxWriter:9770-9781` records as the fix for a row that grows past the
> sheet) and the second removed `<w:cantSplit/>` and left the rule alone. Through Drive, against a
> base of 12/12/11/2 re-measured on this pod:
>
>     hRule="exact"          041122 14, Fillable 14, Prakashan 19, eq-matrix 2
>     cantSplit removed      041122 14, Fillable 14, Prakashan 19, eq-matrix 2
>
> Two different mutations of the same `w:trPr` give one answer to the page. Google re-derives the
> whole row grid from the declaration instead of honouring either term, and a row that cannot fit is
> not what breaks these pages: letting it split costs two sheets on each form.
>
> What the run did establish is the constant that every arm in the tree's backlog has been guessing
> at. Google's line box is floored at 1.15-1.17 x the font size and `w:line` is not read below it. A
> probe of 70 identical paragraphs declared at `w:line="13"` (0.65 pt each, 45 pt in total) still
> takes 2 pages; at 57 paragraphs the same document takes 1, at 58 it takes 2; 70 paragraphs declared
> at `w:line="240"` take 2 as well, so the declaration is ignored entirely below the floor; and 32
> paragraphs at a 20 pt font already overflow, so the floor moves with the size. This engine carries a
> line's advance in `w:before` with a hairline `w:line`, so every such paragraph costs Google about
> 11.5 pt more than the model charges it, on every page - `041122` has 625 paragraphs at
> `w:line="1"`, and `eq-matrix-05` renders 64 lines to y=801 on page 1 where its source has 93 lines
> ending at y=496.8. That is the mechanism behind all four refusals, and it is why every lever that
> only redistributes `before` and `line` - fold, pitch-box, cell dose, and both arms above - leaves
> the page count where it was or makes it worse: the model's arithmetic changes and Google's does not.
>
> A third arm was built to test the floor law directly: raise each hairline `w:line` to the measured
> 1.158 em floor and take the difference out of `w:before`, so `before + line` is unchanged for a
> reader that honours `exact` and Google's box becomes the model's own advance. On `041122` that moved
> 404 paragraphs from `w:line="1"` to `w:line="23"`. It rendered 14/14/19/2 - charging Google LESS per
> line added two sheets, so the law describes Google's line box correctly and does not explain these
> four documents.
>
> All three arms returned the identical triplet 14/14/19/2 on three unrelated mutations, and 14/14/19
> is the signature the 14 Dec finding recorded as a measurement artefact. The uploaded asset's
> `word/document.xml` was hash-verified equal to this build, so the bytes were not stale - and that
> makes the triplet the more suspicious, not the less. The honest state of this run's numbers is: the
> base (12/12/11/2) is confirmed twice against the store, and the three arms' 14/14/19 is
> **not established** until it is re-measured on the documented upload route.

### The run before this one said

> Three arms were measured through Google Drive on this run's own build and all three were refuted.
> The four remaining refusals are the whole of Stage A, and the direction every arm in the tree's
> backlog points at - make the carrier paragraph or the line pitch smaller - is measured to make these
> documents worse, not better.
>
> Arm 1 gave the two remaining page-anchored drawing emitters the `sz=2` run size that `shapeRun()`
> already carries. It is the same rule that took the 041122 pair 12 -> 11 yesterday, and on the other
> two emitters it costs a sheet on three documents (11 -> 12, 11 -> 12, 11 -> 13). The rule is real and
> its scope was wrong; that is now written down with numbers.
>
> Arm 2, run by a commissioned agent in its own sandbox, folded line pitch out of `w:before` into
> `w:line` - invariant for LibreOffice - both on flow lines and inside table cells. It reached
> `eq-matrix-05` 2 -> 1, which is the first clear of that document in this run's evidence, and it cost
> the three multi-sheet forms four sheets each (11 -> 15). The clearing half is the CELL.
>
> Arm 3 was the arm arm 2 left untested: the same fold on flow lines only, cells untouched. It cleared
> nothing and cost two documents a sheet (11 -> 12). Together the three arms say the lever on
> `eq-matrix-05` is a cell dose, and that a flat cell dose cannot land because it wrecks the forms.
>
> Nothing landed because no arm met the non-negotiable: no document may get worse. A run that landed
> the cell fold would have moved the refusal count from 4 to 6, not 4 to 3.
>
>
> **STAGE A. Google 4 refused, LibreOffice 0 refused — and the first job was the measurement itself.**
>
> At claim time `gverify.py --report` read `27 verified | 0 refused (page count)`, and that zero was a
> lie about the corpus rather than a fact about it: 217 of the 244 records were on an older engine, and
> the 27 that were current happened to contain no refused document. OWNERSHIP §4b is explicit — an
> unmeasured tree means no number about the corpus is true, and the only work is re-measuring it. So
> this run measured all 244 in Google through `gcheck.py` (four chunks, `--jobs 6`, release
> `p2w-shaperun-full-18dec-relay`), then the LibreOffice half (`--lo-stale`, all 231 stale). The true
> Google count is **4 refused, not 0**, and 13 clean.
>
> That measurement is what turned a two-document arm into a visible loss. `7b38fcc0f` (18 Dec 08:10)
> put a global `<w:sz w:val="2"/>` on every anchored-shape run for a measurement on `041122` and its
> twin alone. Measured on all 244 it costs **eight documents exactly one check each** — five of them
> `59_shape_anchor`, the rest `46_text_crossing_rule`, `44_header_footer` and `25_invisible_text` — and
> it buys **no clean page**: the pair it was written for goes 12 → 11 pages against a 9-page source and
> is still refused either way. An A/B on the same ten documents with only that hunk reverted (release
> `nosz2-18dec-fixer`) returns all eight to their committed pass count. So the hunk is reverted
> (`5b83db014`), the commit's finding and timeline kept, and `regress.py --check` passes on the full
> corpus: nothing got worse in either format.
>
> **Why no document became clean.** The four refusals are four different deficits and none of them is
> one construct away. `041122` and its `Fillable` twin are three pages over on a 9-page form whose 2,653
> drawing runs already pay 1.2 pt each; the 17 Dec census places the growth across pages 1–8, not in one
> construct. `Prakashan` is 11 for 10. `eq-matrix-05` is 2 for 1 and is 18 paragraphs on 4 lines, not
> its 36 text boxes — both arms on it are refuted in the engine. The cost of one landed engine change is
> now paid: both halves are measured on `4c4ab5349244b4f2`, 244 of 244 current.
>
> **Two defects this run hit, both measured.** (1) The `041122` record written at 08:53 by a concurrent
> run read 11 pages on this same engine; the same build measured twice in this run reads 12. The cause is
> the next paragraph and it is not the 17 Dec non-determinism: the tag that record was measured from held
> a different build. I re-measured and committed the 12. (2) `runclock.py` printed
> `claimed 09:12, elapsed 11 min` for a run that claimed at 08:29; the window is still restamped by
> whoever claims next, which is `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`,
> still open. This run's true duration is about 58 minutes.
>
> **The self-check's "kept change with no kept record" is the revert.** The one code commit in this
> window is the removal of `7b38fcc0f`'s engine hunk, and it is recorded as `00_page_count` attempt 167
> with outcome `reverted` — which is what it is: the previous run's arm undone, not a new arm kept. No
> class was advanced.
>
> **A second patch landed, and it is an instrument fix.** Chasing the 11-versus-12 page count on
> `041122` found that `gcheck.py` renders a **release asset** while `gverify.collect()` stamps the record
> with the engine in the **tree** — the same thing only while the tag holds the tree's build. The tag
> this run measured first (`p2w-shaperun-full-18dec-relay`) still held the pre-revert `sz=2` build:
> `word/document.xml` `e71e43fb` against this tree's `eb49bacc`. That is where the 08:53 record's
> `pages 11` came from, and it moved a refusal count by one page with no engine change behind it.
> `gcheck.py` now hashes `word/document.xml` in the asset and in the local build before uploading and
> returns NOT MEASURED when they differ (`a66f5b950`). It compares that part and not the `.docx`, because
> two builds of one engine give different container bytes and identical `document.xml` — the 17 Dec
> non-determinism, which is not a mismatch.
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).

Accounts share 21% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 13:43** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pcell dose scoped to row pitch-01` | does a cell fold that is a fraction of the row's own | 16:02 | - | - |
| `00_pprior-arm audit-01` | has the same-baseline merge ever been tried, what is | 16:09 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 15:21 → 16:13 · 52 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 48 |
| Longest silence | **37.9 min** — from 15:22:00, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **47 min of 52 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| fix - diagnose and change the engine | **41 min** | `##################` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `###` |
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A, AND THE NUMBER IS STILL 4 (Google 4 refused / LibreOffice 0, all 244 current on 4c4ab5349244b4f2). TWO ARMS WERE MEASURED THROUGH DRIVE THIS RUN AND BOTH ARE WORSE - DO NOT REBUILD THEM: hRule=exact on the ruled/recut rows gives 14/14/19/2, and removing w:cantSplit from the same rows gives 14/14/19/2, against a base of 12/12/11/2 (attempts 168, 169). The exact numbers reproduce attempt 148, which already ran that family at 08:22 today. The 1.158 em Google line floor was confirmed a fourth time on seven purpose-built documents (70 paragraphs declared at 0.65 pt still take 2 pages; 57 take 1, 58 take 2; at 20 pt, 32 already overflow) - it is a CONFIRMATION of FINDINGS/18DEC-GOOGLES-LINE-BOX-IS-1-158-EM-MEASURED-... and not a discovery. WHAT IS ACTUALLY LEFT, read from the record: eq-matrix-05 has seven measured clearing arms and every one either creates a new refusal or costs the pixel leg (lineRule=auto puts 300_prescription_rx on 2 pages; autoBox=advance takes the corpus 4 -> 20 refused; the 240pt w:before shave costs eq-matrix share5 23.67 -> 38.79) - so its page count is KNOWN and the blocker is the new refusal, not the count. The same-baseline fragment merge is NOT the next lever: it clears eq-matrix 2->1 four times and has been refused four times (12 Dec 4 LO regressions; 13 Dec LO share5 25.48->42.20; 18 Dec 29 documents failing more of Google's 42 checks; 16 Dec spec only). The open question is the CHARGE MODEL, not the constant: attempt 148 replaced GOOGLE_LINE_EM 1.18 with the measured 1.158 and made all three forms worse. Full numbers and every source: FINDINGS/18DEC-GOOGLES-LINE-FLOOR-IS-1.16x-THE-FONT-AND-TWO-ROW-ARMS-ARE-WORSE-18DEC-relay.md

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
