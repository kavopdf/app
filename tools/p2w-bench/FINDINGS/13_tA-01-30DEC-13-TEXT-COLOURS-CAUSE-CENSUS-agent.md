# `13_text_colours` — measured cause of 32/244 Google failures

Read-only. Clone of `kavopdf/app` at HEAD `4c6012f`; no build, no conversion, nothing committed.

## 1. The check's exact logic — `tools/p2w-bench/verify_google.py`

| clause | lines |
|---|---|
| tolerances | `BLACK_L = 13.0` :433, `BLACK_C = 12.0` :434, `COLOUR_DE = 6.0` :436 |
| `is_blackish()` | :513-523 |
| `colour_same()` (CIEDE2000 ≤ 6, plus a CMYK-black branch) | :526-536 |
| **loss** — every source colour must match some render colour | `s_col_set` :5730, `g_col_set` :5731, `kept_cols` :5732 |
| **gain** — no render colour the source lacks; `#000000` forgiven where the source drew a blackish colour | `gained_cols` :5733-5736, print :5737 |
| **mass** — per-colour character *share* must not move > 10 points; colours grouped by `colour_same` first (union-find :5783-5796) | `COLOUR_MASS_TOL = 0.10` :5772, `moved_cols` :5801-5804, print :5811-5814 |
| verdict | `checks["13_text_colours"] = (len(s_col_set), kept_cols, (len(s_col_set)==0 or kept_cols==len(s_col_set)) and not gained_cols and not moved_cols, reason)` :5816-5820 |

The check is **not** over-strict in construction: it compares sets (not counts), uses a ΔE-6
tolerance, forgives Automatic black, and reads a share of each side's own characters so lost
text cannot move a raw count.

**The per-document reason is not stored.** `verify_google.py` writes the reason as the 4th tuple
element (:5816-5820) and puts nothing in `DETAIL`; `DETAIL["47_margins"]` at :4942 is the only
DETAIL entry in the file. `gverify.py:1059-1075` copies `detail` into the record only when
verify_google emitted one, so `benchmarks/gverify/*.json` for these 32 carry `failed` and nothing
else. The only Google-side 13 detail preserved anywhere in the repo is
`FINDINGS/02dec-jointrevert-google/text-held-twice-shadow-text.json` (a document that no longer
fails 13). This is why the census below is rebuilt from the source colour counts in
`benchmarks/gverify-lo/*.json` plus the committed `.docx` corpus.

## 2. Store facts

* 32 of 244 `benchmarks/gverify/*.json` list `13_text_colours` in `failed`; **0 of 244**
  `benchmarks/gverify-lo/*.json` do (`benchmarks/DEFECT-CLASSES-GOOGLE.md:28`: google 32,
  libreoffice 0, fixed-in-LO-only 32).
* **32 of 32 also fail `04_chars_missing`**; **0 fail 13 alone**.
* `ATTEMPTS.json` has **no `13_text_colours` key** (168 keys, none starting `13_`). The class was
  worked under `defect-group:colour`: 6 attempts, history reverted/reverted/reverted/reverted/kept/
  reverted, `state: "skipped"`.
* Engine stamps of the 32: `dc5072e4a11656a6` ×24, `d18f7d0f42813e8d` ×5, `6766bc0114fdab3b` ×3;
  measured 27-29 Dec. Only 11 of the 32 committed `.docx` have a `word/document.xml` sha256 equal
  to the record's `docxml`, so the `.docx`-side numbers below are a read of the tree, not the
  exact measured build.
* Since `FINDINGS/26DEC-colour-next-arm-agent.md` (26 Dec, 34 documents) two have left the class:
  `323_credit_card_statement` and `text-held-twice-shadow-text` (now `18/25/47/60`).

## 3. Census of the 32 (measured in this sandbox)

Per document: source colour count (LO record), and from `tools/engine-verify/--help/<name>.docx`
the flow-text colours, the colours that exist **only inside `w:txbxContent`**, and the box's share
of the document's characters. Full table: `13_text_colours-census.csv`.

* **26 of 32** have at least one colour that exists *only* inside `w:txbxContent` —
  `#40408C` (305, 312, 318, 352, 371), `#BF0D0D` (01, 06, 09, 15), `#0D6B2E` (02, 07),
  `#0D268C` (03, 05, 08, 11, 14), `#73081A` (04), `#B91C1C` (13), `#0D6626` (344),
  `#D91414` (43), `#1F3B63 + #8A8A8A` (admit-card), `#7A1F2B` (delivery-challan),
  `#0F6B62` (property-tax), `#1A7340 #26408C #B31A1A #CC731A` (65).
