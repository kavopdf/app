# P2W Fixer - Run Report

**22 Dec 2026 · slot 01:01 → 01:23 IST · 21 min**

## Stage, and the numbers that decide it

**STAGE B - pending zero.** Both refusal counts read zero, so Stage A is closed and the pending list
is the work.

| gate | refused (page count) |
|---|---:|
| Google (primary) | **0** of 243 |
| LibreOffice (secondary) | **0** of 244 |
| pending | **179** rows (151 closeable by a patch, 28 with no verdict) |

**Patches in hand: 2 measured, 0 landed.** Both are byte-level fixes proved on live Google renders,
and both are held back by the same thing: on the two documents measured they improve the geometry
sharply and still clear nothing, and on one of them they cost a check.

| document | HEAD | arm | documents cleared | checks lost |
|---|---|---|---|---|
| `table-with-no-header-row` | med_dy 11.1, n_out 196 | med_dy -1.2, **n_out 4** of budget 11 | 0 | 0 |
| `370_offer_letter` | med_dy 12.3, n_out 25 | med_dy 2.2, **n_out 10** | 0 | **1** (`60_text_column_right_edge`) |

The two fixes, both measured:

1. `insideH` -> `w:pBdr/w:bottom` - the 0.75 pt/row table charge is **`insideH` alone**; relocating the
   row separators to paragraph borders lays the source's 18.40 pt pitch and still draws all 26 rules.
2. spacer `w:before` 172 -> 55 - Google ignores the 3.75 pt `exact` line on the empty spacer above a
   table and lays its own ~11.3 pt box, which is the +5.91 pt the table top carries.

Neither is landed because a third term dominates both documents and no table arm can move it: the
**page footer is emitted as the last body paragraph** (no `word/footer1.xml` in the package), so it
lands where the flow has reached - y=605 against the source's 816 on the first document (a 211 pt
run), and split 20.7 / 240.4 pt on the second. 151 of 244 packages carry no footer part at all and 70
of those have text in the source's bottom band, so the next run has a population to measure.

**Rows closed: 0. Attempts: 2** - class `18_displacement`, attempts 37 and 38, both `reverted`, on
thirteen live Google renders (a HEAD control that reproduced the committed record to the digit, and
twelve byte-edited variants across three documents).


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 127 documents |

## Progress

| Check-instances passing | **9740** of 10590 (92.0%) on 243 documents |
| Check-instances still failing | **850** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries measB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 155 restamped row(s): 155 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:19 (83 h ago); gate watermark: 26 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:07 | **reverted** | None/None | test |
| 01:07 | **reverted** | None/None | test |
| 01:14 | **reverted** | 0/None | insideH -> w:pBdr removes the 0.75pt/row charge (pitch 19.15->18.40 = source, 26 rules still drawn) but clears no document: the table top is a separate pre-existing +5.91pt (HEAD and arm both first baseline 103.03 vs source 97.12), so n_out 196->212 |
| 01:19 | **reverted** | 1/None | two-part arm measured: insideH->pBdr (drift) + spacer before 172->55 (table top) takes table-with-no-header-row from n_out 196 to 4 of budget 11, med_dy 11.1 -> -1.2; still fails on a 211pt run that is the page footer emitted as the last BODY paragraph (no word/footer1.xml in the package), which nei |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 00:32** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | root cause of 18_displacement: 217/244 fail, 47 fail | 01:22 | - | - |
| `measB-01` | the exact copy-pasteable measure loop: pod-prep, bui | 01:22 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 01:01 → 01:23 · 21 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 44 |
| Longest silence | **4.8 min** — from 01:14:44, after `classrow.py: refreshing the class file` |
| Silences over 2 min | 4 |
| Time with no tool call | **15 min of 21 = 69%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **15 min** | `##################` |
| record - attempt, handoff, class rows | **3 min** | `####` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 179. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 179 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
