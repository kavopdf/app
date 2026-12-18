# P2W Fixer - Run Report

**18 Dec 2026 · slot 13:59 → 15:08 IST · 1h 09m**



## Which stage, and the two numbers that decide it

    python3 tools/p2w-bench/gverify.py --report | head -4
      243 verified | 13 pass every check offered | 226 fail at least one | 4 refused (page count)
      current against the engine in the tree (1961659919132442): google 243 of 243, libreoffice 244 of 244
      refused (page count), both gates: google 4 of 243, libreoffice 0 of 244

**STAGE A.** Google refused **4**, LibreOffice refused **0**, both measured on the engine this run
built and measured on. The only legal row is `[page-count]`; no other row was taken. The slot was
**free** when this run arrived (`ROUND.json` on origin: `fixer_started 0`, last beat 101.8 min old).

| | |
|---|---:|
| **Documents clean in Google** | **13** of 243 |
| Documents clean in LibreOffice | **67** of 243 |

## The four refusals, and the base this run measured itself

| document | source | Google | LibreOffice | was |
|---|---:|---:|---:|---:|
| 041122-Account_Opening_Form | 9 | 11 | 9 | 11 |
| Account_Opening_Form_Fillable_filled | 9 | 11 | 9 | 11 |
| Prakashan_Print_Fidelity_Handbook | 10 | 11 | 10 | 11 |
| eq-matrix-05 | 1 | 2 | 1 | 2 |

The base was measured on this pod through Drive (`gpage.py`, release `headbase-18dec-relay2`) before
any change, and it reproduced the store to the page, so every arm below is comparable to it.

## The three arms, each a Drive count on this pod's own build

| # | change | 041122 | Fillable | Prakashan | eq-matrix | outcome |
|:--|:--|--:|--:|--:|--:|:--|
| - | HEAD base | 11 | 11 | 11 | 2 | - |
| 167 | `sz=2` on the `anchoredPicture()` and `anchorShape()` drawing runs | 12 | 12 | 13 | 2 | **reverted** |
| 168 | flow-only pitch fold: 150 tw of `w:before` into `w:line`, cells untouched | 12 | 12 | 11 | 2 | **reverted** |
| agent | pitch fold, flow **and** cells (own sandbox, own tags) | 15 | 15 | 12 | **1** | not landed |

What the three together establish, and what the next run should take:

1. **`sz=2` does not generalise.** Good on `shapeRun()` (12 -> 11 yesterday), bad on the other two
   page-anchored emitters (+1 sheet on three documents).
2. **`eq-matrix-05` 2 -> 1 is reachable, and the clearing half is the TABLE CELL** - not the carrier,
   not the flow line. At a flat 150 tw it costs the three forms four sheets each. What is left is a
   cell dose scoped to a fraction of the row's own pitch; the cell-only variant is the control.
3. **Shrinking a carrier paragraph's line box adds sheets.** Two arms moved it that way and both made
   it worse - the opposite sign to what the carrier theory predicts.

Full write-up: `FINDINGS/18DEC-THE-CARRIER-AND-PITCH-DIRECTION-IS-REFUTED-ON-THREE-ARMS-18DEC-relay.md`.

## Gates, on the tree as it is left

    regress.py --check                        PASS - nothing got worse in both formats
    txt-gate/regress-txt-gate.sh              GATE PASSED
    corpus-convert.py --status                244 cached, engine 1961659919132442 (this run's build)

`DocxWriter.java` was returned to HEAD; nothing was left applied. Attempts 167 and 168 are in
`ATTEMPTS.json` as `reverted`, with these numbers.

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
| **Self-check** | **5 disagreement(s)** - kept change: 1 code commit(s) in this window, first: revert: the sz=2 drawing run costs 8 documents a vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; gverify-lo engines: 1 engine over the 231 row(s) that are not this tree's document vs 13 row(s) are the tree's document and were measured for it; gate snapshot: taken 2026-12-07 17:06 (262 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 14:42 | **reverted** | 0/None | full-corpus Google re-measure: 7b38fcc0f's global sz=2 drawing run costs 8 documents one check each (5x59_shape_anchor, 46_text_crossing_rule, 44_header_footer, 25_invisible_text) and buys no clean pa |

## Why nothing moved, in this run's own words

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

### The run before this one said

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

Accounts share 16% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 13:43** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 13:59 → 15:08 · 1h 09m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 51 |
| Longest silence | **10.1 min** — from 14:43:13, after `heartbeat from a run that does not hold fixer: re-measuring the LibreO` |
| Silences over 2 min | 11 |
| Time with no tool call | **65 min of 69 = 94%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| fix - diagnose and change the engine | **6 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **45 min** | `##################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 8 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 15 min, found dead, no beat`
- `re-measuring the Google leg on the tree engine, chunk 1 of 4`
- `re-measuring the Google leg on the tree engine, chunk 2 of 4`

## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## The state changed under this run, and here is the live reading

Another fixer run on this slot landed an engine change and re-measured while this one was writing.
At the end of this run the live tools read:

    python3 tools/p2w-bench/gverify.py --report | head -8
      244 verified | 13 pass every check offered | 227 fail at least one | 4 refused (page count)
      current against the engine in the tree (4c4ab5349244b4f2): google 244 of 244, libreoffice 244 of 244
      refused (page count), both gates: google 4 of 244, libreoffice 0 of 244
        Google refused: 041122-Account_Opening_Form              renders 12, source 9
        Google refused: Account_Opening_Form_Fillable_filled     renders 12, source 9
        Google refused: Prakashan_Print_Fidelity_Handbook        renders 11, source 10
        Google refused: eq-matrix-05                             renders 2, source 1

    python3 tools/p2w-bench/pagecount.py | tail -3
      Google refused 4, LibreOffice refused 0, refused by both 0, Google-only 4

So the stage and the count are unchanged - **Google 4 refused, LibreOffice 0** - and the 041122
pair now reads 12 on the tree's engine `4c4ab5349244b4f2`, where this run's own Drive count on
`1961659919132442` read 11. Both are real measurements of different builds; the arms above were all
measured against the 11 base on one engine, which is what makes them comparable to each other.
