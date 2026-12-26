# 26 DEC — `defect-group-big:chars-missing` attempt 8/10: the hoist scoped to SINGLE-LINE boxes gains 119 Google checks, loses 13, and still adds three page-count refusals — REVERTED

**Run:** fixer, 26 Dec 14:31 UTC slot · **Row:** `defect-group-big:chars-missing` (7 → 8 attempts) ·
**Outcome: REVERTED**, engine back at `658d89848a3cca19`, corpus 244/244, `regress.py --check` PASS.

## The arm

Base: `FINDINGS/26DEC-HOIST-ARM-ATTEMPT7-RECONSTRUCTED.patch` (applies clean at HEAD) — the arm
attempt 7 measured, the one whose own finding says the next run must start from that patch.

The change (the untried narrowing named in
`FINDINGS/chartxbxhoist-01-26DEC-TXBX-HOIST-SCOPED-IS-THE-UNTRIED-ARM-FOR-CHARS-MISSING-agent.md`,
"only a single-line box"): in `DocxWriter.hoistTxbx()` return false when the box's `txbxContent`
holds more than one `<w:p>` (new helper `txbxParas(inner)`).

## Measured

Built engine `22434326fff3e90b` (7 s), corpus converted 244/244 (3.7 min). `word/document.xml`
hash against the gverify store: **32 of 244 moved** (attempt 7 moved 34 — the scope blocks 2).

Google, all 32 measured (`gcheck --tag p2w-hoist-oneline-26dec`, suffixes `ol8a26`/`ol8b26`/`ol8c26`/
`ol8d26`; 29 scored, **3 refused**):

* **119 checks GAINED across 30 documents.** `20_numbered_list_separate_column_txtpos` 36 → 42/42
  (CLEAN), `322_mutual_fund_factsheet` 35 → 45, `323_credit_card_statement` 36 → 45,
  `311_fir_police_form` 42 → 45, `69_two_col_legal_numbered_clauses` 31 → 36, `65_two_col` 34 → 37.
* **13 checks LOST across 8 documents**: `60_page_border` 39 → 38, `eq-matrix-05` 31 → 30,
  `66_two_col_footnotes_bottom` (−23_line_pitch), `69_two_col_legal_numbered_clauses`
  (−23_line_pitch −26_text_overlap), `policy-2col-spanning-section-heading` (−23_line_pitch
  −26_text_overlap −47_margins), `gst-invoice-horizontal-rules-only` (−26_text_overlap),
  `legal-lineno-table-04` (−28_clipped_at_edge −59_shape_anchor), `322_mutual_fund_factsheet`
  (−26_text_overlap).
* **THREE PAGE-COUNT REFUSALS**: `330_cad_drawing_sheet` 2 pages for 1,
  `Prakashan_Print_Fidelity_Handbook` 11 for 10, `magazine-2col-pullquote-spanning` 1 page refused.

Google clean 28 → 28, refused 0 → 3. **REVERTED.**

## What it proved

**The single-line scope is not the discriminator for the refusal.** All three refusers refuse with
the hoist as a whole, multi-line box or not: the scope blocked 2 of 34 documents and none of the
three refusers. Attempt 7's own correction already said the page-slack guard is inert on those two
documents; this closes the other named narrowing. The refusal is a property of the hoisted page,
not of the box's paragraph count.

The losses also do not separate: 30 documents gained, 8 lost, and the losers are not the multi-line
population either.

## State left in the tree

`DocxWriter.java` at HEAD, engine `658d89848a3cca19` rebuilt, corpus 244/244 reconverted,
`benchmarks/gverify` and `benchmarks/gverify-lo` restored from git, `regress.py --check` PASS,
`gverify.py --report` google 28 / libreoffice 75 / refused 0 of 244 both gates,
`snapshot.py` 68 frozen / **8 still open**.
