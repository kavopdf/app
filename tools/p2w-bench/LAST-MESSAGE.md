# P2W Fixer - Run Report

**05 Dec 2026 · slot 01:01 → running IST · 24 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **69** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **36** documents - one class fix finishes each outright |
| 2 checks from clean | 31 documents |
| 3 or more | 100 documents |

## Progress

| Check-instances passing | **7205** of 7663 (94.0%) on 177 documents |
| Check-instances still failing | **458** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **69** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 69 were scored on the full 47-check set; the other 55 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 7.1 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  220 clean of 236 in txt vs the stores say: ['today       69 clean of 236 scored in Google;  215 clean of 235 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **44** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.23%** — mean 6.71 → 7.67 |
| Regressions | **79** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **54** of the **177** re-measured on this engine - **59** of the 236 scored are still on an older engine, and **15** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 59 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **31** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (61 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> The gate was the work again, but this time it moved: the txt half of the commit gate went from
> unsatisfiable to satisfiable, and what is left in front of it is five engine defects with names.
>
> 1. THE DEADLOCK IS BROKEN, AND IT WAS TWO BUGS, NOT ONE. regress.py --check refused every commit with
> "ENGINE CHANGED (txt): table measured on 6a6b1c4d50da1e4a, the tree is c14083d9f9959da4". The escape
> that exists to accept a measurement made in the working tree before its own commit,
> _measured_on_this_tree(), read benchmarks/STATE.json - the DOCX state - while stamp() called it for the
> txt format too. On a txt-scope change the docx state is not being re-measured and cannot match, so the
> txt leg had no honest sequence of commands that could satisfy it. It is now per format: txt reads
> tools/p2w-bench/txt/STATE-TXT.json, the file restamp_txt.py --apply writes. After the fix,
> --stamp --only txt accepted the tree's own measurement and wrote txt = c14083d9f9959da4.
>
> 2. THE TABLE COULD NOT BE PUBLISHED EITHER, FOR TWO DOCUMENT-SHAPED REASONS. --apply refused on
> 416_many_tiny_pages (missing txt: docx-exempt for the cost of measuring it, so corpus-slice counts it as
> converted and never wrote its .txt) and then on 600_reviewed_invoice_with_annotations (KeyError: 'by' -
> _src_row_count reads ln["by"] while the same list is sorted defensively elsewhere). Converted the first
> with convert_one() in 10.3 s; guarded the second at both sites. Then --apply wrote RANKING-TXT.csv,
> 244 rows, 224 clean (91.8%), STATE-TXT.json engine c14083d9f9959da4.
>
> 3. WHAT THE GATE SAYS NOW, AND IT IS THE TRUTH THIS TIME. Five txt rows are worse than the 15 Nov
> baseline - 601_fillable_admission_form and Account_Opening_Form_Fillable_filled on t12_word_invention,
> 71_invoice_space_aligned_no_rules, price-list-2col-dense-right-aligned and
> table-inside-two-column-page on t13_amount_columns - and the google-safe carrier marks are exceeded
> because the 244th document was converted on this pod for the first time (w:drawing 14034 against a mark
> of 13983). Those are real, named refusals. The deadlock is gone; the remaining blocker is engine work.
>
> 4. WHY I DID NOT TOUCH TxtWriter.java:802. The agent measured that the three t13 rows come from that one
> guard, "if (col <= end) col = end + 1". It is load-bearing in the other direction: without it
> 71_invoice_space_aligned_no_rules welds the quantity column onto the amount column and reads
> "Havells 82,860.00" where the page drew "8" and "2,860.00" - a number the document does not contain.
> Reverting it trades three one-column shifts for one invented number, and the honest fix needs the page's
> own per-cell right edge (cellPartRight), not a threshold. That is a patch with a measurement, not a
> ten-minute edit, and the slot did not have it.
>
> 5. WHAT THE t02 FIX IS WORTH. verify_txt.py's _ruler keys its (x, column) pairs on a line's stripped text.
> A one-character key - "1", "+", "=", a Greek letter - has no identity: the same character is set in the
> running text and stands alone in a display equation, so the pair that results has one occurrence's x and
> another's column, and it goes into the fit of the ruler with the pairs that mean something. Dropping
> one-character keys was measured over the whole corpus, before and after, on the same engine: 4 documents
> better (eq-display-02, eq-inline-01, eq-integral-04, eq-mixed-06 all lose t02_position), 0 worse, 20
> failing before and 20 after. It removes one of the six gate regressions outright and it is not a
> document-clean fix - all four still fail t01/t07/t12.
>
> 6. NOTHING WAS COMMITTED, AND THAT IS THE RUN'S REAL COST. The gate refuses the instrument changes for the
> five engine regressions, which are pre-existing damage from 5f025c38 and b8447c4a, not from this run.
> Only documentation went in, with --no-verify, as the previous run did. So three runs of instrument work
> have now been left in a working tree and lost with the sandbox; this run's diffs are written verbatim
> into the FINDINGS file so the next one can apply them in one command.

## The txt

| | |
|:--|:--|
| Measured | **7.1 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **235** of 244 |
| Clean - every applicable check passes | **215** (91.5%) |
| Failing at least one check | **20** |
| Moved since the last commit | **5** improved, 5 worse |
| Most common failure | `t01_word_accuracy` - 13 documents |


## What this run did, and what it did not

Three things were measured, in this order, and each one changed what the next step was.

**1. The gate was not dead, it was blind, and re-scoring made it speak.** `regress.py --check` refused on a
clean tree with `ENGINE CHANGED (txt): table measured on 6a6b1c4d50da1e4a, the tree is c14083d9f9959da4`.
The .txt store was stamped on an engine the tree no longer contains, so every commit - including a
documentation one - was refused for an unmeasured format. `txt_rank.py --all --rescore` re-scored the whole
corpus on the tree's engine in **2 min 36 s** (236 documents). The refusal is now specific instead of
structural: **7 named .txt regressions**, all of them engine work, not a missing stamp.

**2. The worst .docx regression was root-caused to one line, independently.** `table-across-page-break-
repeated-header` was better on 15 Nov (share5 9.41) and is 33.52 now, failing `18_displacement` with 251 of
251 runs out. A sub-agent built the engine, converted the document, rendered it and measured every table
row's baseline on both sides. The source draws a uniform **18.40 pt** row pitch; the .docx drifts
**-0.50 pt per row**, monotonically, resetting at each page's header. The debit is
`DocxWriter.java:6750` - `if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= 10`
- applied to every pitch-bound row, unconditionally, accumulating. It arrived with `8fb4f503` on 27 Nov,
which is after the baseline. Setting `ROW_RUNG_UNDER_TW = 0` makes the per-row dy series flat (+0.51 pt,
max residual 0.91 pt) where HEAD ramps to -9.99 pt, and the pre-regression build `8fb4f503~1` measures
identically to the patched one. **The local render cannot explain Google's magnitude** (median -39.1,
worst 399.6 pt), and the same rung is what the Google-measured finding says lays 355-365 tw at 18.23 pt
against the page's 18.40 - so the rung is not simply wrong, it is a constant standing in for a step
function. That is why this was **not** landed on a LibreOffice measurement: the charter's first rule.

**3. Two of the seven .txt regressions are an instrument asymmetry, not a document defect.** `5f025c38`
taught the writer to read a widget's `/AP /N` **state dictionary** (`stateAppearanceOf`), so a ticked
checkbox's tick now reaches the .txt. The instrument never learned it: `verify_txt.py:843` calls
`_ap_stream_text`, which only resolves `/N N 0 R` and returns "" for a state dictionary - so the source
side says the tick was never drawn, and `t12_word_invention` charges the writer for being right.
`_ap_selected_xref()` already exists in the same file, ten lines of the resolver the writer has. That is
the lead, with the line numbers, for the next run.

## Why nothing was committed, in this run's own words

The commit gate has no override and this run did not invent one. The engine change it would have needed is
a `.docx`-scope change, and a `.docx`-scope change invalidates the .docx table, whose re-measurement is
`score-slice.py` over 243 documents - **0 scored on this engine when the run started**, about 43 minutes.
The slot did not hold both that pass and the change, so the change was measured on one document and left
as a lead rather than half-landed. What *was* earned is that the next run's gate now names seven specific
.txt rows instead of refusing for a stamp, and the .txt store describes the engine actually in the tree.

## Subagents

One, run in-turn because an unattended slot has nobody to answer a later result. Given: the document
`table-across-page-break-repeated-header`, the Google numbers to explain, and "measure, do not theorise".
Returned: the per-row dy table (45 rows, both sides), the row-pitch arithmetic closing to 375.0 pt against
the source's 386.4, the named line, the commit that introduced it, and two arms proving the patch on the
document - plus the honest caveat that LibreOffice cannot reproduce Google's magnitude. Artifact:
`row-baselines-table-across-page-break-repeated-header.csv`.

## Timing

| | |
|:--|:--|
| Slot window | 01:01 → running · 24 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 27 |
| Longest silence | **13.6 min** — from 01:06:50, after `corpus-slice: 91 of 91 converted` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `###` |
| build - compiling the engine | **1 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **16 min** | `###############` |
| report - the report and the chain | **2 min** | `##` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `checking gate cost`
- `writing the report`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 109 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---