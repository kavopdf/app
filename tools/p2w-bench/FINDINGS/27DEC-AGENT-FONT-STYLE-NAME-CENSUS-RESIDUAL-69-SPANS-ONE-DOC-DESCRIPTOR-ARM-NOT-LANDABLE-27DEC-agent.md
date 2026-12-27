# Font-style census — source span flags vs the engine's face-name test

**Run:** 27 Dec 2026 · read-only · 244 corpus PDFs · PyMuPDF 2.3 (MuPDF 1.28.7) · engine source at `PdfToWord.java:2348-2378`

## Headline numbers

| quantity | value |
|---|---|
| documents in corpus | **244** |
| text spans measured (PyMuPDF `get_text("dict")`, text blocks only) | **25,288** |
| spans the SOURCE flags bold (`flags & 16`) | 3,437 |
| spans the SOURCE flags italic (`flags & 2`) | 549 |
| **spans where the name test disagrees with the source** | **69 (0.27 %)** |
| — of which the source says bold, the name test says plain | 69 |
| — of which the source says italic, the name test says plain | 0 |
| — of which the name test claims a style the source does not | **0** |
| **documents with at least one disagreeing span** | **1 of 244 (0.41 %)** |
| **documents that would gain at least one bold run** | **1** |
| **documents that would gain at least one italic run** | **0** |
| distinct faces involved | **1** (`Noto-Nastaliq-Urdu`) |
| spans moved if the descriptor bits replace the name test | **1,320 (5.2 %) in 86 documents (35.2 %)** |

The Computer Modern codes added this run are **exactly right and should be kept**: they agree with the
source on all 380 italic spans they cover (296 CMMI10 + 38 CMMI8 + 32 CMSY10 + 14 CMSY8) in the six
`eq-*` documents, with 0 disagreements and 0 over-claims. That matches the figure recorded in the
engine comment at `PdfToWord.java:2358-2363` span for span.

---

## Method

1. **Corpus.** The 244 PDFs were fetched with the repo's own `tools/p2w-bench/corpus-fetch.sh`
   (the five `corpus-v1` release zips plus `benchmarks/corpus-extra` and `benchmarks/realworld`).
   The fetch script's own check reported `corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing`.
2. **Source style.** Every span of every page: `bold_src = bool(flags & 16)`,
   `italic_src = bool(flags & 2)` — the same convention the Google checker uses at
   `tools/p2w-bench/verify_google.py:327-328`.
3. **Engine test.** `PdfToWord.java:2348-2350` (lowercased face name contains
   bold/black/heavy/semibold/demi, or italic/oblique) plus the Computer Modern name codes at
   `PdfToWord.java:2365-2367` (cmmi/cmti/cmsl/cmsy → italic, cmbx → bold), applied to the name
   with the subset prefix stripped the same way the engine strips it (`lastIndexOf('+') <= 7`).
4. **Full face name.** PyMuPDF's `get_text("dict")` **truncates the span font name at 24 characters**
   (the repo already records this at `verify_google.py:5662`). Every span name was therefore mapped
   back to the page's full BaseFont name from `page.get_fonts(full=True)` before the test, because
   PDFBox's `PDFont.getName()` is not truncated. See the trap note below.
5. **Family.** Subset prefix stripped, split on `-` `_` `,` space, trailing style tokens
   (Bold / Italic / Oblique / Black / Heavy / Semibold / Demi / Regular / Medium / Light / BoldItalic …)
   dropped, remaining words joined — so `LiberationSans-Bold` and `Liberation Sans Bold` are one
   family. 54 families.
6. **Descriptor arm.** `FontDescriptor /Flags` read per font xref (through `DescendantFonts` for
   Type0), tested with the same bits the engine reads: `1 << 6` italic, `1 << 18` ForceBold
   (`PdfToWord.java:2377-2378`).

---

## Table 1 — the 15 largest families, by span count

