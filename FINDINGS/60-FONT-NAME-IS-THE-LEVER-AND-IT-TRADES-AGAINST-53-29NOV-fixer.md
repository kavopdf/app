# `60_text_column_right_edge` is decided by the FONT NAME, and the only name that clears it breaks `53_embedded_faces`

**29 Nov 2026, fixer slot 11:00 IST.** Engine `f4ce54f257d15f1c` (unpatched HEAD), document
`302_radiology_report`. Three Google renders of the **same document body**, differing only in the family
named in `word/document.xml` — no engine change, no re-conversion, `probe-docx.sh` each time (17 s).

## The measurement

| family named in the .docx | Google | `60_text_column_right_edge` | `53_embedded_faces` | body right-edge error, text-matched |
|---|---|---|---|---|
| `DejaVuSans` (what the engine writes) | 41/42 | **FAIL** | pass | **−59.3 to −70.0 pt** (5 lines) |
| `Noto Sans` | 41/42 | **pass** | **FAIL** | **−24.4 to −32.2 pt** (6 lines) |
| `Verdana` | **39/42** | FAIL | FAIL | worse, and a third check joins |

Left edges are **−0.2 pt on all 33 lines in all three renders** — the left column is not the problem and
never was. 22 of 33 lines are ≥3 pt out on the right in the engine's own output, and the offenders are
prose lines whose *words* match the source line exactly, which is what makes them a metric question: the
wrapping is already identical, so only the glyph advances can differ.

The source PDF draws its body in **`AAAAAA+DejaVuSans`, embedded TrueType** (`get_fonts(full=True)`).
Google Docs does not have DejaVu Sans, so it substitutes a narrower face — that substitution, and nothing
else, is the 13 % shortfall.

## The trade-off, stated as numbers

`60` asks *does the ink stop in the right place*. `53` asks *did the .docx declare the faces the source
embeds* (`verify_google.py:2165-2212`, a per-reader-family character share against `SHARE_FLOOR`).
Renaming to a face Google has satisfies `60` and loses 100 % of the `dejavu` bucket's characters, so `53`
fails. Neither check is wrong; they are asking about different things and only one name can be written.

**Noto Sans halves the error and still is not a match** (−28 pt residual on a ~500 pt line ≈ 5 %). Verdana
is worse than doing nothing. So there is no name in Google's default set that reproduces DejaVu Sans'
advances on this document — the mapping table hypothesis is dead, measured, in three renders.

## What is left, and it is one experiment

**Embed the face.** A .docx can carry its fonts (`word/fontTable.xml` + `word/fonts/*.odttf`, the file
obfuscated by XOR-ing its first 32 bytes with the `w:fontKey` GUID), and the engine writes **no
`word/fontTable.xml` and no embedded font at all** — this document's package is 8 parts and none of them
is a font. If Google honours an embedded face on import, both checks pass at once: the name is the
source's name (`53`) and the advances are the source's advances (`60`).

The experiment, and it needs no engine change: take `/scratch/work/p2w/out/302_radiology_report.docx`,
extract `DejaVuSans` with `PyMuPDF page.extract_font()` from the corpus PDF, obfuscate it, add
`fontTable.xml` + the two `r:id` relationships + the `odttf` content-type, keep the `DejaVuSans` name, and
probe. **Pass condition: 42/42.** If Google ignores the embedded face the render is byte-similar to the
first row above and the lead is dead — which is also worth knowing, because then the corpus's
DejaVu-drawn documents cannot reach 99 % by any naming change and the honest answer is a per-document
substitution chosen by measured advance width.

## How many documents this could be worth

`60_text_column_right_edge` is worth **17.1 clean documents** by `classpick.py --leverage`; 5 documents in
the store fail it and nothing else (`302_radiology_report`, `313_power_of_attorney`,
`316_contract_with_schedules`, `321_auditors_report`, `370_offer_letter`). Before this run, four FINDINGS
files had refuted tab stops and justification on this check. The family is now named: check which of the
5 are drawn in DejaVu in the source (`get_fonts` on the corpus PDF) before spending a slot on any of them.