* **11 of 32** carry ≥ 10 % of their characters in boxes — 15 50.0 %, magazine 47.8 %,
  policy 47.8 %, 400 47.2 %, 331 45.0 %, 69 40.2 %, 65 25.0 %, 322 22.5 %, 66 20.2 %,
  305 14.5 %, gst-invoice 10.7 %; median 4.1 %.
* **6 of 32** have no box-only colour and fail on **mass alone** (322, 400, 66, 69, gst-invoice,
  policy); the measured mass deviations recorded on 26 Dec are e.g. 322 `#000000 +28.2 /
  #666666 −28.2`, 400 `+21.8/−21.8`, 66 `+23.3/−23.3`, policy `#000000 +91.5 / #1C1C1C −84.9`.
* The near-black family (admit-card, delivery-challan, gst-invoice, magazine, policy,
  property-tax) splits one black across `#1C1C1C / #111111 / #5C5C5C` plus runs with **no
  `w:color`** (3.7-16.1 % of flow characters), which the reader paints `#000000`
  (`DocxWriter.java:8401-8406`: `if (run.color >= 0)` only; `colourOfLine()` returns −1 on a
  mixed line, `PdfToWord.java:9554-9559`).

## 4. Three failure shapes

1. **Box-only colour lost** (26 docs) — the source's stamp ink lives only in the anchored
   `wps:wsp` text box; Google's export omits that text, so the colour is absent and the loss
   clause fires. Example names: `305_vaccination_certificate`, `312_affidavit_stamp_paper`,
   `352_certificate_ornate_border` (all lose `#40408C`).
2. **Box text mass removed** (6 docs, box share 10-48 %) — nothing is recoloured; the box's
   characters are simply not in the export, so every flow colour's share of the document moves.
   Example: `policy-2col-spanning-section-heading` `#000000 +91.5 / #1C1C1C −84.9`.
3. **Whole-document loss** — `15_stamp_on_scanned_page`: source is 1 colour `#BF0D0D`, flow is
   100 % `#000000` (the 20 box characters are the only red) → loss + gain + 100-point mass move.

## 5. Judgement

**(a) a real construct defect of the PDF->docx engine** — not an over-strict or wrong check.
The render Google actually shows lacks the stamp/box text and therefore its colour; 32 of 32 of
these documents also fail `04_chars_missing` for the same text, and the same `.docx` passes 13 in
LibreOffice on 244 of 244. The check reads the right quantity and its tolerances are measured
(the floor sits in a 6.8 %-to-12.9 % gap, `verify_google.py:5765-5771`).

The honest qualification: 13 is a **second charge for one defect**. It never fails alone, and for
the 6 mass-only documents the colour shares move only because characters were dropped, not
because any text was painted the wrong colour. A fix that puts box text into the export clears 13
and 04 together; nothing that fixes colour alone can clear any of the 32.

**Can one construct change clear a subset without making any document worse? No, on the store.**
The only construct that addresses the cause (routing an anchored box to flow text,
`DocxWriter.anchorBox()` -> `flowFromBox()`) was measured four times and reverted each time:
attempt 1 on a LibreOffice loss (admit-card 46/47 -> 45/47, `59_shape_anchor`), attempt 2 on 12
LibreOffice documents worse, attempt 3 on **five Google page-count refusals** (322, 330, 400,
magazine, Prakashan), attempt 6 (page-slack-gated) also reverted — `ATTEMPTS.json`
`defect-group:colour`. The one colour-side lever that did land (rank colour marks by
across-baseline distance, `PdfToWord.java:3449-3520`, attempt 5) cleared only
`text-held-twice-shadow-text`, which is already out of the class; it moves 5 of 244 docxml and
touches none of the 32.

## 6. Cheapest measurement that would falsify this

One document, no Google upload, no build: recompute the three clauses of
`verify_google.py:5730-5820` on **`400_comic_page_speech_bubbles`** — source PDF text runs
against the committed `tools/engine-verify/--help/400_comic_page_speech_bubbles.docx`'s own flow
runs (box share 47.2 %, no box-only colour, mass-only). If the mass clause fires there with a
delta > 10 points, the "box text dropped -> mass" reading is confirmed. If it does not fire, the
cause is something the Google export does to colours that the `.docx` does not contain, and the
conclusion above is wrong. Cost: two `get_text("dict")` calls and ~30 lines.
