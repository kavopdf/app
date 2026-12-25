# 26 DEC — `defect-group-big:header-footer` (7/10 attempts, 8/10 ledger): is there ONE further untried lever that could clear `44_header_footer` on any of the 29 documents still failing it?

**Repo read (read-only):** `kavopdf/app` at HEAD, `git clone --depth 1`, nothing edited, nothing built, nothing converted. Engine in the tree `108b18688a15b3fc` (attempt 7's landed build). All numbers below are read from the committed stores, not re-measured.

---

## 1. The answer

**YES — the multi-page section-footer hoist: widen `footPart()` (`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:3616`) past its single-page guard (`:3568`, `if (result.pages.size() != 1) return xml;`) and its page-break guard (`:3617`), with a per-page measured foot band, so a repeating running foot is placed by the section's `w:footer` distance instead of by a `w:before` in the flow.**

It is a different construct from the shave cap: the cap *subtracts* twips from the foot paragraph's `w:before` inside the FOOTERGAP block (`:2820-2832`); `footPart()` *moves the paragraph out of the body* into a `word/footer1.xml` part with its gap zeroed, adds `w:footerReference` and sets `w:footer` to the measured distance (`:3695-3704`). No attempt 1–7 touched it — all seven are shave-cap variants.

Why it can clear `44_header_footer` on the documents in question:

* The check's claim population is **band lines that repeat on two or more pages** (`tools/p2w-bench/verify_google.py:4336-4342`), and its verdict fails if any repeating line is not found **on its own page, in the band or within `_44tol`** (`:4382-4390`, `:4413-4419`). A foot line that repeats on every page but is placed by flow at a different offset per page fails exactly that clause.
* The store already carries the offsets. In `benchmarks/gverify/*.json` → `displacement.out_runs`, the running foot of the multi-page documents among the 29 sits far above its source y: `Page 2 of 2` dy −36.4 pt (`58_header_rule_footer_rule`), `Page 2 of 2` −57.0 pt (`57_centred_title_page_left_body_pages`), `Page 2 of 3` −81.1 / `Page 3 of 3` −195.3 pt (`very-long-single-column-table`), `Page N of 4` −46.9 / −119.1 / −119.1 / −103.2 pt (`gst-invoice-multipage-item-table`), `Page N of 5` −115.0 / −211.0 pt (`bank-statement-5-pages`), `Page N of 2` −87.2 / −113.4 pt (`mutual-fund-statement`), `Page 1/2 of 2` −77.3 / −155.4 pt (`form16-part-b`), `Page N of 3` −67.1 / −154.3 / −44.3 pt (`table-across-page-break-repeated-header`), `Record 002..300 of 300` −75.0 pt (`416_many_tiny_pages`). `_44tol(size 6.4)` is `2 * min(max(0.35*6.4,1.5),4.5)` = 4.48 pt, so every one of these is outside both the band and the tolerance: the repeating line is `lost`.
* `footPart()` is the construct that was measured to fix exactly this shape: the docstring (`:3597-3615`) records the gap of 5174 tw (258.7 pt) turned into a section footer landing at 797.1–808.1 pt against the source's 798.8–807.6, and says "A footer placed by the section cannot overflow". The check's own comment (`verify_google.py:4345-4351`) records that no header/footer part is emitted across the corpus — because this transform is gated to one page.
* The mechanism has been measured on one of the 29: `FINDINGS/19DEC-ROW1-RUNNING-FOOT-ON-A-MULTIPAGE-DOC-IS-BODY-TEXT-agent.md` measured `gst-invoice-multipage-item-table` (4 pages) with the foot 64.4 / 110.4 / 110.4 / 91.0 pt high on pages 1–4 — "a DIFFERENT offset per page, which is a line placed by flow" — and quotes the guard that skips the hoist on that document, then explicitly does not land the widening.

**Two caveats, stated plainly.**

1. **It is untried as a deliberate lever, but it is not untested.** On 22 Dec, attempt 3 on row `open:form16-part-b` (`ATTEMPTS.json`, 2026-12-22 16:24, reverted) built `foldTopGapPerSection`; because the fold and `footPart()` shared the `result.pages.size() != 1` early return, the attempt **accidentally un-gated `footPart()` for multi-page documents**, and the attempt's own reason says "that is what cost the four COLLAPSING documents (5→1, 300→32, 3→1, 2→1)" — i.e. `412_page_labels_roman`, `416_many_tiny_pages`, `602_bookmarked_annual_report`, `417_rotate180_and_mirrored`. So the widening must re-derive the single-page version's four guards per page (body-box bottom, foot line above the box, foot band at 0.90 of the sheet, face-only-used-here — `:3663-3692`) rather than simply dropping the guard. The 19 Dec finding says the same and names it as the next step.
2. **It does not reach the 13 single-page documents of the 29** (they are listed in §2): `footPart()` already runs on those, so their `44` failure is a band line that is absent from its page entirely (`dropped`, `verify_google.py:4413`) for a reason the store does not record. For those the honest answer is that no untried construct is named by any artifact I read.

---

## 2. The 29 documents failing `44_header_footer` at HEAD, fewest other failures first

29 of 244 records carry `44_header_footer` in `failed`; 28 of 244 are clean. **All 29 have `pages == want`** — none is a page-count refusal, so this is not a page-count row. The store keeps only `passed`/`total`/`failed`/`displacement`; it does **not** keep the check's `(claim, unmet)` pair, so "what the check reports" is not stated in the store for any of them except where an old probe recorded it (one case, below).

| # | document | failures | other failed checks | pages | score | foot-line evidence in `displacement.out_runs` |
|--:|:--|--:|:--|--:|:--|:--|
| 1 | `57_centred_title_page_left_body_pages` | 2 | 18_displacement | 2 | 40/42 | `Page 2 of 2` dy −57.0 (size 8.0) |
| 2 | `58_header_rule_footer_rule` | 2 | 18_displacement | 2 | 40/42 | `Page 2 of 2` dy −36.4 (size 8.0) |
| 3 | `legal-indian-court-03` | 2 | 18_displacement | 2 | 40/42 | none — not stated |
| 4 | `very-long-single-column-table` | 2 | 18_displacement | 3 | 45/47 | `Page 2 of 3` −81.1, `Page 3 of 3` −195.3 (size 6.4) |
| 5 | `412_page_labels_roman` | 3 | 18_displacement, 23_line_pitch | 5 | 39/42 | no `Page N` run out of tolerance; `Body page 1/2` −48.8 (size 14.0) |
| 6 | `416_many_tiny_pages` | 3 | 18_displacement, 23_line_pitch | 300 | 39/42 | `Record 002..300 of 300` −75.0 (size 16.0) |
| 7 | `form16-part-b` | 3 | 18_displacement, 59_shape_anchor | 2 | 44/47 | `Page 1 of 2` −77.3, `Page 2 of 2` −155.4 (size 6.4) |
| 8 | `gst-invoice-multipage-item-table` | 3 | 18_displacement, 25_invisible_text | 4 | 44/47 | `Page 1 of 4` −46.9, `Page 2/3 of 4` −119.1, `Page 4 of 4` −103.2 (size 6.4) |
| 9 | `table-across-page-break-repeated-header` | 3 | 18_displacement, 59_shape_anchor | 3 | 44/47 | `Page 1 of 3` −67.1, `Page 2 of 3` −154.3, `Page 3 of 3` −44.3 (size 6.4) |
| 10 | `324_loan_amortisation_schedule` | 4 | 18_displacement, 23_line_pitch, 25_invisible_text | 7 | 43/47 | no foot line in the out-of-tolerance list — not stated |
| 11 | `bank-statement-5-pages` | 4 | 18_displacement, 25_invisible_text, 59_shape_anchor | 5 | 43/47 | `Page 1 of 5` −115.0, `Page 2..5 of 5` −211.0 (size 6.4) |
| 12 | `mutual-fund-statement` | 5 | 04_chars_missing, 18_displacement, 25_invisible_text, 59_shape_anchor, 66_table_cell_width | 2 | 42/47 | `Page 1 of 2` −87.2, `Page 2 of 2` −113.4 (size 6.4) |

The remaining 17 (5 to 23 failures): `353_admit_card` (1 page), `20_numbered_list_separate_column_txtpos` (1), `66_two_col_footnotes_bottom` (1), `80_gstin_pan_cin_ifsc_table` (1), `15_stamp_on_scanned_page` (1), `65_two_col_full_width_figure_caption` (1), `331_pid_diagram` (1), `academic-paper-ieee-2col-abstract` (2), `magazine-2col-pullquote-spanning` (1), `gst-invoice-horizontal-rules-only` (1), `policy-2col-spanning-section-heading` (1), `script-gujarati-04` (1), `69_two_col_legal_numbered_clauses` (1), `322_mutual_fund_factsheet` (1), `Prakashan_Print_Fidelity_Handbook` (10), `041122-Account_Opening_Form` (9), `Account_Opening_Form_Fillable_filled` (9).

Split: **16 multi-page, 13 single-page.** The multi-page 16 are exactly the population the section-footer hoist is blocked from touching.

The only per-check detail anywhere in the repo for one of these is the 19 Dec probe of `gst-invoice-multipage-item-table`: `44_header_footer source=40 render=36` (claim 40, 4 unmet) — a count mismatch, with the four missing items attributed in that finding to the displaced running foot on pages 1–4.

---

## 3. Candidate levers: refuted or untried

| lever | construct (file:line) | status |
|:--|:--|:--|
| FOOTERGAP shave cap — band floor only | `DocxWriter.java:2820-2832` (form at the time) | **refuted** — attempt 1 (`ATTEMPTS.json` key `defect-group:header-footer`, 24 Dec 13:51): page 1 cleared, page 2 foot still out of band (frac 0.879), 44 still fails |
| shave cap + continuation-page top gap (`pageTopGapTw`) | `:2166`, `:2820-2826` | **refuted** — attempt 2 (24 Dec 15:53): clears 44 on balance-sheet, refused by `regress.py --check` (construct ratchet: `w:before-any` 69→70 on 326, 62→63 on 381) |
| shave cap + overrun term (`min(cellGrowTw, overrunTw, band floor)`) | `:2822-2825` | **refuted** — attempt 3 (25 Dec 06:39): overrun term does not bind (1963 vs cap 288); same ratchet; variant B (band branch only) pays nothing and still raises the mark |
| shave cap on all 31 moved documents | same | **refuted** — attempt 4 (25 Dec 18:21): 1 gain, 1 new Google page-count refusal (`360_restaurant_menu` 1→2) |
| pinned-residue gate (`shaveCapTw < cellGrowPinnedTw` → drop the cap) | same | **refuted** — attempt 5 (25 Dec 18:34): 0 gained, 0 lost, 0 refused — a no-op in Google |
| shave cap scoped to continuation pages (`pageNo > 1`) | `:2386` | **refuted** — attempt 6 (25 Dec 20:40): 0 gained, 0 lost; the gain needs the page-1 cap too |
| shave cap gated on `cellGrowPinnedTw * 4 < cellGrowTw` | `:2820` | **LANDED** — attempt 7 (25 Dec 21:02), engine `108b18688a15b3fc`; `balance-sheet-and-profit-loss` 45/47 → 46/47; 0 lost, 0 refused on both legs. Not a candidate — it is the construct already in the tree |
| **multi-page section-footer hoist (widen `footPart()`)** | **`DocxWriter.java:3616`, guards `:3568`, `:3617`, body `:3663-3704`** | **UNTRIED as a deliberate lever.** No attempt in either header-footer key names it (the group's findings mention `footPart()` only as the 0.90 band constant). Only measurement is the accidental un-gating inside `open:form16-part-b` attempt 3 (22 Dec, reverted), which collapsed 4 documents' page counts — a reason to re-derive the four guards, not a refutation |
| per-page top-gap fold into `w:pgMar w:top` (`foldTopGapPerSection`) | `foldTopGapIntoMargin` | **refuted** — `ATTEMPTS.json` `open:form16-part-b` attempt 3 (22 Dec 16:24, reverted, row at 3/3): gained checks on 6 documents including `57_centred_title_page_left_body_pages` 40→42 (clean), `58_header_rule_footer_rule` 40→41, `bank-statement-5-pages` 43→45, `gst-invoice-multipage-item-table` 43→45, `table-across-page-break-repeated-header` 44→45 — but 8 Google page-count refusals |
| emit a real `w:hdr` header part | `sectPrXml` `:5014` (`w:header="0" w:footer="0"`) | **refuted by measurement** recorded in `verify_google.py:4345-4351`: injecting a header part into `bank-statement-5-pages` moves every body line +10.9 pt, and paying with real section margins moves the body the whole top margin (+92.5 pt, 354 of 525 body lines no longer findable) |
| foot-band anchored textbox → flow text (four sites, `inFootBand`) | `:698-704`, call sites `:6204`, `:6231`, `:7218`, `:7255` | **already landed** (24 Nov, `FINDINGS/FOOTBAND-FOUR-SITES-61-IS-CLEAN-24NOV.md`: `61_two_col_abstract_spanning` 40/42 → 42/42 in Google) — a different construct from the cap, but not untried |
| `-Dp2w.lineRule=autoflow` | `lineMode()` | **measured, not landed** — `FINDINGS/25DEC-AUTOFLOW-ON-THE-44-CLEARS-8-IN-GOOGLE-AND-LOSES-12-25DEC-fixer.md`: 8 documents became clean, 12 lost a check, one of them `script-mixed-indian-07` **losing `44_header_footer`** |
| `-Dp2w.autoEm=1.10` | property | **measured, not landed** — `FINDINGS/ROW1-MUTUAL-FUND-THE-FOOTER-PAYS-161-PT-OF-GROWTH-GOOGLE-DOES-NOT-CHARGE-20DEC-agent.md`: holds `mutual-fund-statement` at 2 Google pages, LO share5 19.50 → 0.31, not corpus-measured; not a band-placement construct |
| charge-size fit to `displacement.med_dy` (cellGrowTw 161 pt against a measured 26 pt) | FOOTERGAP charge | **untried**, but it is the same block and the same quantity the shave cap already manipulates — it does not clear the `w:before-any` construct ratchet that killed attempts 2–4, so it is not a separate construct |

---

## 4. What the next attempt should measure (if the lever is taken)

1. Per-page foot band: for each page of a multi-page document, the last text-bearing top-level paragraph before that page's break, its measured bottom (`ctx.footBottomPt` per page, not a spacing sum — `footPart` `:3649-3660` records the 16.7-to-49.5 pt error of the sum), and its text.
2. If the foot text repeats (digit-normalised, as the check does at `verify_google.py:4403-4405`), emit one footer part and set `w:footer` from the last page's measured bottom; re-derive the four single-page guards (`:3663-3692`) per page.
3. Measure all 244 in Google and LibreOffice — the 22 Dec collapse (4 documents) is the regression to check first: `412_page_labels_roman`, `416_many_tiny_pages`, `602_bookmarked_annual_report`, `417_rotate180_and_mirrored`.
4. `regress.py --check` will police the `w:before-any` construct ratchet; moving the foot into a footer part removes a `w:before` rather than raising it, so the ratchet should fall — not stated in any artifact, an inference from `google_safe`'s definition of the mark.

---

## Open questions:

* The store (`benchmarks/gverify/*.json`) does not keep the `44_header_footer` `(claim, unmet)` pair, so for the 13 single-page documents of the 29 I cannot say whether the band line is `dropped` (absent from the page) or `lost` (off-band beyond tolerance), and no artifact I read names a lever for them. A re-run of the check with detail on those 13 (read-only, `verify_google.py` already computes the lists) would settle whether any construct beyond `footPart()` applies to them.
* Whether the multi-page hoist can clear `44_header_footer` without losing a page count on the 16 multi-page documents is unmeasured; only the bundled 22 Dec accident exists, and it collapsed four documents.