| # | family | spans | share | src bold | src italic | name-test bold disagree | name-test italic disagree | descriptor-arm disagree |
|---|---|---|---|---|---|---|---|---|
| 1 | Liberation Sans | 6,775 | 26.8 % | 1,369 | 45 | 0 | 0 | 314 |
| 2 | DejaVu Sans | 5,370 | 21.2 % | 839 | 0 | 0 | 0 | 5 |
| 3 | Liberation Serif | 4,044 | 16.0 % | 398 | 103 | 0 | 0 | 294 |
| 4 | Effra | 2,902 | 11.5 % | 50 | 0 | 0 | 0 | 28 |
| 5 | Helvetica | 1,270 | 5.0 % | 421 | 5 | 0 | 0 | 0 |
| 6 | F34 | 1,112 | 4.4 % | 0 | 0 | 0 | 0 | 0 |
| 7 | Noto Serif | 656 | 2.6 % | 111 | 1 | 0 | 0 | 111 |
| 8 | DejaVu Serif | 496 | 2.0 % | 45 | 15 | 0 | 0 | 3 |
| 9 | Noto Sans | 321 | 1.3 % | 104 | 0 | 0 | 0 | 104 |
| 10 | CMMI10 | 296 | 1.2 % | 0 | 296 | 0 | 0 | 296 |
| 11 | DejaVu Sans Mono | 228 | 0.9 % | 0 | 0 | 0 | 0 | 0 |
| 12 | CMR10 | 220 | 0.9 % | 0 | 0 | 0 | 0 | 0 |
| 13 | Times Roman | 190 | 0.8 % | 0 | 0 | 0 | 0 | 0 |
| 14 | Noto Sans Devanagari | 183 | 0.7 % | 3 | 0 | 0 | 0 | 3 |
| 15 | Courier | 174 | 0.7 % | 1 | 0 | 0 | 0 | 0 |

**Every one of the top 15 families has zero name-test disagreements.** The single family that
disagrees is far below the cut:

| # | family | face | spans | src bold | name-test disagree | descriptor-arm disagree |
|---|---|---|---|---|---|---|
| 21 | Noto Nastaliq Urdu | `Noto-Nastaliq-Urdu` | 69 | 69 | **69 (all bold)** | 69 |

69 of the 69 spans in that face are flagged bold by the source; the face name carries no bold
token, so the name test writes all 69 plain. Its descriptor is `Flags = 4` (Symbolic) — no
ForceBold bit either, so **the descriptor arm would not fix this case at all**.

### Trap: PyMuPDF truncation inflates the count to 3 documents / 71 spans

If the span name is taken as PyMuPDF prints it, two extra disagreements appear:
`'Liberation Serif Bold It'` (24 chars, really `Liberation Serif Bold Italic`, 1 span in
`32_serif_nondefault_body`) and `'LiberationSerif-BoldItal'` (24 chars, really
`LiberationSerif-BoldItalic`, 1 span in `magazine-2col-pullquote-spanning`). Both contain "italic"
in the full name, which is what PDFBox sees, so neither is a real engine miss. **The engine
disagrees with the source on 1 document and 69 spans, not 3 and 71.**

---

## Table 2 — by document

| document | spans | disagreeing spans | would gain bold | would gain italic |
|---|---|---|---|---|
| Prakashan_Print_Fidelity_Handbook | 1,116 | 69 | 69 | 0 |
| *the other 243 documents* | 24,172 | 0 | 0 | 0 |

**Documents that would gain at least one italic or bold run: 1 of 244** (and it gains bold only).
No document anywhere in the corpus has the engine claiming a style the source does not state, so the
change is one-directional: adding weight to 69 spans, never removing any.

What the 69 spans are, in the one document: the 69 `Noto-Nastaliq-Urdu` spans of the handbook —
the Urdu pull-quote and its punctuation marks, which the page declares bold and the face name does
not say so.

---

## Table 3 — would a descriptor-driven test be landable?

Reading `Glyph.italicDesc` / `Glyph.boldDesc` (`PdfToWord.java:2372-2380`, flags `1 << 6` and
`1 << 18`) as the style test instead of the name test:

| measure | name test (today) | descriptor bits |
|---|---|---|
| spans that disagree with the source | 69 (0.27 %) | **1,320 (5.2 %)** |
| documents that would change | 1 (0.41 %) | **86 (35.2 %)** |
| spans the source says styled and the test misses | 69 | 891 bold + 430 italic (1,320) |
| spans the test claims and the source does not | 0 | 0 |
| spans with no descriptor to read (fall back to the name) | — | 3,362 spans in 33 documents |
| of the 69 known disagreements, fixed | — | **0** |
| Computer Modern italic spans lost again | — | **380 in 6 documents** |

The descriptor bits in this corpus are almost always silent: 2,084 spans have ForceBold set against
3,437 the source flags bold, and 114 have the italic bit against 549 the source flags italic. Typical
cases: `Liberation Serif Bold Italic` carries `Flags = 32` (nonsymbolic only), `Noto-Serif-Bold` and
`Noto-Sans-Bold` carry `Flags = 6` / `4`, and every Computer Modern face carries `Flags = 4`. So a
descriptor-led test **loses bold on 891 spans and italic on 430**, across 86 documents, including the
380 CM italic spans the name codes just won — and it does not repair the one face the name test
misses.

