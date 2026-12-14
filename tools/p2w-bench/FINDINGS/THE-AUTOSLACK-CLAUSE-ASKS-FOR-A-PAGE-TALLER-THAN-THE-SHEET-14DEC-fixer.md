# The `autoSlack` scope clause asks for a page Google lays taller than the sheet, so it fires on nothing — the honest clause clears 2 refusals and rewrites 32 healthy documents

**14 Dec 2026 · fixer run 11:56 IST · Stage A (Google refused 15, LibreOffice refused 6) · engine
`ee5a5b45773ee07f` = the tree, `app/` reverted clean, `regress.py --check` PASS**

Nothing landed in `app/` this run. One defect is proven and measured, one arm is measured in Google
and **refused on blast radius**, and both are recorded so the next run does not rediscover them.

---

## 1. The defect, in the block's own words

The kept arm `c3cb849af` ("the auto-rewritten page pays the last of its slack out of ONE body gap")
opens with this scope:

```java
if (autoRewrote && googleExtraTwSeen > pageBudgetTw
        && !"0".equals(System.getProperty("p2w.autoSlack", "1"))) {
    int autoSlackTw = pageBudgetTw - writtenTw;
    int wantTw = GOOGLE_UNDERCOUNT_TW - autoSlackTw;
```

`googleExtraTwSeen` is `ctx.googleExtraTw`, and `ctx.googleExtraTw = 0` is written at the head of
**every page** — `:1473`, `:2017`, `:2234`, `:2387`, `:2594`. It is a **per-page** quantity.

So `googleExtraTwSeen > pageBudgetTw` asks for a page on which Google lays more *extra* height than
the whole sheet is tall. On an A4 sheet that is 16836 twips (841.9 pt) of excess on one page.

**Measured 14 Dec, `-Dp2w.debugBudget=1`, all 15 Google page-count refusals converted on this
engine: the largest per-page excess anywhere in the set is 12863 twips**
(`newspaper-2col-fullwidth-headline`). **Not one of the 15 satisfies the clause.**

| document | written | extra | budget | clause `extra > budget` |
|---|---:|---:|---:|:--|
| 300_prescription_rx | 16002 | 2751 | 16836 | no |
| 330_cad_drawing_sheet | 11339 | 766 | 11904 | no |
| 59_landscape_mixed_portrait p1 | 16117 | 3302 | 16836 | no |
| price-list-right-aligned-amounts | 16056 | 1077 | 16836 | no |
| newspaper-2col-fullwidth-headline | 16389 | **12863** | 16836 | no |
| 363_warranty_card | 15681 | 2985 | 16836 | no |

That is why this arm has closed exactly **one** document in its life
(`newsletter-3col-header-footer`, the single page in the corpus whose excess did exceed a sheet),
while every page the block's own comment describes — *"a page the rewrite itself wrote this pass,
and only the distance from that page's slack to the boundary"* — is skipped.

The comment and the code disagree. The comment describes `autoRewrote && slack < 1531`. The code
adds a clause the comment never mentions and that is arithmetically near-impossible.

**The clause is also inconsistent with its siblings**, which already use the honest test:
`:2217` `googleExtraTwSeen > 0 && writtenTw + googleExtraTwSeen + cellUnpaidTw > pageBudgetTw`,
`:2495` `googleExtraTwSeen > 0` then `judgedSlackTw = pageBudgetTw - (writtenTw + googleExtraTwSeen)`.

## 2. The honest clause, and what it measures

Patched, property-gated so both legs run on ONE build and differ in this clause alone:

```java
boolean autoSlackHonest = "honest".equals(System.getProperty("p2w.autoSlackScope", "budget"));
boolean autoSlackOver = autoSlackHonest
        ? (writtenTw + googleExtraTwSeen > pageBudgetTw)      // the page is OVER once Google's excess is added
        : (googleExtraTwSeen > pageBudgetTw);                 // the old, near-never-true clause
```

