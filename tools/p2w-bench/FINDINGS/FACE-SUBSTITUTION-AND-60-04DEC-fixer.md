# 60_text_column_right_edge — the face is the mechanism, and the gate is the wall

**Run:** fixer, 04 Dec 2026, slot 03:59. **Class:** 60_text_column_right_edge.
**Documents that fail 60 in Google:** 58 of 236 scored. **Documents blocked by 60 alone:** 5
(`302_radiology_report`, `313_power_of_attorney`, `316_contract_with_schedules`,
`321_auditors_report`, `370_offer_letter`).

Everything below was measured in Google Docs, in this run, on the engine build of this tree
(`probe-docx.sh --docx`, export, `verify_google.py`). LibreOffice numbers are labelled as such and
are never the evidence.

---

## 1. What is now excluded, and by what measurement

### 1.1 A right-aligned tab stop does not move the drawn right edge. (agent A)

313, engine build, four variants, one change each: right tab at 595.30 / 540.60 / 538.63 pt, with a
real `<w:tab/>` and with `w:ind w:right` at the declared boundary, and one with `w:jc="left"`.

| variant | widest body line x1 (pt) | Δ |
|:--|--:|--:|
| source PDF | 538.63 | — |
| A baseline (engine) | 480.14 | — |
| B tab @595.30 | 480.71 | +0.57 |
| C tab @540.60 + w:ind right | 480.71 | +0.57 |
| D as B, w:jc=left | 480.71 | +0.57 |
| E tab @538.63 (the source's own edge) | 480.71 | +0.57 |

The +0.57 pt is uniform on all 30 body lines and scales with the run's size (10 pt → +0.30 pt): it
is the advance of the appended run's own space, not the tab. Google replaces `<w:tab/>` with
`U+200B` that advances like a space — 3.06 pt at 11 pt, 2.78 pt at 10 pt Arial. On the widest 313
line a working right tab had to advance 260.06 pt and advanced 3.06 pt. **The tab stop's position is
inert.** Same for `w:ind w:right`: 1094 tw (540.60 pt) renders identically to no indent at all.
Line counts and line texts are unchanged in every variant — no wrap, no break.

### 1.2 An embedded TrueType face is ignored by Google on import. (this run)

313's engine .docx, with `word/fonts/font{1..4}.odttf` (DejaVu Serif regular/bold/italic/boldItalic,
ECMA-376 obfuscation, `w:embedRegular` + `w:fontKey` in a new `word/fontTable.xml`,
`<w:embedTrueTypeFonts/>` in settings.xml, content-type default added).

* Obfuscation verified by round-trip: de-obfuscated bytes are **byte-identical** to
  `DejaVuSerif.ttf` (379,740 bytes), sfnt header `00 01 00 00`.
* **LibreOffice honours it**: the PDF it draws names the face `DejaVuSerif` (1577 chars) and
  `DejaVuSerif-Bold` (61), max right edge **539.85 pt** — within 1.2 pt of the source's 538.63.
* **Google does not**: the export names `ArialMT` (1577) and `Arial-BoldMT` (61), max right edge
  **477.66 pt**, `verify_google` 41/42 with 60 the only failure — identical to the same .docx with
  no font parts at all.

So the embedding is valid and reaches a renderer that supports it. Google's import path drops it.
`google_safe.py` already counts `embedded-font` as a construct Google ignores and its mark can only
fall; the corpus carries 0, so this costs nothing and closes the route.

---

## 2. The mechanism, measured

Google does not have DejaVu Serif and draws it as **Arial**. Agent B measured the substitution map by
declaring 22 families on one 73-character string at 10 pt in a single .docx and reading the exported
spans:

| declared | face Google drew | width (pt) | / Arial |
|:--|:--|--:|--:|
| DejaVu Serif, Liberation Serif, Liberation Sans, Arial | ArialMT | 322.812 | 1.000 |
| DejaVu Sans | Verdana | 373.559 | 1.157 |
| Libre Baskerville, Baskerville | LibreBaskerville-Regular | 376.082 | 1.165 |
| Times New Roman, Tinos | TimesNewRomanPSMT | 299.254 | 0.927 |
| Noto Serif | NotoSerif-Regular | 351.832 | 1.090 |

`DejaVu Serif → ArialMT` is the whole of the 58 pt shortfall: the source drew in DejaVu Serif, whose
advances are 1.151× Arial's (fontTools, 78-char string, `unitsPerEm`-normalised), and Google sets it
in Arial. **A serif arriving as a sans**, which `SAME_FACE`'s own comment calls a loss that must stay
a loss.

