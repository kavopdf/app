# Why a few .txt rows have their words missing — proven causes and patches

**04 Dec 2026 · repo `kavopdf/app` @ HEAD · engine `PdfToWord` + `TxtWriter` · verifier `tools/p2w-bench/verify_txt.py`**

Two of the four documents were attached and are worked from directly; the other two
(`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`) are not attached but **are in
the repo** under `benchmarks/realworld/`, so all four are measured here.

Everything below was measured, not read. The engine was built from the clone
(`tools/p2w-bench/build-engine.sh`, JDK 17 + PDFBox-Android 2.0.27.0), the two supplied `.txt` files
were **reproduced byte-for-byte** from HEAD before any change was made, and every number in the
tables is a before/after run on the same tree.

Row counts use the census the brief quotes (`tools/p2w-bench/txt-rows.py`): a row is the words that
share a baseline (`round(y/3)`), and it is intact when those words appear contiguously on **one**
`.txt` line.

| document | pdf rows | intact @ HEAD | intact patched |
|:--|--:|--:|--:|
| `601_fillable_admission_form` | 20 | 17 | **19** |
| `journal-2col-with-footnotes` | 60 | 44 | **48** |
| `041122-Account_Opening_Form` | 549 | 285 | **287** |
| `Account_Opening_Form_Fillable_filled` | 551 | 287 | **289** |

The local census is harsher than the brief's (it flags the two-column rows and the account forms'
tables as well); the rows the brief names — `3 Class X marksheet`, `3 Class XII marksheet`,
`cent.1` — are all fixed. Two of the four documents turned out **not** to have dropped words at all;
that is proven in §5.

---

## 1. `601_fillable_admission_form` — the tick is never read (words genuinely gone)

### Where the text lives

The row `3 Class X marksheet` is a checkbox plus its label. The label is ordinary content-stream
text. The `3` is not:

```
xref 51 (the widget's /AP /N /Yes):
  <</Type/XObject/Subtype/Form/BBox[0 0 9 9]/Matrix[1 0 0 1 0 0]
     /Resources<</Font<</ZaDb 50 0 R>>>>/Length 56>>
  q 0 w BT 0 g .9 1.7999992 Td /ZaDb 9 Tf (3) Tj ET Q

xref 48 (the widget):  /Subtype/Widget /Rect[48 506 57 515] /AS/Yes
                       /AP<</N<</Off 49 0 R /Yes 51 0 R>>>>
xref 50 (the font):    /Type/Font/Subtype/Type1 /BaseFont/ZapfDingbats /Encoding/WinAnsiEncoding
```

* The page's own `/Resources /Font` holds only `/hebo` and `/helv`. **ZapfDingbats is reachable only
  from the widget's appearance stream** — the page content stream contains no `/ZaDb` and no `Tj`
  that draws a tick (checked: `'ZapfDingbats' in page.read_contents()` is `False`).
* The mark is therefore drawn by a 9×9 Form XObject selected by the widget's `/AS /Yes` out of a
  **state dictionary** `/N << /Off … /Yes … >>`.
* Measured on the engine: `PdfToWord.glyphsOf()` returns **530 glyphs for the page and not one of
  them is the tick**; the built page model's block list has 20 paragraphs, none of them containing
  `3`. The character is not in the .txt at all — the .txt at HEAD reads `Class X marksheet` where the
  page draws `3 Class X marksheet`.

### The code path that drops it

Two `continue`s, and a `return null` that was written believing the ink did not exist:

```java
// PdfToWord.java:2326, 2330 (HEAD)  — readAnnotationAppearances()
// A widget's appearance is the field's /V, and that is already painted onto
// the page by paintField; reading it again would draw the answer twice.
if (ann.isHidden() || ann instanceof PDAnnotationWidget) continue;
PDAppearanceDictionary apd = ann.getAppearance();
if (apd == null) continue;
PDAppearanceEntry entry = apd.getNormalAppearance();
if (entry == null || !entry.isStream()) continue;   // a state dictionary
PDAppearanceStream ap = entry.getAppearanceStream();
```

```java
// PdfToWord.java:2669 (HEAD)  — widgetValue()
// …the two tick marks (ZapfDingbats "3", the check glyph)
// still did not arrive at all. A box that is on says nothing a reader can read,
// so it contributes nothing; …
return null;
```

The comment names a method — `paintField` — **that does not exist anywhere in the repo** (`grep -rn
paintField app/src/main/java` → one hit, the comment itself). So no path reads a widget's ink:

