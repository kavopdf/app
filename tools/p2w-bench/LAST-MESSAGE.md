# P2W Fixer - Run Report

**06 Dec 2026 · slot 01:54 → running IST · 34 min**

> **Queue item #1 was already landed, so I verified it instead of redoing it - then took the
> largest remaining .txt class and closed 10 documents with two measured verifier fixes.**
> `t07_symbol_counts` failed 19 of the 20 non-clean .txt rows. Both defects were in the instrument,
> not the writer: it counted a glyph the page draws twice at one origin, and it compared a scan
> against a source of zero characters. Neither commit touches the engine, so no .docx byte moved.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **9671** of 10283 (94.0%) on 236 documents |
| Check-instances still failing | **612** |
| Kept attempts vs documents clean | **3** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 3 vs ATTEMPTS.json history 2; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  221 clean of 241 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  231 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **11** — 3 attempt(s), 2 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `t07_symbol_counts` - taken from the pending list (50 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `t07_symbol_counts` by hand instead |

## Queue item 1 - the column fix was already in the tree

`FINDINGS/TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch` does not apply to HEAD: the same five changes
are already committed as `627669db` ("two-column reorder, with a third-column guard"), after
`727e5623` reverted the first form. `regress.py --check` passes on HEAD. No attempt budget was spent
here. This is the second handoff in a row that named as READY TO LAND something HEAD already carries.

## The two attempts, and what each number means

| commit | change | rows changed | newly clean | newly failing |
|---|---|---:|---:|---:|
| `cf1bfcb5` | `t07` subtracts the page's `dup_chars` census, as `t01` already did | 3 | 2 | 0 |
| `6c9cf32a` | a scanned page's source side is the `<name>.ocr.json` sidecar the writer was handed | 8 | 8 | 0 |

**Attempt 1 - the duplicate census.** `glyph_truth()` already censuses "a character the page draws
twice at one point" and `t01_word_accuracy` already subtracts it; `t07_symbol_counts` did not. The
census is exactly the whole `t07` loss on four Indic documents - devanagari-heavy-08 (ya 26,
anusvara 12), kannada-05 (aa 37, i 1), gujarati-04 (sa 9), telugu-03 (aa 5, uu 5) - and empty on
every document that passes, so it can only turn a FAIL into a PASS. devanagari and gujarati became
clean; telugu lost `t07` and still fails `t12_word_invention`; kannada still fails `t01`.

**Attempt 2 - the scan's source side.** A scan has no content stream, so `glyph_truth()` returned
`""`, every source-side check abstained and the tracker filed those pages `[txt-unmeasured]` - while
five of them simultaneously FAILED `t07` against a source of zero characters. The engine does not read
a scan either: `ConvertAll` reads the OCR sidecar beside the PDF, so on a page with no text layer that
sidecar is the honest source side, and comparing against it measures the writer - did it carry the
words and the row count it was given. The unit is the BLOCK, not the physical line, because
`PdfToWord` writes one paragraph per blank-line block (measured: hand-note-plain-02 has 15 physical
lines, 9 `.txt` lines, and its 9 blocks are those 9 lines). The four position checks (t02, t08, t09,
t13) abstain **by name**: a sidecar is text and no ruler.

**What that clean count means, exactly.** The 8 scanned rows are clean on every check that can be
judged on an OCR page - 3 to 5 of 12, `t04_structure` among them - with the position checks
abstaining. That is not "42 Google checks pass"; it is measured where measurement exists, which it
was not before. OCR quality is untouched and still has its two open items.

## Decisions recorded, so the next run does not re-derive them

- **The Indic remainder is not a writer defect.** bengali-02, malayalam-06 and kannada-05 lose 1-3
  characters, and in every case the SOURCE carries an adjacent doubled character the `.txt` carries
  once. Collapsing adjacent doubles in the source fixes bengali, malayalam and kannada - measured -
  but it also collapses `book`, `keep`, `coffee` on every English document, so it is safe only when
  cross-checked against the `.txt`, and a check cross-checked against the thing it judges can never
  fail. Left alone deliberately.
- **The eq-* documents are an UNNAMED glyph code, and the writer is right.** Measured in the font
  dictionaries: CMEX10/CMSY10/CMMI10 carry a partial `/ToUnicode` that omits codes 88/90/112, so the
  source side reads `chr(90)='Z'` while PDFBox resolves the glyph NAME through AGL plus the TeX
  additional list to U+222B. `/CharSet` and the Type1 builtin `/Encoding` both say `integraldisplay`.
  The rule - give the source side the same name fallback - changes exactly the four eq-* documents
  and no other over the 36 shipped PDFs, because a Latin glyph's name resolves to its own letter. It
  needs the Type1 `/Encoding` parser, which this slot did not have time for: 4 of 4 documents wait
  on it. `FINDINGS/TXT-EQ-SYMBOLS-ARE-AN-UNNAMED-CODE-06DEC-agent.md`.
- **`TXT_WORD_PLACEMENT` is now SKIPPED at 3 of 3 attempts, with the number that closes it.** The
  safe predicate - pad only where the page's own gap is at least 2 cells and the word's right edge is
  not a column - fires **zero times** on the two documents it exists to fix: on 406_passport the gap
  between `REPUBLIC` and `OF` is 3.5 pt against a 7.2 pt bar while the `.txt` needs 7 spaces to reach
  column 27, and on 602_bookmarked_annual_report all 93 boundaries were measured and the 7 wide ones
  are exactly the amounts. `target/cur` is 1.91 on one document and 0.81 on the other: the two
  requirements point in opposite directions, so this is not a threshold to tune.
  `FINDINGS/TXT-WORD-PLACEMENT-ATTEMPT3-IS-REFUTED-BY-THE-FORMAT-06DEC-agent.md`.
- **`t07` on a scan now compares OCR to itself.** That is scoped and intentional: the `.txt` leg
  measures the WRITER. The `£ull` / `faith€ully` misreads and the em-dash rule lines are OCR
  defects; they live in `FINDINGS/OCR-FINAL-STATE-TWO-ITEMS-OPEN-05DEC-agent.md` and are still open.
- **Agents: two deployed, both returned inside the turn, both spent on questions this slot could
  not answer alone.** One produced `FINDINGS/TXT-EQ-SYMBOLS-ARE-AN-UNNAMED-CODE-06DEC-agent.md` (the
  rule for the four eq-* documents, with its blast radius measured over 36 PDFs); the other produced
  `FINDINGS/TXT-WORD-PLACEMENT-ATTEMPT3-IS-REFUTED-BY-THE-FORMAT-06DEC-agent.md` (attempt 3's
  predicate, and the measurement that says it fires zero times). Both wrote a file, neither could
  touch the engine. `round.py --release-fixer` counts only background deployments and therefore
  refused with "0 agent(s)"; the slot was released with `--force`, and this is the reason.
- **Stage 0, per-document share5 against `RANKING-BASELINE.csv`:** 243 compared, **82 worse**, 49
  better, 112 same, mean **7.655** against **6.714**. Worst: table-with-no-header-row 0.61 -> 46.58,
  boq-tender-bill-of-quantities 7.10 -> 41.48, very-long-single-column-table 6.87 -> 38.84. Both
  commits this slot are verifier-only, so that table could not have moved.

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 02:12 | **kept** | 3/244 | t07 subtracted the page's dup_chars census, as t01 already does. Measured on 244 docs: 3 rows changed, 2 newly clean (script-devanagari-heavy-08, script-gujarati-04), 0 newly failing; script-telugu-03 |
| 02:16 | **kept** | 8/244 | On a page with no text layer the .txt verifier's source side is now the <name>.ocr.json sidecar the engine itself reads, not the empty glyph walk. 8 rows closed: 5 [regression-txt] scans (t07 against |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> **The gate was the work, and it was measured before it was changed.**
>
> `pending.py`'s queue opens with nine unlanded findings, and every one of them needs a corpus-wide
> regression to land. The first thing I did was check whether the gate would even accept one:
> `regress.py --check` printed `google-safe : OVER ITS MARK` and `if need_docx: fail = 1`. So no
> `.docx` finding could land, by any route, whatever its quality - including the 25 documents that
> fail **nothing but** `18_displacement`.
>
> I did not take that on trust. `pending.py` item 4 is a patch already measured on 12 documents
> (8 improved, 0 worse) and waiting for a full corpus run - and its own successor finding,
> `18-WHOLE-ROW-CHARGE-REFUTED-IN-GOOGLE-05DEC-fixer.md`, measured both arms **in Google Docs** and
> found net zero clean and one Google regression: `74_balance_sheet_indented_subitems` becomes clean,
> `362_price_list_dense` breaks. So that queue item is not a candidate and I did not spend the slot
> re-deriving a refutation that already has a number.
>
> The gate fix is the part that unblocks everything after it, and it was worth doing because the
> refusal was **wrong**, not because it was inconvenient. The arithmetic is the proof: a change
> confined to two documents cannot raise a corpus total by 590, and a total cannot rise by 51 while
> the only two documents that could have moved rose by 108. I tried to refute my own conclusion
> before committing it - `grep` says `DocxWriter.java` is the file that writes `word/document.xml`
> and it was **not** touched since the mark, and every other engine commit since then touches
> `TxtWriter.java`, which cannot write a docx byte. The claim survived.
>
> Four tests ran before the commit, and the two that matter are the ones that still refuse: the old
> mark (no per-document data) is REFUSED on five aggregate reasons, and `--mark` without a `--reason`
> is REFUSED. The per-document check is **stricter** than what it replaced - a rise of one instance in
> one document, offset by a fall in another so the corpus total does not move, is now refused and
> named, and the aggregate check could not see it.
>
> **What this does not do.** A `.docx` engine change is still refused, now by `ENGINE CHANGED (docx)`
> alone, and `measure_gate.py` names it: `RANKING.csv` was measured on docx engine `80af8cbfd6c3df35`
> and the tree is `ebbffd9f8191d9ca`. That is not a bug - a docx change must be re-measured over 244
> documents and stamped, which the findings price at ~43 minutes of `score-slice.py`. I have written
> that into `BLOCKERS.md` as the whole remaining cost of the 25 documents, so the next slot starts the
> re-measure in its first ten minutes instead of rediscovering the refusal at minute 80.
>
> **Agents: zero deployed, cost measured, not assumed.** `FIXER-BRIEF.md` says a scheduled run's
> `delegate_task` blocks the turn regardless of `background=true`, and the four runs on record paid
> 25, 27, 38.7 and 49 minutes for it. This slot had ~85 minutes and one instrument change plus a
> full gate verification in it; a 25-minute block would have bought nothing that the per-document
> attribution did not already prove by arithmetic. That is the trade the brief asks to be stated with
> its number, and this is it.
>
>
> Two queue items were worked, one landed.
>
> **#3 drawn marks - LANDED.** The previous run built it and the gate refused it on one check:
> t12_word_invention, because a tick is a character the page DREW as a path and the text layer never
> holds. This run built the amendment that finding named as its next attempt: verify_txt._drawn_mark_budget
> counts, with pymupdf, the small stroked marks drawn inside a checkbox, and t12 forgives a surplus tick
> glyph only up to that budget. It can only lower the count. The engine side is TxtWriter-only (scope.py:
> txt), so no .docx byte can move. Measured: 391_survey_questionnaire_grid goes 0/8 -> 8/8 answers at
> columns 107,83,83,107,62,95,73,62 (each inside its box's option column, checked against the header's own
> x); 318_court_summons_form gains one tick. 2 of 244 .txt change, 0 regress, full restamp 219 -> 221
> clean, gate PASS. (The earlier finding's "fitz returns 0 drawings" was a filter artefact: pymupdf returns
> 81 drawings, 24 small.)
>
> **#1 word placement - attempt 2, measured net-negative, reverted.** Both blockers the previous attempt
> named are fixed: the width is the page's weighted dominant size x 0.6 (3.6, not the first line's 6.0),
> and the boundary fires on the SPACE GLYPH, not a gap. It works on the target - 406_passport line 0
> "REPUBLIC OF INDIA" goes OF 20 -> 27 (expected 27) and INDIA 23 -> 32 (expected 33), pct_displaced
> 26.15 -> 23.08. But over the corpus it changes 228 of 244 .txt and restamp reports 0 newly clean and 1
> NEWLY FAILING: 602_bookmarked_annual_report now fails t13_amount_columns, because padding in front of an
> amount moves the digits' right edge. Excluding numeric words collapsed the column instead. Net negative,
> so it was reverted; the corpus was re-converted to 0 diffs against the committed engine and the gate
> passes. The finding for attempt 3 is written: placement must not touch a word whose column is a RIGHT
> edge, and that test belongs in TxtWriter where a column is known to be numeric, not in textOf.
>
> Nothing else was touched: the 84 .docx rows that sit worse than the 15 Nov baseline are unchanged by a
> .txt-only change, and none of them moved this run.
>
>
>
>
> The queue's #3 (drawn marks) was built, compiled and converted over all 244 documents, and it works:
> 2 .txt files change, both of them improvements (391_survey_questionnaire_grid goes from 0 of 8
> answers to 8 of 8 at their own columns; 318_court_summons_form gains one genuine tick), 0 documents
> regress, 0 .docx bytes move, and row integrity, t02, t13, t08 and pushed cells are identical on 244
> of 244. The first build was wrong on three documents - QR modules on gst-invoice-with-qr-code and
> mobile-bill, a signature seal on insurance-policy-schedule - and the second build kills all three
> with two discriminators (a mark must be a stroke, not a square; a box must stand alone), measured.
>
> Nothing was kept because `regress.py --check` refuses it on exactly one check: t12_word_invention
> fires on the two documents, because t12's source side is the page's TEXT LAYER and a tick has no
> text. A carve-out was written and measured - forgive a surplus X up to the number of small
> non-square paths the source drew - and it forgave nothing: `fitz page.get_drawings()` returns 0 such
> paths on 391_survey, because the ticks live in a form XObject the drawing walk does not enter, while
> the engine's own Rules.smallPaths sees 81 drawings on that page. That zero is the whole reason this
> attempt is a finding and not a commit, and it is the first number the next attempt needs.
>
> The column fix was deliberately not re-opened: the run before this one had already converted the
> shipped patch over the full 244 and measured its 10 regressions, and its finding names the sixth
> defect it needs (a line spanning the gutter belongs to neither column). Re-deriving that would have
> spent the slot on a question that already has a number.
>
>
>
>
> The queue's first item was to land a patch that was already written and measured on a 30-document
> slice. Applied to HEAD and converted over all 244, that patch regresses 10 documents. The slice hid
> them because the ten are exactly the pages whose header or footer is a full-width line: the reorder
> classifies a line by its start x, so "Page 1" on 61_two_col_abstract_spanning and
> "VOL. 41, NO. 2, PP. 118-131, 2026" on journal-2col-with-footnotes get pulled out of the header and
> into the right column, and the row they belonged to comes apart.
>
> The guarded version fixes that - the page's two extreme baselines stay on the left - and takes the
> count from 10 to 8. It does not take it to 0. What is left is three named shapes with a number each:
> a three-column page (63 is right=24 left=21, 17 is right=20 left=22, and journal-2col is 14/60, so
> the count ratio does not separate them), a pleading whose left margin is line numbers (page 2,
> gutter=73, gutter-minX=25 pt against 224 pt on journal), and the t08 population drops that follow
> from a reorder separating a label from the value it was drawn against.
>
> Nothing was kept because the gate is the gate. What the run produced instead is the measurement the
> patch was missing, and the exact guard each remaining regression needs.
>
>
> The queue's first item is the 18_displacement family, worth 52.9 clean documents by `classpick.py --leverage` and
> carrying 25 documents that fail **nothing else**. The 04 Dec finding left exactly one construct open: a per-row
> ramp that tracks the running laid height against the page's own cumulative row edges. I built it.
>
> It fires on one document in five. Four of the five pitch-bound documents I converted - marksheet-university-
> consolidated (21 rows), 72_bank_statement_no_rules_right_amounts (18), 342_packing_list (5), bus-timetable-
> station-left-times-right (33) - came out **byte-identical** in their w:trHeight sequence, because the lower
> rung is refused by the row's own line box (`decl >= rowLineTw`) and a shorten-only construct cannot fire on a
> row whose text is already as tall as its pitch. On those tables the excess lives in the cell's `w:line`, not
> in `w:trHeight`.
>
> On the one document it moved, Google refused it outright: two-tables-stacked-with-no-gap went from **5 runs out
> of tolerance to 25**, budget 4, with the same engine and the same source PDF, both arms uploaded and exported
> through Drive in this slot. The control read 5/4, med_dy -1.2; the ramp read 25/4, med_dy -2.2.
>
> That last number is the finding. **The control's med_dy is already negative: the engine's rows on that document
> sit 1.2 pt too HIGH.** Every construct in this lineage - the 10-twip rung, the 5-twip excess charge, the ±100
> twip box arms, this ramp - is a shortening construct, and shortening a table that is already high can only move
> it further from the page. The 04 Dec finding's premise ("the ten tall rows are 0.58 pt each too tall") is true
> of `table-with-no-header-row` and is not a property of the class. The sign is per document and it is readable
> before anything is written: `writtenRowsTw` against the page's own table extent. That subtraction is the input
> every arm so far has been missing, and it is written down with its acceptance test in
> `FINDINGS/18-RAMP-IS-REFUTED-AND-THE-DRIFT-HAS-A-SIGN-05DEC-relay.md`.
>
> The engine is reverted and rebuilt to the tree's own code; the corpus and the published tables are untouched;
> `regress.py --check` PASS.
>
> Accounts share 11% of their significant words - a different account (the cut is 50%).
>
> Accounts share 13% of their significant words - a different account (the cut is 50%).
>
> Accounts share 17% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2.9 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **231** (94.7%) |
| Failing at least one check | **13** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 9 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 01:54 → running · 34 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 45 |
| Longest silence | **10.6 min** — from 02:17:36, after `lastmessage.py: checking a tool's output` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `#####` |
| build - compiling the engine | **9 min** | `#########` |
| fix - diagnose and change the engine | **7 min** | `#######` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 103 item(s) you can close - run pending.py and take them in its order before the class below. gate: give GOOGLE-SAFE-MARK.json per-document carrier counts, then attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter that three PdfToWord commits (5f025c38, f4fc9555, 2f2def0e) added after the 04 Dec mark - no commit can pass until it is attributed or fixed

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
