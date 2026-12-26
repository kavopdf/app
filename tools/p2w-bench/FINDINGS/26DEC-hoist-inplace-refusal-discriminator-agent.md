# 26 DEC — the in-place hoist flush: what separates the refusal from the gainers

Agent read, kavopdf/app @ HEAD `108b18688a15b3fc`, engine rebuilt in the sandbox, 32 moved documents
converted, no Google measurement (the Google verdicts below are the ones attempt 5 recorded).

## Verdict

**Yes — one thing separates them, and it is a property of the PAGE, not of the hoisted line: whether
the flow the hoist adds to a page exceeds the slack that page still had.** Under the in-place flush the
hoisted lines are charged to the page's flow everywhere (the budget is not blind — that hypothesis is
refuted below), and on every one of the 32 moved documents the hoist eats the page's slack almost
exactly; the single refusal is the one document where it eats more than the slack and the residual
cannot be given back. Measured in the engine's own page model on the rebuilt arm: `Prakashan` ends
**+975 twips (+48.8 pt) over the sheet on page 10**, and also +130 tw (+6.5 pt) on page 2 and +30 tw
(+1.5 pt) on page 5. The next worst of the other 31 documents is **+6 tw (+0.3 pt)** (`041122`,
`Account_Opening_Form_Fillable_filled`, both unchanged by the arm); every gainer finishes **at or under**
its budget. There is no document between 6 tw and 975 tw. At HEAD no page of Prakashan was over at all
(worst −995 tw), so the residual is created by the hoist.

The same number predicts attempt 5's Google verdict on **32 of 32** documents: the one document with a
material positive residual is the one Google refused.

## How this was measured

* Corpus: `tools/p2w-bench/corpus-fetch.sh` (the four `corpus-v1` release zips) — **244 PDFs**, 0
  missing against `benchmarks/RANKING.csv`. The corpus is not in the tree, but it is fetchable from the
  repo's own release, so the arm was rebuilt and re-run rather than only read.
* Engine: `tools/p2w-bench/build-engine.sh` (JDK fetched from api.adoptium.net, PDFBox-Android from
  repo1.maven.org). Arm reconstructed as HEAD + `FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch` +
  attempt 4's `Ctx.inStamp` + attempt 5's edits exactly as its finding states them: `flushHoist` inside
  the block loop before `emitBlock` under `blockTop(block) >= 0f && hoistTopY(ctx) < blockTop(block) &&
  hoistTopY(ctx) >= flowTopPt(ctx)`, the `hoistTopY` helper, and `&& !ctx.inHoist` on the four gap-cap
  anchor branches (`flowFromBox` ×2, `flowRow` ×2).
* The 32 documents named in attempt 4/5 were converted on the arm and on HEAD, in the same sandbox.
  Instrumentation: the engine's own `-Dp2w.debugFlow=1 -Dp2w.debugBudget=1` (`FLOW` / `BUDGET` /
  `AUTOPAGE`), `-Dp2w.hoistDbg=1`, plus one print of the last block's class per page.
