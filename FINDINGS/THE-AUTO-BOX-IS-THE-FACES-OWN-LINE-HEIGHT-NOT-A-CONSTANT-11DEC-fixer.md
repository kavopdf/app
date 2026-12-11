# The auto box is the face's own line height. A constant destroys the Indian-script documents, and the source PDF's descriptor is not that number either.

**11 Dec 2026, fixer run 16:00. Stage A.** Three things measured: the relay's construct verified
independently through Drive, the construct landed corpus-wide and scored, and a second attempt at
supplying the missing number that is refuted by the full corpus and reverted.

Read `THE-LINE-BOX-IS-1-18EM-IN-GOOGLE-11DEC-relay.md` first. This file does not replace it; it
tests it and says what the next run must do differently.

---

## 0. What this run changed in the pipeline, and committed

`7a85a97b3` - **the conversion flags are now part of the engine fingerprint.**

`engine_fingerprint()` hashed the `.java` sources and nothing else, so a corpus converted with
`P2W_PROPS="-Dp2w.lineRule=autoflow"` stamped its rows `318146e030145fdf` - the id of the default
build. `corpus-convert.py:engine_sources()` keys the `.docx` cache on the same quantity and carried
the same defect, so the cache read **WARM** after a flag change and `--ensure` did nothing.

The suffix is mixed in only when a flag is present, so no table was invalidated:

    P2W_PROPS unset        regress.engine_fingerprint("docx") = 318146e030145fdf   (unchanged)
                           regress.engine_fingerprint("txt")  = d4a98ed8996f9fa1   (unchanged)
    P2W_PROPS=autoflow     regress 06aea136616fe89b   corpus-convert 06aea136616fe89b  (agree)

Blocker 2 of the relay's finding is closed. A flagged build can no longer describe itself as the
default one.

---

## 1. The relay's construct is real. Verified independently, through Drive.

A separate agent, given only the claim and the corpus, rebuilt the measurement from the default
build's bytes with no knowledge of this run's state (`370_offer_letter`, source 1 page):

| | source PDF | Google before | Google after |
|---|---:|---:|---:|
| pages | **1** | **2** | **1** |
| words page 1 | 159 | 155 | 159 |
| words page 2 | - | 4 | - |
| total words | 159 | 159 | **159** |
| last ink (pt) | 602.3 | 74.8 on p2 | 619.8 |

Line gaps, source / before / after: 13.8, 26.8, 15.0, 26.9 -> 23.9, 36.3, 25.3, 38.4 ->
15.8, 26.6, 15.5, 27.0. The word multiset is identical (121 distinct tokens, 0 missing, 0 extra).
38 of 38 `lineRule="exact"` paragraphs rewritten, 39 spacing elements before and after, every other
zip part byte-identical. **The construct does what the relay says it does.**

---

## 2. Corpus-wide with the flag: 235 documents unchanged, 2 better, 6 destroyed

`P2W_PROPS="-Dp2w.lineRule=autoflow" corpus-convert.py --force` converted 244 of 244 in 1.5 min and
stamped engine `06aea136616fe89b`. All 244 then scored in LibreOffice with the p2w instrument
(`benchmarks/p2w.py:measure_doc`, which renders the .docx with soffice and scores share5 against the
source). The instrument reproduces `RANKING.csv` exactly on every document cross-checked, so the
comparison is against the same number the gate reads.

Against `benchmarks/RANKING.csv`:

    same 235   better 2   worse 6

    script-devanagari-heavy-08      1.69 -> 93.31   (+91.62)
    script-mixed-indian-07          6.39 -> 79.31   (+72.92)
    script-kannada-05               8.47 -> 75.49   (+67.02)
    script-telugu-03                3.67 -> 65.27   (+61.60)
    script-malayalam-06             5.29 -> 60.32   (+55.03)
    script-gujarati-04              0.01 ->  8.85   (+8.84)

    better: table-inside-two-column-page 39.80 -> 36.95, two-tables-stacked-with-no-gap 2.80 -> 0.77

`text_recall` stays 100.0 on every one of the six, and `pages` stays 1. This is not content loss and
not a page-count change - it is every line of the page displaced: median_pt 0.96 -> 38.4 on
`script-devanagari-heavy-08`, 1.44 -> 8.16 on `script-kannada-05`.

**The six are exactly the Indian-script documents, and they are all documents that pass today.**
`regress.py --check` refuses this: no document gets worse. The global flag cannot land as it stands.