1. `readAnnotationAppearances` skips every `PDAnnotationWidget` outright;
2. even for a non-widget it requires `entry.isStream()`, which a state dictionary is not;
3. `widgetValue` returns `null` for `/Btn` on purpose.

The conclusion written into `widgetValue` ("a box that is on says nothing a reader can read") is true
of the *state name* and false of the *page*: the page draws a check mark, and the row the reference
reads is `3 Class X marksheet`.

### Patch P1 — `01-P1-widget-state-appearance.patch`

* A widget is now read **exactly when its normal appearance is a state dictionary** — the case whose
  ink no other path can reach — and is still left to the `/V` path when it is a stream (so a filled
  text field is not drawn twice).
* New `stateAppearance(entry, ann)` resolves `/AS` in the state dictionary and falls back to `/Yes`.
* The appearance glyph joins the page's glyph list at the widget's `/Rect` through the existing
  scaling code, so the mark lands at x 48.9 on the label's baseline.

Two supporting changes in the same patch, both forced by this glyph:

* **`textOf` (HEAD:4408)** — `prevAdvances = prev.width > prev.size * 0.05f` welds a zero-advance
  glyph to the next one. PDFBox reports **width 0** for this tick (`getWidth(0x33)` → 0.000,
  `toUnicode(0x33)` → null: the code names `three`, that name does not exist in the ZapfDingbats
  face, and `getStringWidth("3")` throws `U+0033 ('.notdef') is not available`). So `3` and the label
  11.1 pt away came out as `3Class X marksheet`. The rule is now "…or the next glyph stands a full em
  away, **and** this is not a Unicode combining mark" — a Devanagari vowel sign still welds (0.217 em,
  `NON_SPACING_MARK`), the tick does not.
* **the split loop (HEAD:3902)** — `wideGap` is not taken from a glyph whose advance is unknown; a gap
  measured from a zero-advance glyph is not a measurement.

---

## 2. `601` — the tick's row still does not survive (row composition)

With P1 alone the mark arrives but on a line of its own (`          3` above `Class X marksheet`),
because the tick's baseline is 1.8 pt above the label's and the cluster tolerance is
`max(0.9, size*0.18)` = 1.44 at 8 pt (HEAD:3850). Measured: `rows=20 intact=17` — unchanged.

Patch **P2** (below) closes this through its `before` branch: a one-glyph fragment that stands beside
the host's run **with no advance of its own**, on the host's row, is joined into it at the right x.
Result: `          3 Class X marksheet` — the row is intact (`17 → 19`).

---

## 3. `journal-2col-with-footnotes` — a superscript is not a line (`cent.1`)

### Where the text lives

Ordinary content-stream text in `/F3+0` (LiberationSerif), drawn with a **text rise**:

```
BT 1 0 0 1 0 83.1 Tm -0.075443 Tw 11.5 TL .109804 .109804 .109804 rg /F3+0 8.9 Tf
   … (accuracy fell from 96.1 per cent to 71.4 per cent.) Tj
   4.45 Ts /F3+0 7.12 Tf (1) Tj ET
```

The body line's baseline is y = 177.80; the marker `1` is drawn at 7.12 pt with `4.45 Ts` and sits at
y = 174.71 — **3.09 pt higher**. The reference (PyMuPDF) keeps both spans in one line and reports the
last word as the single token `cent.1`; that is the row the census asks for.

### The code path that drops it

```java
// PdfToWord.java:3850 (HEAD) — toLines(), the baseline cluster
float tol = Math.max(0.9f, g.size * 0.18f);      // 7.12 * 0.18 = 1.28 at the marker's size
if (current == null || Math.abs(g.y - prevY) > tol) { … new Line … }
```

3.09 > 1.28, so the marker opens a line of its own; and because it sits **higher** than its host it is
sorted *before* it. The .txt at HEAD reads

```
                                         1
         accuracy fell from 96.1 per cent to 71.4 per cent.
```

instead of `… to 71.4 per cent.1`. The same happens to `incorrectly.2` and `hard.3` on that page —
exactly the three rows the brief names for this document.

### Patch P2 — `02-P2-raised-fragment.patch`

`mergeRaisedFragments` joins a raised fragment **forward** into the line below it (the marker is above
its host, so the host is the *next* line in y order — a backward merge found the body line 7.05 pt up
instead). It is deliberately narrow, and every clause was measured on the 37-document bench:

