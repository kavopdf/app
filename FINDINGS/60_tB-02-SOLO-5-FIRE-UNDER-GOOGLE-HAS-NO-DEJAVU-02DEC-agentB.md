# `60_text_column_right_edge`: the five solo documents fire UNDER, and the engine has no right constraint to fix them with

**02 Dec 2026 · agent B, relay slot 21:13 · static + stored-verdict analysis, nothing landed**

## The check

`verify_google.py:2652-2976`. A "column" is a cluster of ink-run left edges in 10 pt buckets
(`columns()`, :2778-2808) with at least 3 lines or 5% of the body lines, top/bottom 6% bands dropped.
The "right edge" is the column's **widest line** plus one median word of slack, capped at 40 pt
(`edge()`, :2811-2860). Verdict per source column (:2960-2963), constants at :2712-2719:

    overrun   rg > rs + 6.0 + slack
    underrun  rg < rs - 8.0 - slack

## The documents (48 stored rows; the brief's 8/5/3 split does not match the store)

- **alone, 5**: `302_radiology_report`, `313_power_of_attorney`, `316_contract_with_schedules`,
  `321_auditors_report`, `370_offer_letter`.
- **with `18_displacement`, 29** — includes `77_arabic_rtl_document`, `406_passport_mrz_page`,
  `academic-paper-ieee-2col-abstract`, `boq-tender-bill-of-quantities`.
- **with `47_margins` and no 18, 5**: `310_court_judgment`, `317_rti_response`, `365_recipe_card`,
  `magazine-2col-pullquote-spanning`, `table-of-contents-dot-leaders`.

## Why the five cannot be fixed by an indent

All five fire **UNDER**, measured: 302 −68.13, 313 −60.97, 316 −63.21, 321 −68.09, 370 −78.73 pt
(`FINDINGS/60_text_column_right_edge-census-144329-cc9f.md:85-89`). An indent only shortens a line, so
it cannot close an underrun. The shortfall is the **face**: these documents are set in DejaVu, Google has
no DejaVu, and every measured substitute is ~11.6% narrower
(`FINDINGS/60_text_column_right_edge-GOOGLE-HAS-NO-DEJAVU-0830-fixer.md` §2-4); `w:spacing` and `w:w`
are measured-ignored (`google_safe.py:71-79`).

## The engine defect that makes it a class

`DocxWriter.java:4450` `int rightTw = 0;` is reassigned only for a centred line off the paper's centre
(:4466) and a right-aligned line (:4472, :4478). A left-aligned body line emits `w:ind w:right="0"`
(:4677-4678) inside a section whose right page margin is also 0 (:2454), and gets no `w:jc` (:4679-4680).
`bandLeftTw` (:2512-2530) returns 0 outside a table cell and **no `bandRightTw` exists**: the writer has
no column-right concept for body text at all.

## What is left to try, in order

1. **Extent-pinning**: `w:ind w:right = pageWidth − column right` plus `w:jc="both"` where the source
   column's full lines share one right edge. Measured 5/5 at 42/42 in **LibreOffice** (60-P) and never
   through Google; 302 re-breaks 23 → 36 lines, which is the risk.
2. Before spending a slot on it: **one Google round trip on 302** to settle whether Google honours
   `w:jc` on a one-line paragraph. `321`'s +0.60 pt is a tab-stop line, so it does not prove that.

Group (b) cannot be cleared by any `60` change (18 is vertical, `med_dy`/`worst_dy`) and group (c) is
`47_margins`, which compares matched runs' x (:4508-4514), not the right indent. The tractable target is
the solo five, worth 5 documents.
