# The Indic .txt word split is a TxtWriter line break, not a `toLines` segment cut

**04 Dec 2026, fixer slot.** Engine `6a6b1c4d50da1e4a`. No engine change landed; one candidate
change was built, measured and **refuted**, and the tree is reverted to clean.

## What the defect looks like

`script-tamil-01.txt`, first body lines:

```
        பள்
           ளி விழா அறிக்கை
```

The source page draws `பள்ளி விழா அறிக்கை` as ONE span on ONE line at x=51.1. The .txt breaks it
inside the word, between the virama `்` and the next `ள`, and indents the second fragment.

## The population, measured independently of the engine

Census over all 244 corpus PDFs with PyMuPDF: a **zero-advance mark placed ahead of its successor**
(`bbox` width <= 0.001 pt and the next glyph's origin x at least 0.01 pt behind it).

**13 documents.** Sorted by count of such pairs:

| document | pairs / zero-advance marks |
|---|---:|
| script-telugu-03 | 111 / 343 |
| script-tamil-01 | 68 / 168 |
| script-devanagari-heavy-08 | 59 / 332 |
| 76_devanagari_table | 50 / 181 |
| script-kannada-05 | 50 / 338 |
| 40_devanagari_shaping_font | 39 / 176 |
| Prakashan_Print_Fidelity_Handbook | 34 / 243 |
| script-mixed-indian-07 | 29 / 128 |
| script-bengali-02 | 26 / 216 |
| script-gujarati-04 | 26 / 96 |
| 78_mixed_english_devanagari_line | 25 / 113 |
| script-malayalam-06 | 20 / 254 |
| 77_arabic_rtl_document | 12 / 12 |

**8 of the 16 failing .txt documents are in this list** (all seven `script-*` plus
`Prakashan_Print_Fidelity_Handbook`). The other 8 txt failures (the `eq-*` family, the two
`Account_Opening_Form`s, `legal-pleading-us-02`) do not carry it and are a different construct.
The step is sub-0.2 pt on every pair - a rounding artefact of the source's own glyph placement, not
a structural break. On `script-tamil-01`, **34 of the document's 46 missing word-kinds contain a
zero-advance mark**; 12 do not.

## The candidate that was refuted

`toLines` measures the gap to the next glyph from `prev.x + prev.width`. PDFBox reports a
zero-advance mark at the position where the mark's INK sits, not where the pen had reached - on
`script-tamil-01` the virama of `பள்ளி` comes back at x=68.59 with width 0 while the pen had
reached 74.86. Instrumented (`-Dp2w.cutdbg`, since removed), the cut fires exactly there:

```
CUT prev=[்] next=[ள] gap=6.193001 wideGap=true overlap=false prevW=0.0 prevSize=11.0 gx=74.783 px=68.590
CUT prev=[ன] next=[்] gap=-7.106003 wideGap=false overlap=true prevW=14.707 prevSize=11.0 gx=76.401 px=68.8
```

6.19 pt clears `outlier = max(6, median*0.85)`; -7.11 pt clears the overlap test. The same rule is
already stated one function over, in the word-boundary test: *"A glyph with no advance of its own is
not a word boundary"* - it is applied to the space and never to the line cut.

**So the change was written**: keep an `anchor` = the last glyph that actually advances the pen,
measure `gapPts` from the anchor, and never cut AT a zero-advance glyph. Six sites, bounded to the
`toLines` segment loop.

**Measured, before and after, same instrument:**

| script-tamil-01 | before | after |
|---|---:|---:|
| t01_word_accuracy | 60.5 | **59.7** |
| t07_symbol_counts | 756 | 756 |

**REFUTED.** It moved nothing useful and made one fragment differently wrong
(`செ ்ன` became `சென ்`). The patch is reverted; `git status app/` is clean.

## What the refutation proves, and what it leaves

The `toLines` segment cut is **not** what writes the two lines. `TxtWriter` consumes a `Para` whose
runs carry `\n` and a parallel `lineY`; the two fragments arrive as two model lines with two
different x, and the second one's indent tracks `ள`'s x (74.78), so the break is downstream of
`toLines` - in whatever splits a Para's line into several, or in TxtWriter's own column split
(`TxtWriter.java:255-263`, `:304` - "the whole left column in model order, then the whole right
column").

**The next run starts here**, and it has a cheap, decisive first step: dump the `PdfToWord.Result`
for `script-tamil-01` (a 15-line probe over `Para.runs` / `Para.lineY`) and read whether the two
fragments are one Para with two `lineY` entries or two Paras. That single answer names the file.
Do not re-probe `toLines` - it is measured out.

## Second finding, from the same slot

`18_displacement`'s standing lead - the bounded `cellBaseY - rowTopPagePt` correction on the
single-paragraph cell path - **is already in the tree**. `DocxWriter.java:6952-6988` places the
single-paragraph cell from `cellBaseY - rowTopPagePt`, bounded by `wantPt >= LINE_BASE * cellSz`;
the lead's premise (that this path "does not use them") describes `DocxWriter.java:7103-7113` as the
only user, which is stale. Its `!cellPlaced` variant is refused three times over
(`18-CELLBOX-BASELINE-SHIFT-IS-STRUCTURAL-AND-CELLPLACED-REFUTED-03DEC-fixer.md:24-45`,
`18-DISPLACEMENT-GAP-ABOVE-...-04DEC-fixer.md:83-89`, `18_displacement-ROW-FILL-...-04DEC-fixer.md:58-71`).
Three independent measurements put the engine's own cell baseline within 0.1 pt of the page on
1655 of 1753 cells. **Do not spend a slot on it.**

## Third finding

The three worst `share5` regressions are one commit, `8fb4f503` (`ROW_RUNG_UNDER_TW = 10`), and
`table-with-no-header-row` - the worst at 0.61 -> 46.58 - is **47/47 in Google on this engine**
(`gverify/table-with-no-header-row.json`, 04 Dec 05:57). `pending.py` already files it as
`regression-proxy`. Reverting the rung to restore share5 would trade a Google-clean document for a
LibreOffice number. The row is closed by measurement, not work.
