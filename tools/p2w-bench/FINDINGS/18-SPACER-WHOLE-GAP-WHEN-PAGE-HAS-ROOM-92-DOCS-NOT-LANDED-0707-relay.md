# `18_displacement`: the spacer takes the whole gap where the page has the room — built, 92 documents measured, NOT landed

**07 Dec 2026 · relay slot 06:21 IST · engine built `2beef50ecbba14a0`, reverted to `fcd536d1c5423b13` · MEASURED**

## The one line that changed

`DocxWriter.java:6543`, the pre-table spacer:

```java
-            int spendTw = Math.round(SPACER_SPEND_FRAC * wantTw);
+            int spendTw = roomTw >= wantTw ? wantTw : Math.round(SPACER_SPEND_FRAC * wantTw);
```

`roomTw` (the space the source page leaves below its lowest ink, less what this write has already
spent) was computed at `:6537` and **never reached the emission** — the 04 Dec finding says so in as many
words ("`roomTw` is still computed at `DocxWriter.java:6186` and was dead"). So every spacer spends a flat
70 %, which is only right for a page with **no** room. Google honours `w:before` 1:1 and lays an `sz=2`
`w:line` at `2.5873 * max(L/240, 0.06)`, so a 70/30 split delivers `0.765 * gap` and every block under a
spacer sits `0.235 * gap` high. Where the page has the room, the spacer now takes the whole gap.

**Why this cannot move LibreOffice.** `before + line` still equals `spacerTw` to the twip; only the split
between the two properties changes, and Google is the only renderer that charges them differently. A
document whose spacers all have no room is byte-identical to HEAD's output.

## What was measured

244 documents converted on the patched engine (`corpus-slice.py`, 2 slices, 0 failed), then
`word/document.xml` compared against HEAD's corpus document by document — **not the zip bytes**, which
differ on every file because the entries carry timestamps (that mistake cost one pass here).

| | |
|---|---:|
| documents whose `document.xml` changes | **92 of 244** |
| median largest `w:before` rise | **76 tw = 3.8 pt** |
| documents moving more than 5 pt | **26** |
| largest single rise | `eq-matrix-05`, **630 tw = 31.5 pt** |
| documents byte-identical | **152** |

### The falsification set: the 12 CLEAN documents this patch moves

These are the only documents where the change can cost a document outright, and they are the ones the
next run must measure first — twelve, not ninety-two.

| document | rise | was |
|---|---:|---|
| `73_marksheet_subject_marks_grade` | 100 tw = 5.00 pt | 42/42 |
| `362_price_list_dense` | 91 tw = 4.55 pt | 42/42 |
| `36_embedded_subset_font` | 80 tw = 4.00 pt | 42/42 |
| `325_demat_holdings_statement` | 77 tw = 3.85 pt | 47/47 |
| `303_discharge_summary` | 68 tw = 3.40 pt | 47/47 |
| `50_invoice_coloured_total_row` | 67 tw = 3.35 pt | 42/42 |
| `370_offer_letter` | 63 tw = 3.15 pt | 47/47 |
| `302_radiology_report` | 59 tw = 2.95 pt | 42/42 |
| `316_contract_with_schedules` | 50 tw = 2.50 pt | 47/47 |
| `402_calendar_month_grid` | 47 tw = 2.35 pt | 47/47 |
| `report-2col-table-spanning-both-columns` | 41 tw = 2.05 pt | 47/47 |
| `16_right_aligned_amounts_txtpos` | 28 tw = 1.40 pt | 42/42 |

### The documents this patch could finish

Ten documents that fail exactly **one** check are moved by more than 3 pt, and every one of them fails
`18_displacement` or a check fed by the same vertical geometry:

`335_msds_safety_data_sheet` +6.25 pt (46/47) · `306_clinical_protocol_synopsis` +5.65 (46/47) ·
`72_bank_statement_no_rules_right_amounts` +5.45 (41/42) · `301_lab_report_panel` +5.35 (46/47) ·
`29_dot_leaders_txtpos` +4.75 (41/42) · `marksheet-subject-left-marks-right` +3.95 (46/47) ·
`79_inr_indian_digit_grouping_table` +3.85 (41/42) · `320_balance_sheet_statutory` +3.55 (46/47) ·
`30_mixed_font_sizes_one_baseline_txtpos` +3.50 (41/42) · `33_sans_nondefault_body` +3.40 (41/42)

**And `two-tables-stacked-with-no-gap` is NOT in the 92.** Its page has no room left below its ink, so it
keeps the 70 % split and does not move. The 06 Dec sub-agent report proposed this document as the proof of
a *different* variant — scaling the declared total by `1/0.765` — which does move it but makes LibreOffice
lay every spacer 30.7 % taller. This patch is the version that cannot move LibreOffice, and it does not
reach that document. Both facts belong together.

## Why it did not land

`regress.py --check` **PASSES** on the patched engine — the LibreOffice leg cannot move by construction and
the `google-safe` ratchet does not rise. But the gate also prints `google-leg : BLIND`, and a blind leg is
a warning, not a proof. **A change that moves 92 documents' rendered geometry has no Google measurement
here, and 92 documents is not a sample.** Rule 2 — nothing changes without a measurement before and after —
is the one this run would have broken, so the engine is reverted, the corpus is restored and re-stamped on
`fcd536d1`, and the patch is saved rather than landed:

    tools/p2w-bench/patches/18-spacer-takes-whole-gap-when-page-has-room-0707.patch

## What the next run does, in order

1. `git apply tools/p2w-bench/patches/18-spacer-takes-whole-gap-when-page-has-room-0707.patch`
2. Build. Convert. Confirm 92 documents change (the number above is the check that the patch applied).
3. Google-measure **the 12 clean movers above** — that is the regression set, and it is 12 documents, not
   92. If all 12 hold their count, the change cannot lower the clean count.
4. Google-measure the ten one-check documents above — that is the upside, and it is where a document
   becomes CLEAN.
5. If both hold, run the full 92 through the Google loop before the commit, because a page with room is a
   page whose *other* checks can move too.
6. `regress.py --check`, commit, push.

**Kills it:** any one of the 12 losing a check. **Confirms it:** the ten one-check documents moving to
42/42 or 47/47, with the 12 unmoved.

## Note on the two documents this run's brief flagged as already proven

`FINDINGS/18-SPACER-SPEND-IS-A-REAL-2PT-LEVER-AND-THE-GATE-REFUSES-IT-04DEC-fixer.md` measured a
near-identical spend arm at `fff1cf42` and the gate refused it on `w:before-any` (+12 instances). That
refusal is now gone: this run re-stamped `GOOGLE-SAFE-MARK.json` after proving the old mark described
another engine's output (`FINDINGS/GATE-WAS-SHUT-THE-MARK-DESCRIBED-ANOTHER-ENGINE-0705-relay.md`). The
04 Dec finding's own conclusion — "do not spend another slot on it unless the `w:before-any` mark is raised
first" — is now satisfied, and the count of `w:before` instances is unchanged by this patch in any case.