| clause | why |
|:--|:--|
| the fragment is **one glyph** | a marker, not a word — `జిల్లా` on `script-telugu-03` ends in a zero-advance vowel sign and its last glyph alone looked like a fragment |
| the host has **≥ 12 glyphs** | a line of text, not a cell of a matrix |
| raised by **≤ 0.55 × host size** | a script, not the line above (a real leading is 11.5 pt here) |
| attached: inside the host's span, **or** beside it with **no advance** | the footnote marker, or the tick of §2 |
| inside the span, it **follows sentence punctuation** | a raised digit after a *letter* is an exponent; an index on `πr` is arithmetic |
| not set larger than the host | a script is smaller |

The glyph is **inserted in x order**, not appended: the host cluster on this page holds *both*
columns, and an appended marker arrived after the right-hand column and was written at the end of the
wrong line (`… requires training data that is 1`).

Measured effect on the three named rows: `cent.1`, `incorrectly.2`, `hard.3` all appear on their own
line (`journal rows 44 → 47`; the fourth comes from §4).

---

## 4. `journal-2col-with-footnotes` — a justified line is cut into one line per word

### Where the text lives

Same page, same face, one line drawn with **word spacing**:

```
BT 1 0 0 1 0 83.1 Tm -0.075443 Tw 11.5 TL … /F3+0 8.9 Tf 11.5 TL
  (from an internal conversion service. Ground truth was annotated by) Tj T*
  0 Tw 6.071291 Tw (two annotators working independently, with disagreements) Tj T* …
```

Every word gap on that line is **exactly 8.30 pt** (`6.071291 Tw` + a 2.22 pt space); every other line
on the page has 2.22 pt gaps. Measured from the PDF's own word boxes:

```
two x0=48.19 x1=61.54
annotators   x0=69.84  gap=8.30
working      x0=115.21 gap=8.30
independently,x0=153.17 gap=8.30
with         x0=214.12 gap=8.30
disagreements x0=238.24 gap=8.30
```

### The code path that drops it

```java
// PdfToWord.java:3902 (HEAD) — toLines(), the segment cut
java.util.List<Float> gaps = …;                       // EVERY glyph gap on the line
java.util.Collections.sort(gaps);
float median = gaps.isEmpty() ? 0f : gaps.get(gaps.size() / 2);
float outlier = Math.max(6f, median * 0.85f);         // median ≈ 0 → outlier = 6
boolean wideGap = prev != null && gapPts > outlier;
```

