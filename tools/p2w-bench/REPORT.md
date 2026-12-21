# Fixer report - 2026-12-22 02:16

```
# P2W Fixer - Run Report

**22 Dec 2026 · slot 02:16 → 03:37 IST · 1h 21m**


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
| Self-check | **every field agrees with its second source** |
| Restamp proof | 155 restamped row(s): 155 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (85 h ago); gate watermark: 26 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:041122-Account_Opening_Form` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:10 | **reverted** | None/None |  |
| 03:11 | **reverted** | 0/None | the whole document is written at 1pt because runsOf passes the Tf operand (1) instead of the drawn size (6); fixing it makes the text right and the document render at 11 pages against its 9 in LibreOffice, which is a new refusal - see FINDINGS/22DEC-ROW1-041122-IS-WRITTEN-AT-ONE-POINT-BECAUSE-Tf-IS- |
| 03:36 | **reverted** | 0/None | attempt 2: runsOf emits getFontSizeInPt() instead of the exact Tf - refused because getFontSizeInPt() is rounded to a whole point by PDFBox, which is exactly what Glyph.sizePt's own javadoc says the engine reads the exact Tf to avoid; measured, it moved 212 of 244 documents' bytes |

## Why nothing moved, in this run's own words

> # Why nothing moved
>
> Not because the row was hard to find. Because the one defect I found is **two** defects, and I proved the
> first one and broke the second one.
>
> ## The diagnosis
>
> `pending.py` row 1 is `regression:041122-Account_Opening_Form`, Google 26 of 47, failing twenty checks.
> Twenty failures across five families is one defect that every check can see, not twenty defects.
>
> **The document is written at one point.** The source's page-1 text is `Effra-Regular` 6.0 pt, 2824
> characters. HEAD's `.docx` renders 3316 characters at **1.0 pt** and none at 6.0. The file says it in one
> number: **all 1408 `w:sz` elements in `word/document.xml` are `"2"`** — half-points.
>
> **Why.** `PdfToWord.runsOf()` passes `Glyph.size` — the `Tf` operand — into the `Run`'s point size.
> `041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` set `Tf 1` and scale the text
> matrix by 10, so the operand is 1 and the drawn size is 6. A PDFBox probe on all 47,477 glyphs of each
> reports `getFontSize()` 1.000 against `getFontSizeInPt()` 6.000. The other 242 corpus documents set `Tf` to
> the real size and report the same number twice — `01_stamp_rotated_15deg_upright` says 16.000 twice,
> `16_right_aligned_amounts_txtpos` says 12.000 twice.
>
> At 1 pt every run sits on a different baseline than the page drew it on: `med_dy -60.6`, `worst_dy 621.1`,
> 860 of 893 runs out. That is `18_displacement`. The characters it cannot match are `04_chars_missing`; the
> size it cannot match is `10_font_sizes`; the ink that moved is `43`, `45`, `47`, `60`.
>
> ## Why the fix did not land
>
> Fixing the size works. The gate `sizePt >= 2 * size` fires on the two account forms and on nothing else —
> `sizePt / size` is 10 there and ≤1.15 everywhere else, which is PDFBox's whole-point rounding. Measured twice,
> independently, on `word/document.xml` hashes for all 244: **242 byte-identical, 2 moved**. 041122 goes to 671
> runs at `w:sz="12"`, LibreOffice body text 6.0 pt.
>
> And then it renders **11 pages against the page's 9** in LibreOffice, and **10 against 9 in Google** — where
> the document also drops 26 of 47 to 25 of 47. Both refusal counts would go from 0 to 1, and Stage A is
> refusals zero on both renderers, Google first.
>
> The 9-page fit is not incidental. `tools/p2w-bench/FINDINGS/19DEC-041122-REACHES-NINE-PAGES-THE-FIVE-ARMS-19DEC-fixer.md`
> records it reaching nine pages in Google for the first time in 199 attempts, and names the mechanism: the
> break paragraph is laid at Google's default 11 pt line box "because its RUN carries no `rPr` while its
> paragraph mark declares `sz=2`". The `sz=2` this run is about is load-bearing: at 1 pt the document's 47,477
> glyphs fit in nine pages; at the page's true 6 pt they need eleven.
>
> So the size and the fit are one problem and this slot solved half of it. Landing the half that works would
> have traded a pixel number for a refusal, which is the trade `regress.py` exists to refuse.
>
> ## What I got wrong on the way, and what caught it
>
> Attempt 1 concluded the change "emptied the document" — 3.9 MB of XML became 4 KB. That was not a result.
> `ConvertOne` alone does not run `corpus-convert.py`'s three post-passes (`_merge_carriers`,
> `_merge_baselines`, `_page_fit`), which `tools/p2w-bench/FINDINGS/21DEC-MEASURE1-CONVERTS-A-DIFFERENT-DOCUMENT-THAN-THE-PIPELINE-fixer.md`
> had already written down. Every later attempt was measured through the pipeline's own conversion.
>
> The control that made the rest of the numbers trustworthy: the HEAD engine, rebuilt in this sandbox and
> converting the whole corpus, reproduces the committed `DOCX-HASHES.json` for **243 of 244** documents
> (`very-long-single-column-table` drifts on every build). Every "N of 244 moved" in this run is measured
> against that, not against a manifest taken on trust. Without it, attempt 3's "236 moved" would have read as
> my patch's fault when most of it was the wrong conversion path.
>
> ## What the next run should do
>
> 1. Start from `FINDINGS/22DEC-041122-...-22DEC-relay.patch` (99 lines, in the repo). It makes the text right.
> 2. Add the fit in the same change, and measure `01_page_count` **first**: the table row-height path for a
>    document whose cells now hold 6 pt text instead of 1 pt. `ROW_RUNG_UNDER_TW` is where the 19 Dec work
>    already pointed.
> 3. `Account_Opening_Form_Fillable_filled` is the same defect — 24 of 47, `Tf 1`, matrix 10, all 47,477
>    glyphs — so one change closes both, and both are refused by the same overflow.
> 4. The five Indic-script documents are **not** touched, and that is measured: a second agent hashed
>    `word/document.xml` for all 244 at HEAD and again with the gate, and exactly 2 differ. `40_devanagari_shaping_font`,
>    `script-bengali-02`, `script-devanagari-heavy-08`, `script-malayalam-06` and `script-tamil-01` are
>    byte-identical and scored identically on both renderers (43/47, 36/42, 40/47, 37/42, 40/47 Google;
>    42/47, 40/42, 44/47, 39/42, 39/47 LibreOffice). Zero checks gained, zero lost. An earlier "7 moved" in
>    this run was a stale-baseline artifact and is withdrawn.
> 5. The rotation wanted `18_displacement`; this run took `regression:041122-Account_Opening_Form` because
>    `pending.py` row 1 is that row and the brief says the list is the work in its own order.