29 of the 58 documents failing 60 are DejaVu-dominant (16 DejaVu Serif, 13 DejaVu Sans). The other 29
are Liberation (17), Computer Modern `f34`/`cmmi10` (6, the six `eq-*` documents), Noto script faces
(4) and Times (1).

---

## 3. The candidate fix, and the independent measurement that says it is real

Declaring **Verdana** where the engine today declares DejaVuSerif. Not scored by check 60 — scored by
`share@5px`, the pipeline's own ink metric, between the source PDF and the **Google export**
(150 dpi, 5 px tolerance, text-and-rule ink):

| document | declared face | share@5px | problem |
|:--|:--|--:|--:|
| 313_power_of_attorney | DejaVuSerif (engine) | 0.8266 | 17.34 % |
| 313_power_of_attorney | **Verdana** | **0.9432** | **5.68 %** |
| 321_auditors_report | DejaVuSerif (engine) | 0.8318 | 16.82 % |
| 321_auditors_report | **Verdana** | **0.9517** | **4.83 %** |

+11.66 and +11.99 points of ink landing where the source's ink lands — across the whole page, not
just the max edge. This is not a check-satisfying trick: check 60 measures one column edge, and the
page-wide metric moves by twelve points.

And it is metric-defensible on `SAME_FACE`'s own rule 2: DejaVu Serif / Arial = **1.151** (fontTools)
against Verdana / Arial = **1.157** (Google, measured) — 0.5 % apart, closer than the existing
`liberationserif → timesnewroman` entry is to anything measured here.

**It costs check 53, and 53 is measuring the wrong side.** Same document, same text, same page:
53 **passes** when the .docx declares the face Google destroys (82.66 % ink) and **fails** when it
declares the face Google reproduces (94.32 %). 53's comment states its purpose as "whether the
metrics ... survive"; on this corpus the declared name is anti-correlated with that. The engine
cannot emit both.

## 4. Why it is not committed in this slot: the gate is the wall, and the wall is measured

`BASE14` in `DocxWriter.java:7600` is exactly the right place — a rename the engine performs, to a
family a reader has, alongside the Liberation entries. Two lines. But:

    fc-match Verdana  ->  NotoSans-Regular.ttf: "Noto Sans" "Regular"

This box has no Verdana. In LibreOffice the renamed runs would be drawn in **Noto Sans**, 1.056×
Arial against DejaVu Serif's 1.151× — **8 % narrower than the source**, where today LibreOffice draws
DejaVu Serif exactly. So the change that gains 11.7 points in Google loses ~8 % of width in the
LibreOffice render, and `regress.py --check` compares both formats and refuses a document that gets
worse in either.

That is a real conflict, not a bug: one `w:rFonts` string must serve two renderers whose font
catalogues are disjoint, and no single value serves both. The charter's non-negotiable 1 already
decides which side is the truth — "Google is the truth. LibreOffice is a proxy that hides what the
phone shows" — so the next run's job is to decide, with these numbers in hand, whether a face
change that improves Google and worsens the proxy is a regression at all. Committing it inside this
slot without that decision would have been a change the gate refuses for a reason nobody wrote down.

## 5. What would prove this wrong

* Verdana on 313/321 gaining 11.7 points of `share@5px` while the page still looks 58 pt narrow —
  refuted above: the gain is page-wide, and the metric is the same one the ranking table uses.
* A Google face metric-identical to DejaVu Serif — none in the 22 measured; Courier New (1.324) and
  Libre Baskerville (1.165) are the only ones wider than Verdana, and Courier overflows the page by
  57 pt on 313.
* The embedded-face exclusion — refuted if any Google import of an ECMA-376 obfuscated font draws
  the embedded face. One document, one construct, and the .odttf round-trips byte-identically, so a
  failure is Google's import, not the package.

## 6. Numbers other runs should not pay for again

* 58 documents fail 60; **5** are blocked by 60 alone; 53 of the 58 need other checks fixed too.
  The class is worth **5 clean documents**, not 58.
* 21 documents are blocked by `18_displacement` alone — four times the leverage of 60.
* Per-document face tuning reaches a full pass (313→Verdana 42/42, 321→Libre Baskerville 42/42,
  370→Libre Baskerville 47/47) and is refused: it satisfies a max-edge test while the rest of the
  page stays 58 pt narrow. Do not take it.