plus a second gate on what the shave must clear, because `GOOGLE_UNDERCOUNT_TW` (1531) is a floor
measured on one document and a page whose own excess is larger is shaved to a slack it still spills
through:

```java
int targetTw = GOOGLE_UNDERCOUNT_TW;
if ("extra".equals(System.getProperty("p2w.autoSlackTarget", "floor"))) {
    targetTw = Math.max(GOOGLE_UNDERCOUNT_TW, googleExtraTwSeen);
}
```

### Firing count on the 15 refusals (AUTOSLACK lines, no render)

| scope | documents that fire | pages |
|---|---:|---:|
| HEAD (`extra > budget`) | **0** | 0 |
| honest, target = 1531 floor | 4 | 5 |
| honest, target = max(1531, extra) | 4 | 5 |

Firing documents: `300_prescription_rx`, `330_cad_drawing_sheet`,
`59_landscape_mixed_portrait` (2 pages), `price-list-right-aligned-amounts`.

Shave amounts, every one paid in full by a single gap (`gave == want`, so `shaveGapThatCanPay` never
had to refuse a partial):

```
300_prescription_rx        slack=172  want=2579 gave=2579
330_cad_drawing_sheet      slack=158  want=1373 gave=1373
59_landscape p1            slack=523  want=2779 gave=2779
59_landscape p2            slack=594  want=937  gave=937
price-list-right-aligned   slack=649  want=882  gave=882
```

## 3. Measured in Google, through Drive, today

`gpage.py` with unique suffixes, two releases (`p2w-sf-14dec` floor, `p2w-se-14dec` extra), nothing
reused. `want` = the source PDF's page count.

| document | want | HEAD | floor target | extra target |
|---|---:|---:|---:|---:|
| 300_prescription_rx | 1 | 2 | 2 | **1 — CLEARED** |
| 59_landscape_mixed_portrait | 2 | 3 | **2 — CLEARED** | **2 — CLEARED** |
| 330_cad_drawing_sheet | 1 | 2 | 2 | 2 (identical bytes to floor: excess 766 < 1531) |
| price-list-right-aligned-amounts | 1 | 2 | 2 | 2 (identical bytes to floor: excess 1077 < 1531) |

**The extra target is the correct one** — the floor target leaves `300` at 2 pages because its own
excess (2751) is larger than the 1531 constant the shave aims for. This is the first measurement in
the class's history that shows the constant, not the mechanism, was the binding constraint.

So the honest clause **clears 2 of the 15 Google refusals** (`300_prescription_rx` 2→1,
`59_landscape_mixed_portrait` 3→2). It does not touch the other two because their excess is under
the floor and their bytes are unchanged.

## 4. Why it is NOT landed

The same build changes `word/document.xml` on **36 documents** of 244. Only **4** of those 36 are
refused; **32 are healthy**. A shave moves text by up to `want` twips (129 pt on `300`), so landing
it would pay 32 documents a displacement they were not asked for, to clear 2 refusals.

Full corpus, both legs, one build, `md5(word/document.xml)`:

```
documents compared : 244
document.xml CHANGED: 36
  refused  : 300_prescription_rx, 330_cad_drawing_sheet, 59_landscape_mixed_portrait,
             price-list-right-aligned-amounts
  healthy  : 11_stamp_with_signature_image, 12_stamp_across_page_break,
             26_footnote_marker_bottom_note_txtpos, 301_lab_report_panel, 302_radiology_report,
             303_discharge_summary, 305_vaccination_certificate, 315_gazette_notification,
             342_packing_list, 344_customs_declaration, 352_certificate_ornate_border,
             361_product_catalogue_grid, 371_experience_certificate, 374_org_chart,
             375_attendance_register, 391_survey_questionnaire_grid,
             39_small_caps_letter_spacing, 405_sheet_music_lyrics, 40_devanagari_shaping_font,
             57_centred_title_page_left_body_pages, 58_header_rule_footer_rule,
             62_two_col_newsletter_pull_quote, form16-part-b, gst-invoice-3line-items,
             gst-invoice-multipage-item-table, landscape-page-inside-portrait-document,
             marksheet-university-consolidated, mutual-fund-statement,
             newsletter-3col-header-footer, purchase-order,
             table-across-page-break-repeated-header, text-held-twice-shadow-text
```

