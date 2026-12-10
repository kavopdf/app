# The stamp after the foot line was read as body text — 10 store refusals closed, 23 on the touched set

**11 Dec 2026 · fixer slot 01:02 IST · engine in tree at start `9d51082753d59896`, landed as `077d6e8750ab51e4`**

**Stage A.** Google refused 33, LibreOffice refused 8 at the start. Both above zero, so Stage A was the
only work and `[page-count]` the only row. No new class was taken.

## The one change

`DocxWriter.footPart()` asks three questions of the body XML: which paragraph is the foot line, does
anything after it carry text, and does anything above it carry text. All three used `hasText()`, which
counts **every** `w:t` in the paragraph — including the words inside an anchored stamp's
`w:txbxContent`.

A stamp is a `wp:anchor` at an absolute `posOffset` from the page. It has no flow: it cannot be pushed
by the foot line and it does not follow it. But `hasText()` read its words as body text, so this guard

```java
// Nothing after the foot line may carry text: a paragraph below it means the foot band is
// not where the page's last words are, and this transform has no measurement there.
for (int i = pick + 1; i < paras.size(); i++) {
    if (hasText(...)) return xml;
}
```

declined on **every document whose last body block is a stamp**. The foot line stayed a body paragraph
with its `w:before`, Google answered with a second sheet carrying it, and the document was refused.

The change is one new predicate, `hasFlowText(para)`: strip `<w:txbxContent>…</w:txbxContent>`, then
run the existing `hasText()`. It is used in the three places `footPart()` asks about flow. Nothing
else in the engine changed.

## Measured — Google, primary renderer, before and after, on every document whose bytes move

The touched set is the **entry-content hash** of every zip entry of all 244 `.docx`, computed once on
HEAD's engine (`git stash`, build, convert to `/tmp/out-head`) and once on the patched engine:
**37 of 244 differ**. All 37 were rendered through Drive twice — HEAD's bytes and the patched bytes —
and scored by `verify_google.py`.

| | HEAD bytes | patched bytes |
|:--|--:|--:|
| page-count **refused** | **23** | **0** |
| documents newly refused | — | **0** |
| documents that lost a check | — | **0** |
| documents that gained a failing check | — | 0 |
| refusals cleared | — | **23** |

Refusals cleared, by document:
`041122-Account_Opening_Form`, `05_round_company_seal_curved_text`, `14_stamp_chars_positioned_td`,
`305_vaccination_certificate`, `312_affidavit_stamp_paper`, `318_court_summons_form`,
`352_certificate_ornate_border`, `361_product_catalogue_grid`, `371_experience_certificate`,
`401_trifold_brochure`, `60_page_border`, `80_gstin_pan_cin_ifsc_table`,
`Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`,
`academic-paper-ieee-2col-abstract`, `admit-card`, `delivery-challan`, `eq-matrix-05`,
`legal-lineno-table-04`, `newspaper-2col-fullwidth-headline`, `policy-2col-spanning-section-heading`,
`property-tax-receipt`, `table-with-rotated-header`.

The store's own count moves **33 → 23** refused (`gverify.py --report`), because only 10 of the 33
were in the touched set; the other 13 in the touched set were scored-and-failing on the older engine
`807d2127417fe090` and are refused on the engine that was actually in the tree.

**So the 33 was an undercount of HEAD, and that is the second finding here.** 121 of the 244 records
were `unknown` on an older engine, and 13 documents the store called *scored* are refused when their
bytes are measured on the engine in the tree. The honest HEAD figure is **at least 46**. It is 23 now.

## Proof on one document, end to end

`delivery-challan`, whose body ends `… w:before="7669"` (383.45 pt) on the foot line and then one
paragraph holding two anchored stamps:

    HEAD bytes     → Google 2 pages   (measured, and the control still reads 2 after the patch's bytes existed)
    patched bytes  → Google 1 page    (FOOTPART 816.47 prev=397.81 pageTw=16838 bottomTw=16329)

## Why the LibreOffice leg does not refuse it

| | result |
|:--|:--|
| `regress.py --check`, full corpus, both formats | **PASS** — "nothing got worse in both formats, and the table matches this engine" |
| debt ratchet | 5 movement(s), all of them the same five that were justified before this change; this change added none |
| RANKING.csv | re-measured 243/243 on the new engine, published by `rank.py`, `measure_gate.py` READY |
| LibreOffice refusals | 8 → 8, unchanged |

The LO table moved 5 documents by the same amounts it moved before this change (07_stamp_over_table
2.70→4.05, 14_stamp_chars 5.08→6.84, 300_prescription 0.35→4.76, 390_wide_data 3.23→4.84,
59_landscape 0.01→14.67) — those five are `page-count` documents already frozen in
`DEBT-SNAPSHOT.json` and justified as such; the numbers are identical on both byte sets, which is
the check that this change is not their cause.

## The txt gate fails, and it is not this change

`regress-txt-gate.sh` reports FAIL on `601_fillable_admission_form`, `Account_Opening_Form_Fillable_filled`
and `checkbox-acroform-08` (`t08` population 18→17, 264→261, 10→8). **All 244 `.txt` files are
byte-identical between HEAD's engine and this one** (md5, 244 compared, 0 differ), so this change
cannot be their cause. It is the pre-existing failure the 10 Dec run proved by stashing; the evidence
here is the stronger one — the bytes are the same file.

## What this leaves

23 refused, none of them touched by this change. Their shape, from the census of all 33:
the foot line is **not** the last flow paragraph and **not** a large-`w:before` band — `300_prescription_rx`
(before 31), `301_lab_report_panel` (0), `320_balance_sheet_statutory` (0), `341_shipping_manifest` (0),
`390_wide_data_appendix` (0), `bus-timetable-station-left-times-right` (0), `newsletter-3col-header-footer`
(0), `price-list-*` (0, 0), `370_offer_letter` (297), `363_warranty_card` (109), `406_passport_mrz_page`
(461), `52_one_cm_margin_wide_body` (548). Those pages are simply too tall by a hair for Google's line
box, and the next lever is the slack `fitPage()` leaves (`DocxWriter.java:992`,
`room = budgetTw - flowTw`, with `googleExtraTw` never subtracted from it) — not the foot band.

## What would overturn this

A document that gains a refusal or loses a check on the patched bytes. Measured: none of the 37.
A `.txt` that differs: 0 of 244. A LibreOffice document that rises: none beyond the five frozen rows,
and those read identically on both byte sets.