### The run before this one said

>
>
>
>
>
>
> The row was `regression:041122-Account_Opening_Form` and the defect is one construct, found and
> proved: `PdfToWord.buildTables` joins the page's border stroke to the form's row rules because the
> grouping test is `overlap >= shorter * 0.6` and the border is only 22.7 pt wider on each side than
> the table. The engine's model for page 7 was one table covering the whole page — `rows=24 cols=3
> L=0.00 R=595.53 T=0.00 B=842.02 colX=[22.80 40.94 572.72 595.53]` — with the third column being the
> page's right margin (456 twips, empty in all 24 rows) and rows 0 and 23 being the page's own
> margins. The source has 2 columns and 19 row bands.
>
> The patch that removes it works: filtering full-page-width horizontals and page-edge verticals gave
> `rows=22 cols=2 colX=[22.80 40.94 572.72]` on the same page, and `grid [363, 10636] rows 22` in the
> emitted .docx. It moved `word/document.xml` on 50 of 244 documents.
>
> It is not in the tree because `regress.py --check` refused it twice over. First, 49 documents carry
> no verdict on the bytes it emits, and a `score-slice.py` pass is 43 minutes this run did not have.
> Second, and this is the one that decided it, `google-safe` caught a construct spreading:
> `62_two_col_newsletter_pull_quote` went `w:drawing 6 -> 19`, `wp:anchor 6 -> 19`, and
> `bank-statement-5-pages` went `w:before-any 674 -> 714`. Freeing a page's lines from a false table
> and then letting them be placed as anchored drawings is content becoming a text box, and Google does
> not export text box text at all. Google is primary, so a change that trades a phantom column for
> lost text in Google is not a fix, whatever the LibreOffice leg says.
>
> So nothing became clean because the one construct that is provably wrong on this row cannot be
> removed without moving 50 documents, and the gate will not accept 50 documents without a verdict.
> The narrowing to try next is in the finding: apply the frame rule only when a page frame exists in
> both dimensions, and measure `62_two_col_newsletter_pull_quote` and `bank-statement-5-pages` before
> the corpus pass rather than after it.
>
>
>
>
> Both refusal counts read zero on both renderers before this slot opened, so the stage was B and the
> work was `pending.py`'s list. The list's own first thing pointed at `18_displacement`: 157 documents
> fail it, 47 fail nothing else, and clearing it alone is 21 -> 68 clean. The two arms already in the
> tree for that class move a table (`rowgap.py`, closed at corpus scale) or a row height (`w:trHeight`,
> refuted), so this run looked for a construct that moves neither.
>
> It found one, and proved it in Google: the emitter writes each text line as an exact line box whose
> height is a residual, LibreOffice honours it to the twip, and **Google charges the box a floor of
> 1.15 x the font size**. One live Google render per arm on `415_inline_images`: `18_displacement`
> +11.68/+23.69 pt -> -0.32/-0.31 pt, `verify_google.py --docx` 41/42 FAIL -> 42/42 PASS.
>
> It could not be landed. On the whole corpus, both forms of the arm move 76-78 of the 134 documents
> they change, by up to 98 points: `371_experience_certificate` 0.00 -> 79.90, `413_tagged_pdf_actualtext`
> 0.38 -> 98.63, `script-devanagari-heavy-08` 1.69 -> 93.04. The transform's premise - that the baseline
> sits at the box's bottom edge, so growing the box and shrinking the gap is neutral - holds in Google
> and does not hold in LibreOffice. Tier 2 (the top-margin debt) is the whole certificate damage; tier 1
> alone is worse on the scripts and the tagged-PDF forms.
>
> So nothing became clean because the construct that carries the mechanism was measured and refuted on
> the renderer that was already correct. The mechanism is kept, dormant, with both renderers' numbers in
> the finding; the next move it names is `w:position`, the only paragraph property that moves a run
> inside an unchanged box.
>
> Accounts share 10% of their significant words - a different account (the cut is 50%).

Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 01:32** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Mechanism synthesis: 47_margins is the top lever and two of ` |  | - | - | not recorded |
| `Indic gate measurement: the font-size gate moves 2 of 244 do` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 02:16 → 03:37 · 1h 21m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 55 |
| Longest silence | **41.6 min** — from 02:23:05, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **75 min of 81 = 93%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **6 min** | `##` |
| fix - diagnose and change the engine | **24 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **46 min** | `#############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 177. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 177 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
