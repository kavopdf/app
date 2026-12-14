# The anchor-line term moves 10 documents and none of them is refused — and the 15 refused pages are 766–2985 twips over in Google, not 248

14 Dec 2026 · fixer slot 18:59 IST · engine in tree `ee5a5b45773ee07f`
**Stage A.** Google refused **15** of 244, 13 pass every check. LibreOffice: 66 of 229 pairs pass
every check. Pending 234 (54 block a new class). Both refusal counts above zero, so Stage A was the
only work and `[page-count]` the only row.

## What was measured, in numbers

Two arms were carried to a built engine and a full 244-document conversion each.

### Arm 1 — the foot band as a section footer (the transform already in the tree)

`DocxWriter.footPart()` traced with `-Dp2w.tracefoot=1` on all 15 refused documents. **13 of 15
never reach the guard that decides** — the last text-bearing paragraph is not a foot band on those
pages at all, so the transform has nothing to move. Of the two that reach it:

| document | trace | verdict |
|:--|:--|:--|
| `330_cad_drawing_sheet` | `FOOTPART 261.36 prev=155.37 linePt=0.0 pageTw=11906 bottomTw=5238` | declines: 5238 < 0.90 x 11906 = 10715, the line is 261 pt down a 595 pt sheet, not in the foot band |
| `newspaper-2col-fullwidth-headline` | `FOOTPART 819.32 prev=671.42 linePt=0.552 pageTw=16838 bottomTw=16386` | **fires** — and this document is refused anyway: Google lays 29252 tw of height against a 16836 tw budget, 12863 tw over, so its surplus page is not the foot band |

That refutes, on measurement, the assumption the 10–13 Dec runs kept carrying forward: the remaining
refusals are **not** the footer-in-body-flow family. That family is already handled by the transform
in the tree.

### Arm 2 — the exact anchor-line term (`PATCHES/14DEC-ANCHOR-LINE-TERM-…patch`)

Applied clean, built (`engine built - ConvertAll ready`), converted 244 twice — once with
`P2W_PROPS="-Dp2w.anchorLine=1"`, once without — and the two corpora compared on
`word/document.xml` md5.

    flag OFF, patch applied : 244 converted, differs from HEAD on 6 documents (see the note below)
    flag ON                 : 244 converted, differs from flag-OFF on 10 documents

    changed by -Dp2w.anchorLine=1 (10):
      02_stamp_rotated_15deg_upleft, 16_right_aligned_amounts_txtpos, 22_invoice_four_columns_txtpos,
      326_itr_computation, 351_omr_answer_sheet, newsletter-3col-header-footer,
      one-page-rotated-180-degrees, script-kannada-05, script-mixed-indian-07,
      two-tables-stacked-with-no-gap

**None of those 10 is one of the 15 refused documents.** The term's own proof document,
`401_trifold_brochure`, computes `ANCHORLINE tw=248 written=6233 budget=11904` — 248 twips of term
against 5671 twips of slack in the writer's model, so the judgement does not move and the bytes do not
change. The term is exact and it is inert here: it answers a question (does the page fit?) that the
writer is answering wrongly for a different reason, which is the table below.

### The table the next run should start from

`-Dp2w.debugFlow=1` on all 15, one conversion each. `exact` is the writer's own written height,
`google` its Google estimate, `auto` the height after the auto rewrite, `budget` the paper.

| document | exact | google | extra | auto | budget | over in Google |
|:--|--:|--:|--:|--:|--:|--:|
| `300_prescription_rx` | 16002 | 18753 | 2751 | 16664 | 16836 | **+1917** |
| `363_warranty_card` | 15681 | 18666 | 2985 | 16465 | 16836 | **+1830** |
| `Prakashan_Print_Fidelity_Handbook` | 15252 | 16628 | 1376 | 15283 | 16836 | fits in model |
| `newspaper-2col-fullwidth-headline` | 16389 | 29252 | 12863 | 16674 | 16836 | **+12416** |
| `59_landscape_mixed_portrait` | 11138 | 12596 | 1458 | 11310 | 11904 | **+692** |
| `330_cad_drawing_sheet` | 11339 | 12105 | 766 | 11746 | 11904 | **+201** |
| `bus-timetable-station-left-times-right` | 16159 | 17458 | 1299 | 13935 | 16836 | **+622** |
| `price-list-2col-dense-right-aligned` | 16215 | 17148 | 933 | 15231 | 16836 | **+312** |
| `price-list-right-aligned-amounts` | 16056 | 17133 | 1077 | 16187 | 16836 | **+297** |
| `itr-computation-with-slab-table` | 16773 | 17639 | 866 | 17081 | 16836 | **+245** |
| `041122-Account_Opening_Form` | 16646 | 16883 | 237 | 16644 | 16841 | +42 |
| `Account_Opening_Form_Fillable_filled` | 16646 | 16883 | 237 | 16644 | 16841 | +42 |
| `eq-matrix-05` | — | — | — | — | — | `AUTOPAGE ABANDONED - the rewrite paid nothing` |
| `401_trifold_brochure` | — | — | — | — | — | no AUTOPAGE line: the writer judges 6233 of 11904, Google lays a full sheet |
| `script-devanagari-heavy-08` | — | — | — | — | — | no AUTOPAGE line |

