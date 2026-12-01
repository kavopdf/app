# 18_displacement: the room-floored spend, built and measured in Google on one engine - and NOT landed

**01 Dec 2026, fixer slot 11:21. Engine HEAD `2d7332b40254490c`; patched `dd7dc085f827251a`.**
Measurement: Google Docs (upload -> Doc -> export PDF -> 42 checks via `verify_google.compare`).
The patch was built, converted and exported; it is **reverted in the tree** and preserved here as a patch.

## The rule tested

`DocxWriter.java:6171` today spends a flat `SPACER_SPEND_FRAC = 0.70` of every table gap in `w:before`
(Google draws 1:1) and leaves 0.30 in `w:line … exact` (Google draws 21.6 %), so **76.5 % of every gap
reaches the reader**. `roomTw` is computed at `:6161` and is dead. The rule:

    roomFrac = min(1, roomTw / wantTw)
    spendTw  = round(max(0.70, roomFrac) * wantTw)

The floor keeps every page with no slack exactly where it is (the two documents the 0.70 was fitted on
have `roomTw == 0`), and spends the whole gap where the page can hold it.

## What the patch does to the bytes (measured, not inferred)

All 14 documents converted with the patched engine differ from HEAD in `word/document.xml` and in nothing
else (`diff -rq` on the unzipped package). Example, `72_bank_statement_no_rules_right_amounts`:

    HEAD    <w:spacing w:before="256" w:line="110" w:lineRule="exact"/>   (256+110 = 366)
    PATCHED <w:spacing w:before="365" w:line="1"   w:lineRule="exact"/>   (365+1   = 366)

109 twips (5.45 pt) moved from the property Google charges at 21.6 % into the one it charges 1:1. The sum
is preserved to the twip, which is why LibreOffice/Word cannot see a different page.

## The Google result - and why it is NOT yet a win

The 14 documents where `18_displacement` is the only stored failure, all exported to Google and scored:

| document | stored (engine a05b20eb) | HEAD, same engine | PATCHED, same engine |
|---|---|---|---|
| 31_times_body_arial_headings | 41/42 | not measured | **42/42** |
| insurance-policy-schedule | 46/47 | not measured | **47/47** |
| mobile-bill | 46/47 | not measured | **47/47** |
| two-tables-stacked-with-no-gap | 46/47 | not measured | **47/47** |
| 72_bank_statement_no_rules_right_amounts | 41/42 | 41/42 | 41/42 |
| 36_embedded_subset_font | 41/42 | 40/42 | 40/42 |
| 68_journal_wide_table_spanning | 41/42 | 40/42 | 40/42 |
| balance-sheet-two-columns-of-figures | 41/42 | 40/42 | 40/42 |
| 16_right_aligned_amounts_txtpos | 41/42 | - | 41/42 |
| 362_price_list_dense | 41/42 | - | 41/42 |
| 71_invoice_space_aligned_no_rules | 41/42 | - | 41/42 |
| 74_balance_sheet_indented_subitems | 41/42 | - | 41/42 |
| bus-timetable-station-left-times-right | 41/42 | - | 41/42 |
| table-with-no-header-row | 46/47 | - | 46/47 |

**Two facts, and the second is the reason nothing was committed:**

1. **The three documents that look like regressions are not the patch.** HEAD and PATCHED on the same
   engine both give 40/42 with the identical failing checks (`18_displacement,59_shape_anchor` twice,
   `18_displacement,60_text_column_right_edge` once). The loss is engine drift since `a05b20eb`, not this
   change. Measured on the same engine, same slot.
2. **Where both sides were measured on one engine the patch changed nothing**: 4 of 4 identical
   (72_bank 41/42, 36_embedded 40/42, 68_journal 40/42, balance-sheet 40/42). The four apparent wins were
   compared against rows from an engine two revisions old and **have no same-engine HEAD to beat**. On the
   one document whose gap the patch actually moves by 5.45 pt, the check did not flip.

So the honest verdict is **neutral on the evidence that is controlled, and unproven on the evidence that
is not**. Landing it would need a full 213-document re-conversion and the 43-minute score to satisfy
`regress.py --check`, and this slot had neither.

## The falsifier the next run must run (4 documents, ~6 minutes)

Upload HEAD and PATCHED for `31_times_body_arial_headings`, `insurance-policy-schedule`, `mobile-bill`,
`two-tables-stacked-with-no-gap` (all four single-page, all four now 42/42 or 47/47 patched) and require
**HEAD < PATCHED on at least one of them**. If HEAD already reads 42/42 / 47/47, the four wins are engine
drift, the rule buys nothing, and this patch should be retired rather than landed.

## The patch

```diff
-            int spendTw = Math.round(SPACER_SPEND_FRAC * wantTw);
+            float roomFrac = wantTw > 0 ? Math.min(1f, roomTw / (float) wantTw) : 1f;
+            int spendTw = Math.round(Math.max(SPACER_SPEND_FRAC, roomFrac) * wantTw);
```

`roomTw` is already computed at `DocxWriter.java:6161` and currently unused.

## The Google loop itself, re-proven

`upload(path=...)` -> `GOOGLEDRIVE_CREATE_FILE` -> `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` worked for
17 documents this slot, in parallel, with no refusal. What it could not do is `gverify.py --collect`:
that tool compares `out/`'s stamp to the tree's engine, so a patched corpus cannot be collected until
`corpus-convert.py --force` has rebuilt all 214 and written the stamp. `verify_google.compare(src, gd,
docx)` is the same instrument without the stamp check and was used instead - which is why these verdicts
are **not** in the store, only here.
