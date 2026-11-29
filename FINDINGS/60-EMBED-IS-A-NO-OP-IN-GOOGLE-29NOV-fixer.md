# 60_text_column_right_edge - A NAME-MATCHED EMBED CHANGES NOTHING IN GOOGLE

**29 Nov 2026 · fixer slot 12:17 · measured on `302_radiology_report`, three arms, one upload each**

## Why this was the class to take

`60_text_column_right_edge` is the only failing check on five documents
(`302_radiology_report`, `313_power_of_attorney`, `316_contract_with_schedules`, `321_auditors_report`,
`370_offer_letter`). Five documents, one check, no other debt: if the check can be cleared here, five
documents become CLEAN, which is the largest per-attempt prize available this slot. The 28 Nov run had
left the mechanism measured and the decisive question open: *does Google honour an embedded face?* That
is a 17-second question and it was answered this slot.

## The mechanism, as the previous run left it

`DocxWriter` names the source face (`DejaVuSans`, `DejaVuSerif` on `302`) in `w:rFonts` and writes **no**
`word/fontTable.xml` and **no** `word/fonts/*.odttf`. Google has no DejaVu Sans, substitutes a face
12.7 % narrower, and every body line ends 59-70 pt short of the source's right edge against
`RIGHT_UNDERRUN = 8.0` (`verify_google.py:2714`). `53_embedded_faces` (`verify_google.py:2165-2215`)
reads only `word/document.xml` + `styles.xml`, so it constrains the *name*, not the *package*.

The hypothesis under test: embed the source face and the advances become true without changing the name,
so `60` passes and `53` still passes.

## What was built - three arms, one variable apart

Built by zip surgery on the engine's own `out/302_radiology_report.docx`, so the only difference between
arms is the variable named:

| arm | `w:rFonts` | package |
|---|---|---|
| **A** baseline | `DejaVuSans` / `DejaVuSerif` | unchanged, as the engine writes it |
| **B** rename only | `DejaVu Sans` / `DejaVu Serif` (the space form of the font's internal family) | unchanged |
| **C** embed | `DejaVu Sans` / `DejaVu Serif` | `word/fontTable.xml` + `word/fonts/font{1,2,3}.odttf` + `fontTable.xml.rels` + `document.xml.rels` relationship + `odttf` Default and `fontTable` Override in `[Content_Types].xml` + `<w:embedTrueTypeFonts/><w:saveSubsetFonts/>` in `settings.xml` |

The embedded programs are the PDF's **own** subsets, extracted with PyMuPDF `extract_font` - not
substitutes: `AAAAAA+DejaVuSans` (35,464 B), `AAAAAA+DejaVuSans-Bold` (35,128 B),
`AAAAAA+DejaVuSerif` (30,300 B). Each is ECMA-376 obfuscated (first 32 bytes XOR the GUID key in
reverse byte order) and declared as `w:embedRegular` / `w:embedBold` under a family name that matches
the font's internal family, which is the condition under which a renderer accepts the embed at all.

## The measurement

Each arm was uploaded to the verify folder, converted to a Google Doc, exported as PDF, and scored by
`verify_google.py` against the source. Every arm reproduced the stored control exactly, which is what
makes the null result trustworthy rather than a broken loop.

| arm | checks | failing | body-line right edge (mean) | max | lines |
|---|---|---|---|---|---|
| **A** baseline | 41/42 | `60_text_column_right_edge` | 400.0 pt | 572.0 pt | 34 |
| **B** rename only | 41/42 | `60_text_column_right_edge` | 400.0 pt | 572.0 pt | 34 |
| **C** embed | 41/42 | `60_text_column_right_edge` | 400.0 pt | 572.0 pt | 34 |

Source PDF: 33 lines, mean right edge 434.7 pt. Exported face in all three arms: `Verdana` / `Calibri` /
`ArialMT` - Google's substitution, unchanged by the embed.

**The three arms are the same document.** 34 lines, the same mean to 0.1 pt, the same maximum, the same
substituted faces, the same single failure. `53_embedded_faces` passes in all three, so the embed does
not buy anything at the cost of anything - it buys nothing.

## What this settles, and what it does not

**Settled.** Adding a name-matched `fontTable.xml` + obfuscated `odttf` package to the engine's own
.docx does not change Google's render of `302` by one tenth of a point. The straightforward embed is not
the fix for `60`. Nobody needs to write that engine change and re-measure it: the change was made and
measured, on the truth renderer, and it is a no-op.

**Not settled - and this is the caveat that matters.** Whether Google honours embedded faces *at all*
is still unproven, because no renderer available on the pod could confirm that arm C's package decodes:

- LibreOffice resolves `DejaVu Sans` **by name** to the face installed on this pod, so A, B and C render
  identically there too (all three: `DejaVuSans`, body mean 434.3 pt). It cannot see the embed.
- A foreign-name build (`RelayProbe1`, internal name rewritten in place, advances scaled 1.5x) fell back
  to `NotoSans` in LibreOffice - the embed was rejected, not decoded - so it proves nothing either way.

So the honest statement is: **a correctly-shaped, name-matched embed is a no-op in Google; whether a
*differently*-shaped embed (different part ordering, `w:fontKey`, non-subsetted program, or an embed
produced by Word itself) would be honoured is still open.** The next test that would settle it is one
known-good embed - a .docx that LibreOffice or Word wrote *with* font embedding - pushed through the same
three-arm loop. That artifact was not produced this slot.

## What the next run should do with this

1. **Do not implement font embedding in `DocxWriter` on the strength of the mechanism.** The engine
   change is real and the code points are known (`DocxWriter.write:751-768`, `contentTypes():7653`,
   `documentRels():7679`, `settingsXml():7720`, `faceName:7541-7596`), but its effect on Google has now
   been measured as zero for the name-matched form. Implementing it would be an unmeasurable change.
2. **If `60` is taken again, take it from the other end: which face does Google substitute, and is there
   a name whose substitution metrics match DejaVu?** `B` shows the space form alone is not a lever, and
   the 28 Nov run showed `Noto Sans` clears `60` and breaks `53`. The search space is
   *name x check-53 share*, and it is a table, not a patch - a cheap sweep over Google's own family
   names, scored on `60` and `53` together, would either find one or close the class.
3. **`302` is not the whole class.** Four other documents fail `60` and nothing else. Only the ones whose
   sources draw a DejaVu face are this defect; the rest may be a different mechanism wearing the same
   check.

## Provenance

- Arms and exports: `/scratch/work/probe/` (variants, exports, scores) - sandbox-local, not committed.
- Scores: `verify_google.py <source.pdf> <export.pdf> --docx <arm>.docx` -> 41/42, `60` FAIL, three times.
- The three probe Google Docs were trashed by exact file id after scoring; no name query was used.
- Engine `f4ce54f257d15f1c` (corpus stamp), gate fingerprint `94a1bbbf417eb7d0`.