**What the table says.** On 9 of the 15 the rewrite already produces a model height that FITS
(`auto` < `budget`) and Google still renders the surplus page — so the defect is not "the rewrite is
too small", it is that **the writer's Google estimate is low by 766–2985 twips on exactly these
pages**. The anchor line is 248–307 twips of that; it is 8–40 % of the gap on the best of them and
nothing at all on the rest. Any arm that closes these has to find where the remaining 500–2500 twips
goes — a table row height the model reads short, or a page-relative shape whose box it does not
charge (`401` and `script-devanagari-heavy-08` are the two where the model is not even close:
`401` judges 6233 of 11904 against a sheet Google calls full).

`newspaper-2col-fullwidth-headline` at +12416 twips is a separate defect: nothing in the model is
within 12 000 twips of what Google lays, and it is the one document of the 15 that already carries a
footer part. It should be measured alone.

## What was NOT done, and why

The arm was **not committed**. It closes no refusal, changes 10 documents that are not refused, and
an engine commit resets the measurement clock (`OWNERSHIP.md` 4b) — so landing it would make every
corpus number false for a change that moves nothing. The tree is back on HEAD, the corpus reconverted
on `ee5a5b45773ee07f`, and `regress.py --check` prints PASS.

`-Dp2w.anchorLine=1` remains a sound, exact, gated term. It is worth landing **with** the change that
actually closes a refusal, not before it.

## A pipeline defect found on the way, and it is not this patch

The patch's README claims the flag-OFF build is byte-identical on 244 of 244. It is not, through
`corpus-convert.py`: 6 documents differ —
`352_certificate_ornate_border`, `371_experience_certificate`, `65_two_col_full_width_figure_caption`,
`policy-2col-spanning-section-heading`, `property-tax-receipt`, `80_gstin_pan_cin_ifsc_table`.

It is not the patch. Verified twice: a **clean HEAD** build reproduces the committed corpus exactly
through `ConvertOne` (6 of 6 identical), and the same clean HEAD build differs on the same 6 through
`corpus-convert.py` (`ConvertAll`, sharded, one JVM per shard). The difference is one invisible
`<w:p>` with `w:sz w:val="2"` and `w:line="1"` — the paragraph `flushShapes` writes — present in the
`ConvertOne` bytes and absent from the `ConvertAll` bytes.

**CORRECTION, same slot.** This run's first explanation was a JVM state leak, and it is wrong - a
second agent refuted it (`FINDINGS/CONVERTALL-STATE-LEAK-6-DOCUMENTS-14DEC-agent.md`): with the two
harnesses made to do the same work, one JVM for all 244 and one JVM per document produce
byte-identical `word/document.xml` on 244 of 244, and `DocxWriter.write()` builds a fresh `Ctx` per
document (`DocxWriter.java:1505`).

What actually differs is that **the corpus path runs a Python post-pass that `ConvertOne` does
not**: `corpus-convert.py:712` calls `_merge_carriers()`, which folds consecutive `anchorShape`
carrier paragraphs into one, and applying it to `ConvertOne` output reproduces the corpus `.docx` on
243 of 244. `ConvertAll.java:152` also calls `ReadingOrder.apply` and `ConvertOne.java:34` does not,
which costs one paragraph on `08_two_overlapping_stamps` and `15_stamp_on_scanned_page`.

**That matters more than a byte difference:** the merge is measured elsewhere in this repo to change
a Google page count (`60_page_border`, 47 carriers x 0.83 pt = 1.4 pt over, one blank page), and the
shipped app takes the `ConvertOne` path (`ToolsActivity.kt:591,600` never calls
`ReadingOrder.apply`). So the corpus `.docx` the store measures is the MERGED document and the phone
writes an unmerged one, and on these six the extra paragraph carries no text and no ink, so
`share@5`, the page count and the 42 checks are unchanged there. Written down, not fixed - it is not
this class's work, and it is a pipeline question for whoever owns the harness.


## What is claimed, exactly

* Google refusals on the tree: **15 → 15**. LibreOffice: unchanged. No document became clean.
* Two arms measured to a built engine and a full conversion, both refuted with numbers, both recorded
  in `ATTEMPTS.json` (`page-count:bus-timetable-…` 5/5, `page-count:price-list-2col-…` 1, 
  `page-count:330_cad_drawing_sheet` 3).
* One diagnostic table the next run does not have to build again: the model's own Google estimate for
  all 15 refused pages, which is where the next arm has to look.
