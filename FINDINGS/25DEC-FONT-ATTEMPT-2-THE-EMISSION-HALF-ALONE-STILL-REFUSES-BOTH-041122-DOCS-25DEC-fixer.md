# 25 Dec — `defect-group-big:font` attempt 2/10: the emission half ALONE (hunk 1 removed) still refuses both 041122 documents and costs script-tamil-01 a Google check

25 Dec 2026, fixer, Stage B (refusals 0/0, gate snapshot 13 open). Frozen row
`defect-group-big:font`, attempt 2 of 10.

## What attempt 1 left

`FINDINGS/23DEC-THE-CHEAPEST-LANDABLE-FONT-PATCH-REFUSES-TWO-DOCUMENTS-MEASURED-23DEC-fixer.md`
applied the whole `22DEC-041122-THE-TEXT-IS-WRITTEN-AT-1PT-BECAUSE-Tf-IS-NOT-THE-SIZE` patch:
`drawnPt()` at the emission sites **plus** hunk 1, `if (g.size > 0f && g.sizePt >= 2f * g.size)
g.size = g.sizePt;` in the glyph field. Both documents went page-count refused (Google 12 pages
against the source's 9) and the arm was reverted. Its closing sentence named this attempt:

> the next attempt on this row should measure the *emission* half alone with hunk 1 removed, on the
> same two documents — that is a different arm, and this finding does not claim its result.

## The change (engine `c8be7a105a081850`)

The same patch applied at HEAD with hunk 1 deleted — `drawnPt()` and its three emission sites in
`runsOf` / `textOf` only (`PdfToWord.java`, 44 added lines). Built (8 s), corpus converted 244/244
(3.5 min).

`word/document.xml` against `benchmarks/DOCX-HASHES.json`: **7 of 244 moved**, 237 byte-identical —

    ​041122-Account_Opening_Form, Account_Opening_Form_Fillable_filled, 40_devanagari_shaping_font,
    script-bengali-02, script-devanagari-heavy-08, script-malayalam-06, script-tamil-01

The five script documents move because `sizePt` is PDFBox's whole-point rounding and crosses the
2x gate on them too — attempt 1 never measured them.

## Measured

**Google (primary)** — `gcheck.py --tag p2w-fontemit-25dec --suffix femit25a`, 7 of 7 scored:

| document | HEAD | this arm |
|:--|:--|:--|
| `041122-Account_Opening_Form` | 26/47 | **27/47** (+`42_justification_edges`) |
| `Account_Opening_Form_Fillable_filled` | 24/47 | **25/47** (+`42_justification_edges`) |
| `script-tamil-01` | 40/47 | **39/47** — LOST `25_invisible_text` |
| `40_devanagari_shaping_font` | 43/47 | 43/47 |
| `script-bengali-02` | 36/42 | 36/42 |
| `script-devanagari-heavy-08` | 40/47 | 40/47 |
| `script-malayalam-06` | 37/42 | 37/42 |

0 refused in Google.

**LibreOffice** — `gverify.py --lo` on all 7:

| document | HEAD | this arm |
|:--|:--|:--|
| `041122-Account_Opening_Form` | 29/47 | **page_count_refused** — 11 pages, source 9 |
| `Account_Opening_Form_Fillable_filled` | 28/47 | **page_count_refused** — 12 pages, source 9 |
| `40_devanagari_shaping_font` | 42/47 | 41/47 |
| `script-bengali-02` | 40/42 | 39/42 |
| `script-devanagari-heavy-08` | 44/47 | 44/47 |
| `script-malayalam-06` | 39/42 | 39/42 |
| `script-tamil-01` | 39/47 | 39/47 |

**LibreOffice refusals 0 → 2**, which Stage A forbids outright.

## Decision — NOT LANDED, reverted

The emission half alone is **not** a different outcome: the text is drawn at 6 pt inside line boxes
still built for 1 pt, and the page overflows on both documents in LibreOffice (11 and 12 pages
against 9). Attempt 1's refutation was a property of the whole patch, not of hunk 1.

Reverted: `PdfToWord.java`, both stores restored from HEAD, engine rebuilt at `108b18688a15b3fc`,
corpus reconverted 244/244, `regress.py --check` PASS, `regress-txt-gate.sh` PASS.

## What this proves for the next run on this row

* The `sizePt`/`size` split is real (the 041122 pair IS written at `w:sz="2"`), but **no dose of it
  that fixes the emission is page-count safe**: the line boxes must be fixed with it (hunk 1), and
  with hunk 1 the document is 12 pages in Google; without hunk 1 it is 11/12 in LibreOffice.
* Both halves of the gate agree the arm is worse. The remaining attempts on this row should not
  re-propose the `sizePt` emission: it needs a line-box repair the corpus does not have a lever for
  today (the line-box work is `defect-group-big:text-position`, now SKIPPED at 10/10).
* Attempt 2 also showed the arm is **not** confined to two documents: the 2x gate fires on five
  script documents, one of which (`script-tamil-01`) loses a Google check.