* Fidelity checks: **32 of 32** named documents differ from HEAD (the finding's "32 of 244 moved"), and
  **8 of 8** sampled documents outside the 32 (`01_stamp_rotated_15deg_upright`,
  `19_hanging_indent_txtpos`, `300_prescription_rx`, `324_loan_amortisation_schedule`,
  `62_two_col_newsletter_pull_quote`, `bank-statement-5-pages`, `363_warranty_card`,
  `30_mixed_font_sizes_one_baseline_txtpos`) are byte-identical between the two builds — the arm moves
  those 32 and nothing else.

### The table (per document, worst page after the arm; `overTw = ctx.flowTw − ctx.budgetTw`)

| document | Google (attempt 5) | pages | max overrun tw | pt | pages over | HEAD max tw |
|---|---|---:|---:|---:|---|---:|
| `Prakashan_Print_Fidelity_Handbook` | **REFUSED 11 pages for 10** | 10 | **+975** | +48.8 | 3 | −995 |
| `Account_Opening_Form_Fillable_filled` | unchanged | 9 | +6 | +0.3 | 3 | +1 |
| `041122-Account_Opening_Form` | unchanged | 9 | +6 | +0.3 | 3 | +1 |
| `policy-2col-spanning-section-heading` | unchanged | 1 | 0 | 0.0 | 0 | −13838 |
| `80_gstin_pan_cin_ifsc_table` | GAIN +2 | 1 | 0 | 0.0 | 0 | −4103 |
| `331_pid_diagram` | LOSE −2 | 1 | 0 | 0.0 | 0 | −11342 |
| `legal-lineno-table-04` | LOSE −1 | 1 | −79 | −4.0 | 0 | −8035 |
| `322_mutual_fund_factsheet` | GAIN +5 | 1 | −104 | −5.2 | 0 | −7422 |
| `05_round_company_seal_curved_text` | unchanged | 1 | −165 | −8.2 | 0 | −717 |
| `330_cad_drawing_sheet` | GAIN +1 | 1 | −232 | −11.6 | 0 | −2629 |
| `69_two_col_legal_numbered_clauses` | GAIN +4 | 1 | −327 | −16.4 | 0 | −13271 |
| `newspaper-2col-fullwidth-headline` | unchanged | 1 | −440 | −22.0 | 0 | −450 |
| `academic-paper-ieee-2col-abstract` | unchanged | 2 | −533 | −26.6 | 0 | −1773 |
| `admit-card` | unchanged | 1 | −546 | −27.3 | 0 | −710 |
| `305_vaccination_certificate` | unchanged | 1 | −562 | −28.1 | 0 | −1164 |
| `60_page_border` | unchanged | 1 | −578 | −28.9 | 0 | −798 |
| `311_fir_police_form` | GAIN +2 | 1 | −582 | −29.1 | 0 | −8102 |
| `323_credit_card_statement` | GAIN +4 | 1 | −620 | −31.0 | 0 | −9610 |
| `65_two_col_full_width_figure_caption` | LOSE −1 | 1 | −633 | −31.6 | 0 | −11380 |
| `20_numbered_list_separate_column_txtpos` | GAIN +6 (CLEAN 42/42) | 1 | −715 | −35.8 | 0 | −6508 |
| `66_two_col_footnotes_bottom` | GAIN +3 | 1 | −718 | −35.9 | 0 | −11813 |
| `352_certificate_ornate_border` | unchanged | 1 | −730 | −36.5 | 0 | −917 |
| `magazine-2col-pullquote-spanning` | GAIN +2 | 1 | −874 | −43.7 | 0 | −14206 |
| `353_admit_card` | unchanged | 1 | −955 | −47.8 | 0 | −965 |
| `318_court_summons_form` | unchanged | 1 | −973 | −48.6 | 0 | −1160 |
| `371_experience_certificate` | unchanged | 1 | −1289 | −64.5 | 0 | −1476 |
| `legal-pleading-us-02` | unchanged | 2 | −1329 | −66.5 | 0 | −2782 |
| `312_affidavit_stamp_paper` | unchanged | 1 | −1403 | −70.2 | 0 | −1590 |
| `gst-invoice-horizontal-rules-only` | GAIN +5 | 1 | −1475 | −73.8 | 0 | −9783 |
| `400_comic_page_speech_bubbles` | LOSE −1 | 1 | −1587 | −79.3 | 0 | −16234 |
| `eq-matrix-05` | LOSE −2 | 1 | −6932 | −346.6 | 0 | −8411 |
| `eq-inline-01` | unchanged | 1 | −9785 | −489.2 | 0 | −11235 |

The 10 gainers are all at ≤ 0. The 5 losers are all at ≤ 0. The two unchanged documents at +6 tw are
0.3 pt over and were already +1 tw at HEAD.

## Prakashan page by page — where the sheet is lost

| page | HEAD flow | HEAD slack | arm flow | arm over | hoisted lines (unique) |
|---:|---:|---:|---:|---:|---:|
| 1 | 8466 | 8370 | 16836 | 0 | 30 |
| 2 | 4372 | 12464 | 16966 | **+130** | 91 |
| 3 | 4000 | 12836 | 15067 | −1769 | 79 |
| 4 | 7749 | 9087 | 16340 | −496 | 16 |
| 5 | 15346 | 1490 | 16866 | **+30** | 14 |
| 6 | 2609 | 14227 | 15214 | −1622 | 60 |
| 7 | 15164 | 1672 | 15164 | −1672 | 0 |
| 8 | 15841 | 995 | 15841 | −995 | 0 |
| 9 | 13330 | 3506 | 13589 | −3247 | 6 |
| 10 | 15578 | 1258 | 17811 | **+975** | 29 |

(budget 16836 tw = 841.8 pt on every page. "Hoisted lines" are distinct `(page, y, text)` hoist events
counted across the guard's passes.)

* **The page was not at its budget before the hoist.** Page 10 had **1258 tw (62.9 pt) of slack** at
  HEAD; the hoist added **2233 tw (111.6 pt)** of model flow and the page came out 975 tw over. Pages 2
  and 5 had 12464 and 1490 tw of slack and were also pushed past the sheet, by 130 and 30 tw.
* **The overflow is not the end-of-page placement defect.** Page 10 takes 9 in-place flushes plus one
  end flush of 2 lines; 27 of its 29 hoisted lines were placed in place, before the block they belong
  above. The residual is what is left after `fitPage` has already given up every gap on the page
  (`fitPage` step 3 — "the page is full and cannot be squeezed any further" — writes the line at its
  own height and lets the page overrun).
* **The guard's own test does not see it.** Page 10 was rewritten into the auto construct (`AUTOPAGE
  exact=12447 google=15298 extra=2851 budget=16836 auto=12478`), after which the writer's XML sum
  `spacingTw(pg)` reads **12478 tw (624 pt) against a 16836 tw sheet**, so `writtenTw + googleExtraTw`
  clears the budget and no further arm fires. The model's `ctx.flowTw` for the same page is 17811. The
  refusal lives in the gap between the page's written sum and its own flow.
* An independent renderer agrees the arm's bytes really do spill: LibreOffice renders
  `arm32/Prakashan_Print_Fidelity_Handbook.docx` at **12 pages** and the HEAD build of the same
  document at **10**. (LO spills twice: after its pages 1 and 3 — page 2 of the LO render carries the
  page-1 tail, `Scan for register` / `ISBN 978-81-900000-0-7` / `© 2026 Prakashan Press …` /
  `PFS-2026-ED1 · 10 pages · Edition 1.0` / `APPROVED FOR PRESS`, the last two of which are exactly the
  2 lines the arm end-flushed after page 1's last block; page 5 carries the folio `3 / 10` and
  `27 November 2026 · 11:42 IST`. Google turned one of the two into a sheet.)

## The three hypotheses in the brief, answered

1. **"Does the page's flow budget see the hoisted lines on the refusing pages and not on the gainers?"
   — No; it sees them on all 32.** `flowTw` rises on every moved document (by 10 tw on
   `newspaper-2col` up to 14647 tw on `400_comic_page_speech_bubbles`), because the in-place flush
   writes ordinary top-level paragraphs through `flowFromBox` → `fitPage` → `spacingTw` and charges
   `ctx.googleExtraTw` on the flow path. The refusal is not blindness; it is the residual after the
   clamp.
2. **"Was the page already at its budget before the hoist?" — No.** Every crossing page of Prakashan
   had slack at HEAD (1258, 1490 and 12464 tw). What separates the documents is `added flow > slack`,
   which is the same number as `flowTw > budgetTw` after the arm.
3. **"Does a hoisted line land on a page whose last block is a table?" — No, on none of the 32.** The
   last block of a page is a `Shape` in 30 of the 32 documents (Prakashan: 4 Shape + 5 Picture),
   `Picture` in `041122`, `Fillable`, `352`, `371`, `magazine`, and `Para` in `academic-paper-ieee`.
   Not one page ends in a `Table`. What this does explain is the end-of-page flush: `blockTop` answers
   `−1f` for a `Shape`/`Picture`, so the in-place condition can never fire on the page's tail, and
   **30 of the 32 documents end a page with a `flushHoist` of n=2 after the last block** (the two
   exceptions are `20_numbered_list_separate_column_txtpos` and
   `newspaper-2col-fullwidth-headline`). That is the attempt-4 placement, still alive in the arm, and
   it is not the discriminator — it is in 30 of 32 documents, gainers included.

## What was already ruled out and is not re-derived

The room below the page's lowest ink and the number of hoisted lines per document (attempt 4). This
measurement is consistent with that: the discriminator is not a page geometry read off the source PDF,
it is the page's own flow ledger after the hoist.

## What I could not measure

* **No Google measurement.** The sandbox has no Drive access, so every Google verdict quoted here is
  attempt 5's; nothing was re-checked against a live render.
* **Which page gains the 11th sheet is not settled.** The engine's model puts the largest overrun on
  **page 10 (last, +975 tw)** with small ones on pages 2 and 5; LibreOffice spills twice, after its
  pages 1 and 3. Three instruments, three answers. The engine's numbers locate the overrun but do not
  identify the sheet Google added.
* **The arm's bytes are a reconstruction.** `build-engine.sh` documents that the cached `.docx` do not
  rebuild byte-identically from this tree: my HEAD build reproduces `benchmarks/DOCX-HASHES.json` for
  only **2 of the 32** documents. Every number above is therefore an internal comparison — arm build
  vs HEAD build, same sandbox, same JDK — and the deltas are sound, but the absolute bytes are not the
  arm's engine `4f82ace98bf65da7`. The two fidelity checks that could be made (32/32 named documents
  moved; 8/8 sampled others unchanged) both pass.
* **Attempt 5's mechanism claim** ("the 22 hoisted lines whose gap exceeds `gapCapTw` carry their whole
  gap as `w:before`") was not re-tested line by line. What is measured is the net: +2233 tw of model
  flow on page 10, of which the residual +975 tw survives the clamp.
* The residual is a property of `ctx.flowTw`, which the code itself distrusts ("the running total is
  the writer's model of the page and this is the page"). It separates the 32 perfectly and predicts
  the Google verdicts, and LO corroborates a real spill — but it is a model quantity, not a rendered
  measurement.

## The next measurement this names

A Google render of the arm's `Prakashan` `.docx` with the page bodies split, to see **which** sheet is
the extra one — i.e. whether the refusal is the last page's 48.8 pt residual (the model's answer) or
one of the two sub-7 pt residuals. And, if it is page 10, the arm that would clear it is the one
attempt 5 named but did not try: hoisting into real `PdfToWord.Para` blocks inside a per-page copy of
`page.blocks`, so that `pageFits` (which walks `page.blocks` and never sees a hoisted line) and the
guard see the same page the writer does — and so that the residual is measured against the page's
written sum rather than against a model the XML contradicts by 5333 tw.

---
Reproduce: corpus `bash tools/p2w-bench/corpus-fetch.sh`; engine `bash tools/p2w-bench/build-engine.sh`
on HEAD + the ported patch + the attempt-4/5 edits; `ConvertOne <pdf> <outDir>` with
`-Dp2w.debugFlow=1 -Dp2w.debugBudget=1 -Dp2w.hoistDbg=1`; read the `FLOW page=N flowTw= budgetTw=
overTw=` lines.
