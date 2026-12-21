# P2W Fixer — Run Report

**22 Dec 2026 · slot 01:58 → running IST · 44 min**

**STAGE B. Both refusal counts read ZERO, so Stage A is met — and the pending list is the work.**

The user's Stage 1 — *"pahle google render par aur LO par refusal zero ho jaaye"* — **is met on both
renderers**: Google refused **0 of 243**, LibreOffice refused **0 of 244**. On 10 Dec the same two
counts were Google **60** refused and LO **10** refused. Google is the primary render and is quoted
first; LibreOffice is the second gate and is quoted second, never alone.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 125 documents |

## Progress

| Check-instances passing | **9713** of 10543 (92.1%) on 242 documents |
| Check-instances still failing | **830** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - gverify engines: 2 engines over the 2 row(s) that are not this tree's document: bd92cc904b0c3beb=1, a252139c6eb989ca=1 vs those rows are a sum across builds; 242 row(s) are the tree's document (242 by the byte proof, the rest on the engine stamp because the document is not built on this pod) |
| Restamp proof | 154 restamped row(s): 154 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (84 h ago); gate watermark: 25 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **242** re-measured on this engine - **2** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 2 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 02:37 | **reverted** | None/None | --outcome |

## Why nothing moved, in this run's own words

> No engine or writer patch could be committed this run, and this is the reason in the run's own words.
>
> The slot went to the two things that decide whether any later patch can land at all, and both came
> back negative on measurement.
>
> **Row 1, `041122-Account_Opening_Form`.** Attempt 1's `tmScale` size fix is real — it clears
> `10_font_sizes` and takes the document 29/47 to 30/47 — and it takes the page count 9 to 13. The tree
> blamed Google's ~2.25 pt minimum font size. That cannot be the cause, because the 9 to 13 reproduces
> under LibreOffice, which honours 1 pt. The declared vertical grows +2672.1 pt of the 3367 pt that four
> extra sheets cost, and the largest single term is not the line box but the LINE COUNT: the fix lays
> 669 lines where the source drew 586, +14 %, because at true size the substituted face wraps more. I
> then built the two obvious repairs and refuted both on that geometry — moving the whole pitch into
> `w:line` with `w:before=0` is a no-op at 13 pages because `before+line` is the same sum, and dropping
> `w:before` reaches 11 pages at 26/47, four checks BELOW HEAD. Spacing decides where a line sits, not
> how many there are, so the page count cannot be recovered by any `before`/`line` construct. The
> attempt is recorded as refuted, 3 of 5.
>
> **`18_displacement`, worth 99 clean documents.** The 20 Dec finding predicted that carrying the source
> baseline pitch in `w:spacing w:before` takes `legal-pleading-us-01` from `n_out` 25 to 0. That is the
> one document in the set where the prediction can be stated exactly, so I tested it on a real Google
> Docs render, three builds. The dose law `dy_per_line = (r - autoEm)*size` is confirmed exact to the
> digit, but `med_dy` crossing zero at `autoEm` 1.166 does not bring `n_out` to zero: at 1.10 it is 63,
> at 1.15 it is 25, at 1.20 it is 100. The residual is a spread of +-7.7 pt against a 3.5-4.2 pt
> tolerance, not an offset, so no value of the constant clears the page. The second angle then censused
> all 217 failing documents and found 31 flat offsets, 0 accumulating ramps and 186 localised scatters —
> no ramp left to fix, which is exactly why the pitch arm had to fail.
>
> A patch I cannot measure on the full corpus is a patch I must not commit, and the gate would refuse
> it anyway: it refuses a change that leaves documents unmeasured on the new engine. Both of this run's
> candidates moved `word/document.xml` on far more than the handful of documents they were aimed at
> (the size fix on 230 of 244, until the `|tmScale-1| > 1e-4` gate brings it to 4), and neither improved
> Google. So the run's product is the two findings, the working Google measurement path, and a corrected
> charter line — not a patch.

### The run before this one said

>
>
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

