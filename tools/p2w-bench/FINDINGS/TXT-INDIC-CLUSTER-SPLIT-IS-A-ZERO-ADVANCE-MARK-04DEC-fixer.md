<!-- REFUTED - DO NOT RETRY THIS. Verified 05 Dec 2026 by reading the sibling finding.
     A first version of this patch measured 60.5 -> 59.7 and was reverted as a refutation.
     See: FINDINGS/TXT-INDIC-CLUSTER-SPLIT-IS-A-TXTLINE-NOT-A-TOLINES-CUT-04DEC-fixer.md
     This file stays for the record. The measurement above is why the work below is not to be redone. -->

# The Indic .txt word split is a zero-advance mark measured from its ink, not from the pen

**04 Dec 2026, fixer slot.** Engine `6a6b1c4d50da1e4a`. The patch is **written, measured and
saved** at `FINDINGS/TXT-INDIC-CLUSTER-SPLIT-04DEC-fixer.patch`. It is **not landed**: it changes the
`.docx` as well as the `.txt`, and this slot could not finish the corpus rescore that lands it.

## What the defect looks like

`script-tamil-01.txt`, before:

```
        பள்
           ளி விழா அறிக்கை
```

The source page draws `பள்ளி விழா அறிக்கை` as ONE span on ONE line at x=51.1. The `.txt` breaks it
inside the word, between the virama and the next consonant, and indents the second fragment.

## The population, censused without the engine

PyMuPDF over all 244 corpus PDFs: a **zero-advance mark placed ahead of its successor** (bbox width
<= 0.001 pt, next glyph's origin at least 0.01 pt behind it).

**13 documents.** script-telugu-03 (111 pairs), script-tamil-01 (68), script-devanagari-heavy-08
(59), 76_devanagari_table (50), script-kannada-05 (50), 40_devanagari_shaping_font (39),
Prakashan_Print_Fidelity_Handbook (34), script-mixed-indian-07 (29), script-bengali-02 (26),
script-gujarati-04 (26), 78_mixed_english_devanagari_line (25), script-malayalam-06 (20),
77_arabic_rtl_document (12).

**8 of the 16 failing `.txt` documents are in that list** - all seven `script-*` plus
`Prakashan_Print_Fidelity_Handbook`. On `script-tamil-01`, **34 of the document's 46 missing
word-kinds contain a zero-advance mark**. The other 8 `.txt` failures (the `eq-*` family, the two
`Account_Opening_Form`s, `legal-pleading-us-02`) do not carry it and are a different construct.

## The mechanism, instrumented

PDFBox reports a zero-advance mark at the position of the mark's **INK**, not where the pen had
reached. On `script-tamil-01` the virama of `பள்ளி` comes back at x=68.59 with width 0 while the pen
had reached 74.86. Two tests then read that as structure:

```
CUT prev=[்] next=[ள] gap=+6.193 wideGap=true  overlap=false prevW=0.0   px=68.590
CUT prev=[ன] next=[்] gap=-7.106 wideGap=false overlap=true  prevW=14.707
```

+6.19 pt clears `outlier = max(6, median*0.85)` and the line is cut. -7.11 pt clears
`gap < -gs * 0.6` and a **space** is inserted inside the word (`சென ்னை`, `இன ்று`).

The rule is already written down in the same file, in the word-boundary test: *"A glyph with no
advance of its own is not a word boundary."* It is applied to the space **after** a mark and never
to the space **before** one, and never to the line cut at all.

## The patch, and what it measures

`FINDINGS/TXT-INDIC-CLUSTER-SPLIT-04DEC-fixer.patch` — 69 lines, two functions in `PdfToWord.java`:

1. **`toLines` segment loop.** Keep `anchor` = the last glyph that actually advanced the pen;
   measure `gapPts`, `wideGap` and `overlap` from `ref = anchor != null ? anchor : prev`; and never
   take a cut at a zero-advance glyph (`gAdvances`).
2. **The space test.** Require `gAdvances` as well as `prevAdvances` - a mark is not a boundary on
   either side of it.

Measured on `script-tamil-01`, same instrument, `.txt` only:

| | before | after |
|---|---:|---:|
| t01_word_accuracy | 60.5 | **73.6** |
| t07_symbol_counts | 756 | 756 |
| paragraphs | 41 | **16** |

`பள்ளி விழா அறிக்கை` is one line; `சென்னை`, `இன்று`, `இலவசப்` are one word each.

**A first version of this patch measured 60.5 -> 59.7 and was reverted as a refutation. It was not
a refutation: it wrote `ref = gAdvances ? prev : anchor`, which still measured from the mark exactly
when the next glyph advanced - the common case. Corrected to `ref = anchor`, the same hypothesis
gives 73.6. Do not trust a refutation until the patch has been re-read against the case that
motivated it.**

## Why it is not landed

`PdfToWord.toLines` feeds the `.docx` **and** the `.txt` - `ConvertOne` writes both from one
`Result`. So this change moves the `.docx` paragraph structure on 13+ documents and needs the full
docx rescore (`score-slice.py`, ~43 min) before the gate will take it. This slot had ~10 minutes
left when the patch started working. Landing it without that rescore would be exactly the
unmeasured change the gate exists to refuse.

**The next run's job is one line long: apply the patch, run `score-slice.py` to DONE, run
`rank.py`, then `regress.py --stamp --only docx && regress.py --check`.** If it passes, the change
lands and `script-*` t01 rises on all seven documents. If the docx leg shows a regression, the
`.txt` half can still be taken alone by guarding the space test only.

## What is still open after it

t01 needs 99 %. At 73.6 the remaining gap is the **source's own line-broken words**: the page draws
`நடை` / `பெ` / `ற்ற` on three lines, and the `.txt` now correctly rejoins them to `நடைபெற்ற`. The
check tokenises the source, so it counts the source's break as the truth and the engine's repair as
an error. That is a **check-side** question, not an engine one, and it needs its own finding: either
t01 must join across the source's line breaks too, or the 99 % target is unreachable for these
seven documents by construction.