Used the way the table model already uses it — an OR, `g.boldDesc || g.bold`
(`PdfToWord.java:9290, 9302`) — the descriptor bits change **nothing**: no span in the corpus has a
descriptor bit set that the source does not also flag. So the descriptor is either a no-op (OR) or a
regression (replacement). **Neither is landable as a next arm.**

---

## Table 4 — what the Google checks say today

From `benchmarks/gverify/*.json` (244 records, one per document):

| check | documents failing, all 244 | of the 1 name-test document | of the 86 descriptor-arm documents |
|---|---|---|---|
| `34c_span_weight_match` | **1** (`305_vaccination_certificate`) | 0 | 0 |
| `34a_span_size_match` | 2 (`Account_Opening_Form_Fillable_filled`, `041122-Account_Opening_Form`) | 0 | 2 |
| `10_font_sizes` | 9 | **1** (Prakashan) | 5 |
| `17_matched_runs` | 55 | **1** (Prakashan) | 26 |

- `34c_span_weight_match` currently fails on **one** document, `305_vaccination_certificate`, which
  is *not* the document this census disagrees on (its fonts are `DejaVuSans-Bold` / `DejaVuSans`,
  where the name test and the source agree). The six `eq-*` documents that used to fail 34c now pass
  it, which is the CM code change working.
- On `Prakashan_Print_Fidelity_Handbook` the record is **29 of 47 checks passed**, failing
  `04_chars_missing, 05_chars_extra, 10_font_sizes, 17_matched_runs, 18_displacement,
  25_invisible_text, 26_text_overlap, 32_stroke_lines, 37_super_subscript, 38_list_markers,
  43_within_10pt_x, 44_header_footer, 45_char_accuracy, 47_margins, 52_outline, 53_embedded_faces,
  59_shape_anchor, 60_text_column_right_edge`. Of the four checks named in the brief, it fails
  `10_font_sizes` and `17_matched_runs` and passes 34a and 34c.
- So the ceiling on the win is **two checks on one document** (10_font_sizes and 17_matched_runs on
  Prakashan) — and even that is a ceiling, not a forecast: 69 spans is 2.0 % of the corpus's 3,437
  bold spans, and the same document fails 16 other checks that a style fix cannot touch. Note also
  that 34c passes on Prakashan today, so the 69 unstyled spans are not currently being counted
  against it.

---

## Verdict

The engine's face-name test (with this run's Computer Modern codes) already agrees with the source's
own style statement on 25,219 of 25,288 spans — 99.73 % — and the entire residual disagreement is
**69 spans in a single document, all bold, all one face (`Noto-Nastaliq-Urdu`) in
`Prakashan_Print_Fidelity_Handbook`**, with no italic miss and no over-claim anywhere in the corpus;
the CM codes are fully correct on all 380 spans they cover and should be kept. The remaining gap has
no name-shaped fix and no descriptor-shaped fix either: the descriptor bits (`1 << 6` / `1 << 18`)
are silent on exactly this font (`Flags = 4`), and used as a replacement they would move **1,320
spans across 86 documents — 35 % of the corpus — all in the direction of losing style the name test
already gets right, including the 380 Computer Modern italic spans just won**, so a
descriptor-driven style test is **not landable as a next arm**; used as an OR, the way `boldOf`/
`italicOf` already use it, it changes zero spans and is therefore not an arm at all. What is left is
a 69-span, 1-document, bold-only residual whose realistic prize is at most two Google checks
(`10_font_sizes`, `17_matched_runs`) on Prakashan, against a document that fails 16 other checks —
worth a targeted face-name rule only if it is free, and not worth any change that risks the other
243 documents.

---

### Sources and reproducibility

- Corpus: 244 PDFs at `/scratch/work/p2w/corpus`, fetched by `tools/p2w-bench/corpus-fetch.sh`
  from the `corpus-v1` release assets (fetch reported `244 PDFs, 244 scored, 0 missing`).
- Engine: `/scratch/work/CS/app/src/main/java/com/kavopdf/app/engine/PdfToWord.java` — name test
  2348-2350, CM codes 2365-2367, descriptor read 2372-2380, descriptor consumers 9290 / 9302.
- Google records: `/scratch/work/CS/benchmarks/gverify/*.json` (244 files; `name`, `passed`,
  `total`, `failed`).
- Census scripts (working copies, not deliverables): `/scratch/work/census2.py`, results in
  `/scratch/work/census2.json`.
- Nothing under `/scratch/work/CS` was modified; nothing was built; nothing was uploaded.
