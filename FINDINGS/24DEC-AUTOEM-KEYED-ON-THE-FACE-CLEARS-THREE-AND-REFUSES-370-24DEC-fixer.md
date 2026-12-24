# autoEm keyed on the face clears three documents and refuses one — attempt 6 on `defect-group-big:text-position`

**24 Dec 2026 · fixer slot 07:12 IST · frozen row `defect-group-big:text-position` · attempt 6 of 10 ·
outcome `reverted` · engine before and after `f909929be1cbc03c`**

## The question attempt 5 left

`FINDINGS/24DEC-AUTOEM-120-CLEARS-THE-050-DRIFT-FAMILY-AND-COSTS-TWENTY-CLEAN-DOCS-24DEC-fixer.md`
measured the global `-Dp2w.autoEm=1.20` arm: it cleared 313_power_of_attorney, 310_court_judgment and
321_auditors_report outright and cost **20 clean documents** and 4 refusals. Its conclusion was that
1.20 is right for the face Google substitutes for one class of document and wrong for the rest, so
the constant belongs **on the face**.

## The change

`DocxWriter.java`:

* `AUTO_LINE_EM_FACE` — a `Map<String,Float>` parsed from `-Dp2w.autoEmFace="Face=em,Face2=em"`,
  with `autoEmFor(face)` falling back to `AUTO_LINE_EM` when the table has no entry;
* `spacing()` becomes a wrapper over `spacingFace(..., String face)`, and the box is
  `autoEmFor(face) * size` instead of `AUTO_LINE_EM * size`;
* all four call sites pass the paragraph's face: `flowRow` → `faceOf(first)`, `flowFromBox` →
  `faceOf(b)`, `table()` → the cell's `face`, `cellParaXml` → `cp.face`.

With no property the table is empty and the bytes are identical to HEAD — verified on three
documents (`313_power_of_attorney`, `315_gazette_notification`,
`48_form_coloured_border_coloured_values`): `word/document.xml` sha256 equal to the corpus build.

Arm: `P2W_PROPS="-Dp2w.autoEmFace=DejaVuSerif=1.20"`, whole corpus converted
(`variant-convert.py`, 73 s), **63 of 244 `.docx` moved**.

## Measured, Google (primary), all 63 moved documents

`gcheck.py --tag p2w-autoemface-24dec --suffix aemface24 --build-from /scratch/work/variant/autoemface`
(63 of 63 measured; the first batch hit the 300 s call limit after 51 and the remaining 12 were
measured in a second call).

| | count | documents |
|---|---:|---|
| **gained clean** | **3** | 310_court_judgment, 313_power_of_attorney, 321_auditors_report |
| **lost clean** | **1** | 315_gazette_notification |
| **page-count REFUSED (0 before)** | **5** | 041122-Account_Opening_Form, Account_Opening_Form_Fillable_filled, Prakashan_Print_Fidelity_Handbook, eq-matrix-05, 370_offer_letter |
| lost a check | 11 | 23_line_pitch, 59_shape_anchor, 25_invisible_text, 43_within_10pt_x, 47_margins, 60_text_column_right_edge, 17_matched_runs |
| gained a check | 5 | 322_mutual_fund_factsheet, 352_certificate_ornate_border, 371_experience_certificate, 405_sheet_music_lyrics, 600_reviewed_invoice_with_annotations, 66_two_col_footnotes_bottom, 69_two_col_legal_numbered_clauses, academic-paper-ieee-2col-abstract, gst-invoice-horizontal-rules-only, legal-lineno-table-04, magazine-2col-pullquote-spanning, policy-2col-spanning-section-heading, script-gujarati-04 |

Against attempt 5 the face is the right axis: **3 gains and 1 loss** where the global arm had 3 gains
and 20 losses.

## Why it was reverted, and the caveat that had to be measured

**5 page-count refusals where there were none is a Stage A breach on its own**, whatever the clean
count does, and 315_gazette_notification losing its check is a document getting worse. So the arm
does not land.

**Four of the five refusals are NOT the property's.** Measured: `ConvertAll` with and without
`-Dp2w.autoEmFace=DejaVuSerif=1.20` emits the **same** `word/document.xml` for
041122-Account_Opening_Form (4 031 669 bytes), Account_Opening_Form_Fillable_filled,
Prakashan_Print_Fidelity_Handbook and eq-matrix-05 — none of the four carries a DejaVuSerif run at
all. Their bytes differ between `corpus-convert.py` and `variant-convert.py` for another reason (the
conversion environment is not the same between the two tools on these documents), so those four
were in the 63-document "changed" set for a reason that is not this arm. **370_offer_letter is the
one refusal the property itself produced** (prop-changed: 20 065 → 20 076 bytes, and it is the only
one of the five with DejaVuSerif runs).

The refutation therefore rests on two measured facts, both the property's own:
* `370_offer_letter` — 1 page in HEAD, refused under the arm;
* `315_gazette_notification` — clean in HEAD, one check failed under the arm.

## What the next attempt needs

A scope that keeps `370_offer_letter` on its page: on that document the arm drops the whole
`AUTOPAGE` rewrite (20 auto paragraphs → 0 auto / 38 exact), and Google then charges
`before + its own box` on 38 paragraphs (321 tw → 549 tw at 10.5 pt) — a +314.6 pt page. The rewrite
abandons because its own page sum is taken from `AUTO_LINE_EM`; the sum has to be taken with the same
per-face constant it was written with before the scope is tried again.

## Also found this run (not this row)

Two sub-agents were deployed (both ran inside the turn, read-only):

1. **the per-face refusal mechanism** — above: the em changes the writer's own page sum, which
   re-decides the fit/shave/rewrite arms; 041122/Fillable/Prakashan/eq-matrix-05 carry no
   DejaVuSerif run, so a strict face key leaves them byte-identical, and 370 is the one that must be
   kept by fixing the model, not by a narrower face list.
2. **`defect-group:colour` (0 attempts, one of the three rows the gate reads as undecided)** —
   `13_text_colours` fails 34 documents in Google and 1 in LibreOffice because Google's importer
   does not export the text of an anchored `wps:txbx` (it rasterises the box); every colour those
   documents lose sits in a text box. Evidence in the tree:
   `FINDINGS/21DEC-GOOGLE-DOES-NOT-EXPORT-TEXTBOX-TEXT-AT-ALL-21DEC-agent.md`,
   `FINDINGS/04-chars-missing-CHECK-IS-BLIND-TO-TEXTBOXES-2110-agentB.md`. Candidate one-edit test:
   `DocxWriter.java:5943` `anchorAt(...)` → `flowParagraph(...)` for the ring text. Not built.