---

## 3. Why: the box is the face's own line height, and 1.15 em is 0.4 em short for Devanagari

`spacing()` writes `before' = before + line - AUTO_LINE_EM*size` with
`AUTO_LINE_EM = System.getProperty("p2w.autoEm", "1.15")`. Under `lineRule="auto"` the renderer lays
**its own single line height for the face it substitutes** - so the advance is
`before' + r_face*size = pitch + (r_face - 1.15)*size`. The whole error is `r_face - 1.15`.

Measured directly, by rewriting one document's boxes at four ratios and scoring each in LibreOffice
(`script-devanagari-heavy-08`, the worst of the six):

| r | median_pt | share5 |
|---:|---:|---:|
| 1.15 | 11.04 | 93.89 |
| 1.35 |  7.68 | 81.27 |
| **1.55** | **1.44** | **9.36** |
| 1.75 |  6.24 | 72.67 |

A clean minimum at **1.55**, against a baseline of median 0.96 / share5 1.69. And 1.55 is exactly
`(1150 + 400)/1000` - the ascent and descent **NotoSerifDevanagari itself declares**. The document
is set in `BAAAAA+NotoSerifDevanagari-Regular`, `CAAAAA+NotoSans-Regular`,
`DAAAAA+NotoSerifDevanagari-Bold`.

So the construct is right and the constant is the whole defect. This is a general, testable rule:
**the auto box must be the line height of the face, per paragraph.**

---

## 4. The obvious way to supply that number is refuted by the corpus, and reverted

Implemented it: `PdfToWord.FACE_LINE_EM` filled from `PDFontDescriptor.getAscent()/getDescent()` at
the site that already reads the descriptor, `DocxWriter.lineEmOf(p, size)` taking the ratio of the
tallest run's face, `spacing()` given a `lineEm` parameter. Default build (no flag), so the only
paragraphs it can reach are the **scoped** auto ones HEAD already writes on overrun pages
(`googleExtraTwSeen > 0`) - 10 of them on `boq-tender-bill-of-quantities`, 22 on
`01_stamp_rotated_15deg_upright`.

Measured on the full corpus, LibreOffice:

    same 79   better 51   worse 113

    boq-tender-bill-of-quantities          2.01 -> 68.88
    balance-sheet-and-profit-loss          2.79 -> 68.46
    form16-part-b                          3.74 -> 68.25
    table-across-page-break-repeated-header 2.01 -> 66.38

The bytes say why. Construct counts are unchanged (157 exact / 10 auto before and after); the only
difference is `w:before`, which went **up**: 43 -> 71 twips, 208 -> 251, 79 -> 109. `before'` grows
when the ratio *falls*, so the map was supplying about **0.995 em** where the constant said 1.15 -
`Helvetica` is a Type1 whose descriptor declares 0.925, and LibreOffice does not lay 0.925 for it.

**The number the box needs is the line height of the face the RENDERER SUBSTITUTES, not the one the
source PDF declares.** They coincide for the Devanagari faces - which is why section 3 found the
right optimum there - and they do not for the Latin ones. That is the whole reason 1.15 is a
constant in the first place: it is a compromise over the substitutes, and
`DocxWriter`'s own comment lists the measured ones (0.9583 Arial, 1.049 Courier New, 1.170 Times,
1.223 Helvetica, 1.277 Liberation Serif).

Reverted. Rebuilt, re-converted: **244 of 244 .docx byte-identical** to the pre-experiment corpus,
engine back to `318146e030145fdf`, `corpus-convert.py --status` WARM on the engine the committed
tables describe. Nothing was left in the tree.

---

## 5. What the next run should do, in order