Accounts share 12% of their significant words - a different account (the cut is 50%).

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
| `0411A-01` | does a page-count-neutral variant of the tmScale siz | 02:44 | - | - |
| `18_dB-02` | shape of the 217-document residual from the committe | 02:44 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 01:58 → 02:44 · 45 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 42 |
| Longest silence | **24.8 min** — from 02:09:09, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **38 min of 45 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `####` |
| build - compiling the engine | **6 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **26 min** | `##############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 178. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 178 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## What landed

**No engine or writer patch.** This run holds no commit that moves a document, and it says so plainly
— a probe that refutes a patch is measurement, not progress. One state fix did land: the **charter
line every run reads first was stale** (`0 clean of 27 scored` against the store's 28) and `report.py`
was raising it as a self-check disagreement every run. `charter.py --write` corrected it. Pushed as
`51507db85` plus the merge `9daeb51a5`.

## What was measured, and what it refuted

**Row 1, `041122-Account_Opening_Form` — attempt 3 of 5, refuted.** The `tmScale` size fix is real
(`10_font_sizes` FAIL→PASS, 29/47→30/47) and takes the page count 9→13. The tree blamed Google's
~2.25 pt font floor; **that is wrong, because the 9→13 reproduces in LibreOffice, which honours 1 pt.**
Declared vertical grows **+2672.1 pt of the 3367 pt** four extra sheets cost (`Sum w:line` exact
1570.8→5500.9 pt, `Sum w:before` 4758.8→3500.8 pt, paragraphs 1243→1516). The largest single term is
the **line count**: the fix lays **669 lines where the source drew 586 (+14 %)**, because at true size
the substituted face wraps more. Spacing decides where a line sits, not how many there are, so no
`before`/`line` construct recovers it. Two further arms built and refuted on that geometry: the whole
pitch moved into `w:line` with `w:before=0` is a **no-op** (13 pages, 30/47 — the same sum), and
dropping `w:before` reaches 11 pages at **26/47, four checks below HEAD**.

**`18_displacement` — worth 99 clean documents, and its leading proposal is now refuted.** 217 of 244
documents fail it and it is SKIPPED at its 3-attempt limit; `classpick.py --leverage` prices it at
**99.0** clean documents against 22.9 for the next check. The 20 Dec finding predicted that carrying
the source pitch in `w:before` takes `legal-pleading-us-01` from `n_out` 25 to **0**. Tested on Google
through a real Drive render, three builds: `autoEm` **1.10 → 41/42, med_dy +4.5, n_out 63**;
**1.15 (HEAD) → 41/42, med_dy −2.4, n_out 25**; **1.20 → 40/42, med_dy −10.1, n_out 100**, newly
failing `44_header_footer`. The dose law `dy_per_line = (r − autoEm)·size` is confirmed exact (0.05 em
on 10 pt moved `dy` −0.50 pt/line, to the digit), but `med_dy` crossing zero at ≈1.166 does **not**
reach `n_out` 0: the residual is a spread of ±7.7 pt against a 3.5–4.2 pt tolerance, not an offset. A
single constant cannot clear it, so the class stays skipped rather than re-opened onto a refuted idea.

## What a next run should do first

1. **`git fetch --unshallow` before reading `pending.py`.** A `--depth 1` clone prints **226** pending;
   the same tree with history prints **179**, because the regression-proxy split cannot run without
   history. **47 of those 226 rows were not work.**
2. **The Google leg works from this sandbox** — four calls, ~25 s a document, verified on four
   documents this run. Copy the docx to `/scratch/output`, `upload` it with `tool_slug` **and**
   `toolkit`, `GOOGLEDRIVE_CREATE_FILE` as `application/vnd.google-apps.document`, export to PDF, then
   `gverify.py --collect`. Runs that lost whole slots to the 403 have no reason to lose another.
3. **`18_displacement` is the gate, and the census now says what it is made of.** A second angle
   classified all 217 failing documents from the committed store: **CONSTANT flat offset 31,
   ACCUMULATING RAMP 0, MIXED/LOCALISED SCATTER 186.** There is **no ramp left to fix** — the D-26
   absolute-positioning work already closed it, which is exactly why the pitch arm refuted. 62 % of
   the residual mass is a wide scatter in table/form documents (the 15 documents with `n_out >= 200`
   are all tables, forms, statements, invoices or schedules), and the 31-document flat-offset family is
   the most tractable. Only **4 genuine near misses** exist (18 out-runs between them):
   `63_three_column_brochure`, `31_times_body_arial_headings`, `352_certificate_ornate_border`,
   `365_recipe_card`. Six more — `331_pid_diagram`, `400_comic_page_speech_bubbles`,
   `411_nested_xobject_transforms`, `413_tagged_pdf_actualtext`, `414_transparency_softmask`,
   `415_inline_images` — fail the `every_run_out` clause with 1–2 runs matched: **matching-coverage
   failures wearing a displacement label, and the cheapest six in the store.** The leading hypothesis
   for the table family is `DocxWriter.java:4774` writing `<w:vAlign w:val="top"/>` on every cell
   against `tblCellMar` top = 0 at `:4665-4668` — a hypothesis, not a measurement.
4. **Row 1 needs a wrapping fix.** 669 lines against the source's 586 is the number to beat.

## How long it took

Claimed **01:58 IST**; this report was written at **44 minutes** and the slot is released after it is
committed, not before.

Full evidence: `tools/p2w-bench/FINDINGS/STAGE-A-IS-CLOSED-AND-THE-GOOGLE-LEG-IS-OPEN-FROM-THE-SANDBOX-22DEC-fixer.md`
and `tools/p2w-bench/FINDINGS/18_dB-02-18-DISPLACEMENT-THE-RESIDUAL-IS-A-SCATTER-NOT-A-RAMP-31-FLAT-OFFSETS-4-NEAR-MISSES-22DEC-agent.md`
and `tools/p2w-bench/FINDINGS/0411A-01-041122-ACCOUNT-OPENING-FORM-ATTEMPT-3-REFUTED-THE-PAGE-COUNT-IS-A-WRAPPING-BLOCKER-22DEC-fixer.md`