### Two candidate scopes, both measured, neither separates the two groups

**Pre-shave slack.** Refused: 158, 172, 523, 594, 649. Healthy: 17, 78, 81, 148, 166, 214, 273, 290,
300, 351, 461, 515, 546, 555, 570, 593, 599, 631, 675, 708, 710, 769, 779, 804, 895, 910, 932, 950,
982, 1016, 1082, 1105, 1121, 1136, 1173, 1212, 1258, 1495, 1641, 1867, 1886, 1953, 2012, 2587.
**Complete overlap** — the healthy set spans both sides of every refused value.

**Source ink-bottom gap** (lowest `page_height - max(ink y1)` over the document's pages, PyMuPDF).
Refused: 10.0, 34.3, 38.1, 39.4 pt. Healthy: 0.0, 11.5, 16.0, 24.1 ×9, 32.7, 34.3 ×3, 34.4, 36.3,
38.4, 44.3, 58.4 ×2, 66.4, 68.4 ×2, 70.2, 72.4, 76.2, 76.4, 88.6 ×2, 106.3. **19 healthy documents
sit below 40 pt**, inside the refused band.

There is no signal the engine holds that says *which* of these pages Google spills. That is the same
conclusion `THE-13-RE-MEASURED-THE-PREDICTOR-REFUTED-13DEC-fixer.md` reached from the other side:
`googleExtraTw` over-estimates for healthy pages, which is why 32 of them are flagged here and
render at the right page count.

## 5. Disposition

The patch is saved, unlanded, at

    PATCHES/14DEC-AUTOSLACK-HONEST-SCOPE-CLEARS-2-REFUSALS-32-COLLATERAL.patch

`app/` was reverted whole (`git checkout -- app/`) and rebuilt; `regress.py --check` PASSES on
`ee5a5b45773ee07f`, the engine every one of the 244 results is stamped with. So no measurement was
invalidated by this run.

**What the next run should do with it.** Do not re-derive the clause defect — it is measured above.
The open question is the discriminator, and it is not in the docx. The cheapest place left to look
is the renderer: the 4 refused pages and the 32 healthy ones are told apart by nothing the writer
knows, so the only remaining discriminator is what Google actually does to them, which means a
Google render per document. 36 renders is the honest price of landing a 2-document win, and
`gpage.py` already does that in one trip — but `gpage.py` returns only a page count, so the
displacement those 32 would take cannot be seen from it. A run that wants this win must render the
32 through `gverify` (the 42 checks), not through `gpage`.

## 6. Instrument facts confirmed this run, worth not losing

* `regress.py --check` on this tree: **16 s wall, 196 MiB peak RSS**, PASS. Two earlier invocations
  in this same slot were OOM-killed at 1607 MiB and one took 361 s; both were transient pod memory
  pressure, not a defect in the gate. The 60 s beacon-commit timeout in `round.py` is therefore
  **usually** enough and occasionally not — recorded, not "fixed", because it was not reproduced
  under a clean pod.
* `ConvertAll` over the full 244-document corpus: **40 s** on one core, `-Xmx900m`.
* The engine builds in **7 s** when only `DocxWriter.java` changed.
* All 15 Google refusals are **OVER** (render has more pages than source): 13 are 1→2, and the three
  multi-sheet forms are 9→14, 9→14, 10→19 — agreeing with the 14 Dec HEAD control, not with the
  stale 12/12/13 in the store before it.
* LibreOffice refused = **6**, not 7: `041122`, `Fillable`, `78_mixed_english_devanagari_line`,
  `legal-indian-court-03`, `newspaper-2col-fullwidth-headline`, `script-tamil-01`. `newsletter-3col-header-footer`
  is no longer on the list — the old arm cleared it.