1. **Get the substitute face's line height from the renderer, not from the PDF.** `calibrate.py`
   exists and already measures exactly this per face. Run it for every face `faceName()` writes
   (DejaVu Sans/Serif and the Noto families are the ones the corpus actually uses, and the current
   comment's table covers none of them), and key `lineEmOf` on the **written** face name.
2. **Only then** re-run the `autoflow` corpus and score all 244 in LibreOffice. The bar is the one
   this run used: zero worse against `RANKING.csv`. Expect 235 unchanged plus the 2 improvements;
   anything else is the table being wrong.
3. **Then, and only then, the Google leg.** The relay's 3 of 3 and this run's independent
   verification say the construct clears refusals; the LO leg is what decides whether it may land.
4. The `google-safe` mark is untouched by this run and does **not** need raising for the flag: a
   corpus converted with `-Dp2w.lineRule=autoflow` now carries its own engine id, and the mark's
   `w:before-any` refusal was measured against the default build's bytes. Re-check it against the
   flagged build's bytes when the construct lands - do not assume either way.

---

## 6. Two things this run found that are not this class

* **The .txt gate fails on pristine HEAD.** `bash tools/p2w-bench/txt-gate/regress-txt-gate.sh` on a
  fresh `git clone --depth 1` of `main` exits non-zero: `[t08] population 10 -> 8 (fewer partners
  can be judged)`, `checkbox-acroform-08`. A gate that fails on every commit is a gate nobody reads,
  and it is not caused by anything in this run.
* **There are two `FINDINGS/` directories** - `FINDINGS/` (453 files) and
  `tools/p2w-bench/FINDINGS/` (838 files) - and they are not the same set. `FIXER-BRIEF.md` points
  at the root one. This file is written to the root one for that reason. One of them should be the
  record.

---

## 7. The scoped version looked landable on LibreOffice and is REFUTED by Google

Section 3 says the box must be the face's own line height. Section 4 says the source PDF's
descriptor is not that number. The third thing to try is the cheapest: **keep the construct only
where the constant describes the face**, and leave the exact box everywhere else. That is a rule
about faces, not about documents - any new Indic document is protected the same way.

Implemented (`NON_LATIN_FACES` / `autoBoxFitsFaces`), built, converted, measured. On the DEFAULT
build exactly 4 documents changed - `40_devanagari_shaping_font` (13 auto paragraphs -> 0),
`77_arabic_rtl_document` (14 -> 1), `78_mixed_english_devanagari_line` (31 -> 9), `script-tamil-01`
(41 -> 0) - and the other 240 were **byte-identical**, verified by unzipping every part of all 244.

LibreOffice said it was a pure win. `p2w.py --budget` measured all 243, `rank.py` published it,
`regress.py --check` passed:

    rows 244   same 239   better 4   worse 0

    script-tamil-01                      75.64 ->  4.26   LO pages 2 -> 1
    40_devanagari_shaping_font           55.65 -> 10.09
    77_arabic_rtl_document               79.59 -> 56.06
    78_mixed_english_devanagari_line     68.11 -> 50.36   LO pages 2 -> 1

**Two LibreOffice refusals cleared. That is Stage A progress, and it was committed (`9f299c3cd`).**

Then Google, which is the primary renderer, through Drive - upload, convert, export, page count:

    document                              source    GOOGLE before   GOOGLE after
    40_devanagari_shaping_font            1 page    ok, 42/42       2 pages (143 + 8 words)
    78_mixed_english_devanagari_line      1 page    ok, 34/42       2 pages (103 + 35 words)
    script-tamil-01                       1 page    ok, 39/42       2 pages (92 + 49 words)
    77_arabic_rtl_document                1 page    refused 2 for 1 refused 2 for 1 (unchanged)

`benchmarks/gverify/*.json` records all three as `status: ok` with a full score on the previous
engine, and `verify_google.py` refuses a page-count mismatch BEFORE it scores - so an `ok` status is
proof that Google rendered them at one page. **All three are refused by Google after the change.**

`9f299c3cd` is therefore reverted (`d54dcf12b`), and the corpus was rebuilt and verified byte-for-
byte identical to the pre-experiment build (244 of 244).

### The lesson, which is the most useful thing this run produced

**LibreOffice is not a sufficient gate for this class, and the two renderers pull in opposite
directions on these exact documents.** The scoped auto box is what made those three pages FIT in
Google: the writer charges the page for Google's 1.18 em box and compensates (`googleExtraTw`,
`shaveToFit`). Take the box away and the page no longer fits Google's charge - while LibreOffice,
which honours `lineRule="exact"`, is happier without it. A change that improves LibreOffice and
refuses Google is not a fix, and `regress.py --check` cannot see it: it reads the LibreOffice table.

So the next run must not start from the LibreOffice table for this class. The order is:
measure Google first on the candidate construct, then LibreOffice. The relay's 3-of-3 and this
run's independent verification are both Google-side and both positive; every LibreOffice-side
measurement of the same construct is negative. That is the shape of the problem, and it is why the
`autoflow` flag cannot simply be switched on and gated in LibreOffice.
