# The 61 `04_chars_missing` failures — characterisation

Store: `benchmarks/gverify/*.json` (61 of 244 fail `04_chars_missing`).
`.docx` used: built from HEAD (engine `2adf93eb9e144e04`) with `build-engine.sh` + `ConvertAll`
(`/scratch/work/out`); `word/document.xml` sha256 matches the store's `docxml` on 23 of the 61
(store engine is mostly `dc5072e4a11656a6` — see DEFECT-CLASSES-GOOGLE.md:11).
Source PDFs: `tools/p2w-bench/corpus-fetch.sh` (244/244).
`dup_chars`: `verify_txt.glyph_truth()` per source PDF.

## Split of the 61 (measured)

| class | docs | chars |
|---|---:|---:|
| .docx carries every source character (deficit 0) → loss is in Google's export | 49 | 0 |
| .docx short, and the shortfall is exactly `dup_chars` (source overprint) | 5 | 97 |
| .docx short, source overprint that `dup_chars` does NOT count | 1 | 19 |
| .docx short, source text-layer encoding/substitution (writer is correct) | 5 | 388 |
| .docx short, genuine writer loss | 1 | 28 |

Per-document table: `04_chars_missing_61_classification.csv`.

## 1. Fully explained by source-side `dup_chars` — 5 documents

`script-kannada-05` (39), `script-devanagari-heavy-08` (38), `script-telugu-03` (10),
`script-gujarati-04` (9), `script-tamil-01` (1).

For each, `Counter(norm(source)) - Counter(dup_chars) - Counter(norm(.docx))` is empty, and the
deficit multiset is a sub-multiset of `dup_chars`. `04` does not subtract `dup_chars`
(verify_google.py:5427) while `t01_word_accuracy` does (verify_txt.py:2872).

Caveat: the Google-side missing multiset is not in the store, so "fully explained in Google" is
measured for `script-kannada-05` only (deficit {'ಾ':37,'ೀ':1,'ಿ':1} = 39 = the .docx deficit and
a subset of its `dup_chars`).

## 2. The 49 with a zero .docx deficit — Google's renderer

- 48 of 49 carry text inside `<w:txbxContent>` (52 of the 61 do). Google rasterises the drawing
  and exports no text for it (DocxWriter.java:767; FINDINGS/21DEC-GOOGLE-DOES-NOT-EXPORT-TEXTBOX-TEXT-AT-ALL-21DEC-agent.md;
  FINDINGS/04chars-FINDINGS-03DEC-agent.md bucket A).
- 47 of 49 PASS `04` in the LibreOffice render of the same engine
  (`benchmarks/gverify-lo`, all 61 stamped `2adf93eb9e144e04`): 51 of 61 pass in LO, 10 fail in
  both — matches DEFECT-CLASSES-GOOGLE.md:25 (fixed-in-LO-only 51, libreoffice 10).
- 1 (`script-mixed-indian-07`, 766 source chars, no text box, `dup_chars` 3) has no corpus-side
  explanation; it is a font-fallback test page.

## 3. The 12 with a non-zero .docx deficit

- `dup_chars` overprint: the 5 above.
- `38_faux_bold_italic_synthesised` (19): the line "PROJECT REPORT — CIVIL" is drawn twice at the
  identical bbox (dx=dy=0.00) but in two spans; the `dup_chars` rule requires the same span id
  (verify_txt.py:1852-1858), so it counts 0.
- Source text-layer encoding (writer writes the correct characters):
  `041122-Account_Opening_Form` (142) and `Account_Opening_Form_Fillable_filled` (146) — the
  source maps ligature glyphs to ĥ/ħ/ģ (fi 89, ffi+ffl 25, ff 13), the .docx has "office"/"Fill up";
  `Prakashan_Print_Fidelity_Handbook` (64) — source Indic text layer is mis-encoded;
  `eq-integral-04` (10: z 7, x 2, p 1) and `eq-mixed-06` (6: x 1, p 3, z 1, ς 1) — CMEX ToUnicode
  lies, the writer emits ∫ ∑ √.
- `eq-inline-01` (28): genuine writer loss — "which", "m/k", "so a stiffer", " + 2" and the `fi`
  ligature ("satis es") are absent from the .docx.

## 4. One fix away from clean — no

0 of the 61 fail `04_chars_missing` alone. The fewest failures among the 61 is 3 (7 documents).
The 5 `dup_chars` documents fail 6-10 checks each. Subtracting `dup_chars` in `04` clears no
document outright.