The rule was written to find an **outlier** gap ("the gap that separates two real fields is far wider
than the gaps between the words around it"), but the median it takes is over *all* glyph gaps, and on
any line most glyph pairs are adjacent — so the median is ≈ 0 and the fixed **6 pt floor is the only
term that ever decides**. 8.30 > 6.0 at every word, so the line becomes six lines, one word each:

```
         two
             annotators
                     working
                            independently,
                                        with
                                            disagreements
```

### Patch P3 — `03-P3-justified-word-gap.patch`

The word gaps are collected separately from the letter gaps, and when the line holds **≥ 3 of them and
they are all the same gap** (max ≤ 1.15 × median — what `Tw` produces and what a row of fields never
does) the floor is raised to 1.8 × that median. On this line: 8.30 → floor 14.94, no cut. On an
ordinary line of the same page the median is 2.22 → floor stays 6, and every cell boundary and gutter
still clears it.

The uniformity test is what keeps this off the equations and the scripts: a first version that raised
the floor on *any* median changed six equation fixtures and five script documents.

---

## 5. The two `Account_Opening_Form` documents — the words are **not** missing

The brief's example row is `Staģ PF NO.` in both forms. That row is present in the `.txt`; what
differs is one **character**:

```
xref (page 1, Effra-Regular 6 pt):  span "Sta"  [346.9 … 355.7]
                                    span U+0123 [355.7 … 359.5]     ← the ligature glyph
                                    span "PF NO." [380.3 … 398.4]
```

PyMuPDF prints that glyph as `chr(0x123)` = `ģ` (its `/ToUnicode` has no entry for CID 0x123); the
engine writes **U+FFFD** for it. So the reference row is `Staģ PF NO.` and the `.txt` row is
`Sta\ufffd PF NO.` — a character disagreement, not a lost row. Measured: of the rows my census calls
missing on these two documents, **107 of 262 carry a U+0123-class glyph** (`Ĥll`, `aĦx`, `oĦce`,
`Staģ`) in exactly the Effra CIDs the repo already documents (`FINDINGS/04chars-missing…`: "Effra's
CIDs 0x123/0x124/0x126/0x127 are ff/fi/ffi/ffl and arrive as \u0123 …").

**I have not patched this and I am not inventing a fix.** Making the engine name those glyphs means a
per-face ligature table, which is the `04chars-missing` workstream, and the repo's own measurement is
that a naive change there converts 43 codes the two sides currently agree on into 360 invented
characters (FINDINGS `…P8 REFUTED…`). The patch that *does* land here moves these documents by +2
rows each, and that is the checkbox-tick cause of §1, not this one.

---

## 6. `journal-2col-with-footnotes` — the 12 rows still "absent" are the two-column rows

After the patches, 12 of 60 rows are still reported absent. Every one of them is a row where **two
columns share a baseline**, and both halves are in the `.txt`, each on its own column line:

```
  both halves present in .txt: L=True R=True :: 'The central difficulty is that the gutter is not always visi…'
  … 11 more, all L=True R=True
```

This is the census's row definition meeting a two-column page: `txt-rows.py` says "cells drawn across
one baseline are ONE row", and a two-column body line is not a row of cells. The writer's column
reading order is the thing `verify_txt.py`'s `t08_line_order` asks for, and it passes. I am reporting
this rather than "fixing" it — joining the two columns would be a different document.

---

## 7. Proof

Built from the patched tree, converted with the repo's own `ConvertOne`:

```
$ diff 601_fillable_admission_form.txt(final) … 
32c32
<             Class X marksheet
---
>           3 Class X marksheet
34c34
<             Class XII marksheet
---
>           3 Class XII marksheet
```

```
$ diff journal-2col-with-footnotes.txt(final) …
27,28c19
<                                          1
<          accuracy fell from 96.1 per cent to 71.4 per cent.
---
>          accuracy fell from 96.1 per cent to 71.4 per cent.1
61,62c41
<                                   2
<          a document was converted incorrectly.
---
>          a document was converted incorrectly.2
86,91c86
<          two / annotators / working / independently, / with / disagreements   (6 lines)
---
>          two annotators working independently, with disagreements
```

### `verify_txt.py`, all 37 PDFs in the repo, HEAD vs patched

| document | before | after |
|:--|:--|:--|
| `601_fillable_admission_form` | **FAIL** `t01_word_accuracy` 100 / 97.6 | **PASS 7/12, 7 passed** |
| `Account_Opening_Form_Fillable_filled` | `t09_page_furniture` 29 / **124** | 29 / **123** |
| `Prakashan_Print_Fidelity_Handbook` | `t12_word_invention` 23240 / **88** | 23240 / **61** |
| `eq-display-02` | `t04_structure` 32 / **72** | 32 / **69** |
| the other 33 documents | — | **verdict unchanged, character for character** |

No document's verdict gets worse; one goes FAIL → PASS; three improve a failing number.

### Row census, all 29 documents with text, HEAD vs patched

Improved: `601` 17→19, `journal` 44→48, `041122` 285→287, `Account_Opening_Form_Fillable_filled`
287→289, `Prakashan` 181→184, `checkbox-blank-05` 9→12, `checkbox-ticked-06` 8→9, `script-tamil-01`
4→5. **Worse: none.**

### The blast radius you should know about

**14 of the 37 `.txt` files change and 13 of the 37 `.docx` files change** (both writers read the same
model). The `.txt` changes are the ones above — rows joining, never splitting. The `.docx` changes are
the same line joins seen from the other side (a body line and its footnote marker become one
paragraph; `Gender: Male Female Other` becomes one row instead of four paragraphs). I could not run
the 59 Google-render checks here, so **the `.docx` side of this is unmeasured and the Google gate must
be re-run before landing.** If that gate is not available, land P1 + P4 only: they are the cause the
brief proves as "words entirely gone", and they change **5 `.txt` and 6 `.docx` files**
(`601`, `Account_Opening_Form_Fillable_filled`, `Prakashan`, `checkbox-acroform-08`,
`script-bengali-02`, `script-telugu-03` — the last two because the zero-advance guard also joins two
Indic lines the model had split at a glyph with no advance).

---

## 8. P4 — the instrument pairing (required by P1)

`verify_txt.py` was changed on 01 Dec to **delete** the tick's characters from the source side, on the
premise that "the glyph walk never sees it (it is not page content), so the only honest thing the
source side can do is contribute nothing for it". That premise was about the *writer*, not the page.
With P1 landed, the writer emits the character and the trimming scores the `.txt`'s own tick as
invented:

```
601_fillable_admission_form  →  FAIL  t12_word_invention  source=560  txt=2
```

`04-P4-instrument-pairing.patch` removes the trimming. Both sides then read the same declaration and
agree:

```
601_fillable_admission_form.txt   7/12 applicable, 7 passed, 5 abstained  PASS
```

and the instrument becomes *stricter*, which is the point: run against the HEAD `.txt` it now reports
`FAIL t01_word_accuracy source=100 txt=97.6` — the defect is visible again. If P1 is not landed, do
not land P4.

---

## 9. What is proven, what is not

**Proven (object, font, construct, code path, and a patch whose effect is measured):**

* `601` — the tick lives only in the widget's `/AP /N` state dictionary (`/ZaDb 9 Tf (3) Tj` in a 9×9
  Form), and `readAnnotationAppearances` skips widgets and rejects non-stream `/N`. 530 glyphs, no
  tick. → P1.
* `601` row composition — the tick's baseline is 1.8 pt above the label's against a 1.44 pt
  tolerance, and its advance is 0, so it becomes its own line and welds when it is joined. → P2
  (`before` branch) + the two guards in P1.
* `journal` `cent.1` / `incorrectly.2` / `hard.3` — `4.45 Ts` at 7.12 pt puts the marker 3.09 pt above
  a 1.28 pt tolerance. → P2 (`inside` branch).
* `journal` `two annotators …` — `6.071291 Tw` makes every word gap 8.30 pt against a 6 pt floor. →
  P3.
* `Account_Opening_Form` / `…Fillable_filled` — **not a dropped row**: CID 0x123 in Effra has no
  `/ToUnicode`, the reference prints `ģ`, the writer prints U+FFFD. Not patched (see §5).

**Eliminated, with the check that eliminated it:**

* *Annotation / FreeText / stamp* — `page.annots()` is empty on `601` and on the journal; the journal
  has no `/Annots` at all.
* *Type3 font* — `601` uses two Type1 standard faces (`/hebo`, `/helv`); the journal uses
  `Helvetica` + three subset LiberationSerif TrueType faces. No Type3 anywhere.
* *Text in a Form XObject on the page* — `601`'s page content is 2 911 bytes of `BT/Tm/Tf/TJ/ET` plus
  rules; it invokes no XObject. The journal's is plain `Tj`/`T*`/`Tw`/`Ts`.
* *Encoding loss in the journal* — the marker's text is `1`, `2`, `3` in plain WinAnsi and PDFBox
  decodes it; the character is present in the `.txt`, only on the wrong line.
* *The two-column rows* — both halves are in the `.txt` (§6).
* *`/V` on the checkbox* — `/V /Yes` is a state name; `widgetValue` correctly refuses it, so the fix
  is not there (P1 reads the appearance instead).

**Not proven / not done:**

* The two Account forms' remaining 262 "missing" rows: 107 are the ligature class above; the rest are
  table rows the census splits, which is the `txt-rows.py` format question (one line per drawn row),
  not a dropped word.
* No `google` gate was run (§7).

---

## 10. Files

| file | what it is |
|:--|:--|
| `01-P1-widget-state-appearance.patch` | engine: read a widget's state appearance; the two zero-advance guards |
| `02-P2-raised-fragment.patch` | engine: a raised one-glyph fragment joins the line it belongs to |
| `03-P3-justified-word-gap.patch` | engine: a uniformly-justified line is not a row of fields |
| `04-P4-instrument-pairing.patch` | `verify_txt.py`: stop deleting the character the writer now carries |
| `601_fillable_admission_form.txt` | the patched `.txt` (diff vs the supplied file: 2 lines) |
| `journal-2col-with-footnotes.txt` | the patched `.txt` (the 3 markers and the justified line) |

The four patches apply **in order** to `HEAD` with `git apply` and reconstruct the measured tree
exactly (verified). P1 needs P4; P2 is what puts the `601` tick on its row; P3 is independent of both.

*Apply order:* `git apply 01 … && git apply 02 … && git apply 03 … && git apply 04 …`

---

## Open questions

1. **Is the Google-render gate available?** 14 `.docx` files move with this patch set (the line joins
   are shared by both writers). If it is not available, land P1 + P4 only, or P1 + P4 + P2 and hold
   P3 — I could not measure the `.docx` side here.
2. **Should the two-column rows count as absent?** `txt-rows.py`'s row definition welds the two
   columns of `journal-2col-with-footnotes`; that is 12 of its 60 rows and it is not a writer defect.
   Someone with the census's ownership should decide whether the census should skip rows that a
   detected gutter crosses.
3. **The Effra ligature class (§5) needs an owner.** 107 rows per account form hinge on it and it is
   a different workstream (`04chars-missing`); a patch here would need the per-face table and the
   paired-instrument measurement that workstream already refused once.
