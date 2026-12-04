# Form-field and superscript text: absent, or merely misplaced?

Measured 04 Dec 2026 on the full 244-document corpus, engine built from
`kavopdf/app` at HEAD (`tools/p2w-bench/build-engine.sh`), PyMuPDF 2.2 / MuPDF 1.28.6 as the
reference reader.

**Verdict in one line.** Of the four documents named in the brief, **one row family is truly
absent from the .txt** (601's two checkbox ticks — and only because a widget's appearance stream
is never read), **everything else is present and misplaced**, and **the Account forms' "Staģ"
rows are neither: they are present, in place, with one character replaced by U+FFFD** because the
glyph has no name in the font and the reference reader's "ģ" is itself an artifact.

Reproduction is exact: with the unpatched engine, `601_fillable_admission_form.txt` and
`journal-2col-with-footnotes.txt` come out byte-identical to the two files supplied (md5
`3485fb20…` and `3563a383…`), so every number below is a measurement of the same build that
produced them.

---

## 1. Where each missing row's text actually lives

| document | row (as PyMuPDF words it) | where the text is | verdict |
|:--|:--|:--|:--|
| 601_fillable_admission_form | `3 Class X marksheet` | widget `/AP /N` `/Yes` stream of `enclosed_1` | **ABSENT** |
| 601_fillable_admission_form | `3 Class XII marksheet` | widget `/AP /N` `/Yes` stream of `enclosed_2` | **ABSENT** |
| 601_fillable_admission_form | `Category General` | page content: "Category"; the value "General" only in `/AP /N` of `category`, then hoisted to the head of the file | **PRESENT, MISPLACED** |
| journal-2col-with-footnotes | `cent.1` | page content stream (span, 7.12 pt, baseline 3.1 pt above the line) | **PRESENT, MISPLACED** |
| journal-2col-with-footnotes | `incorrectly.2` | same | **PRESENT, MISPLACED** |
| journal-2col-with-footnotes | `hard.3` | same | **PRESENT, MISPLACED** |
| 041122-Account_Opening_Form | `Staģ PF NO.` | page content stream, CID 0x0123 of an Identity-H subset (gid 291, the "ff" ligature) | **PRESENT, 1 CHARACTER CORRUPTED** |
| Account_Opening_Form_Fillable_filled | the 8 rows holding a typed answer | widget `/V`, hoisted to the head of the file | **PRESENT, MISPLACED** |

Row counts match the brief exactly on all four documents, so the row definition is the same:
`txt-rows.py`'s — the words sharing a baseline (`round(y0/3)`), x-ordered, whitespace-collapsed.
601 = 20 rows, journal = 60, 041122 = 549, fillable = 551.

---

## 2. journal-2col-with-footnotes — three superscripts, PRESENT BUT MISPLACED

**Located.** `page.get_text("dict")` gives the marker as its own span:

```
bbox=(221.7,174.7,225.2,181.8) size=7.12 font=LiberationSerif text='1'
   ... on the line  bbox=(48.2,177.8,289.2,186.7) size=8.90
       text='accuracy fell from 96.1 per cent to 71.4 per cent.'
```

Same for `2` at (185.9,334.2) and `3` at (171.0,516.7). Nothing is in an annotation or a form
XObject — this is ordinary page content, which is why the characters are in the .txt at all.

**Proven misplaced, not absent.** In the unpatched .txt each digit is a line of its own, two lines
ABOVE the sentence it annotates:

```
25|         least one such element, and on those pages the median line ordering
27|                                         1
28|         accuracy fell from 96.1 per cent to 71.4 per cent.
```

**Root cause, quoted.** `PdfToWord.toLines` (original line 3850) clusters glyphs on the baseline
with

```java
float tol = Math.max(0.9f, g.size * 0.18f);      // = 1.28 pt for the 7.12 pt marker
...
if (current == null || Math.abs(g.y - prevY) > tol) { current = new Line(); ... }
```

The marker's baseline is 3.1 pt above the line's, which is 2.4× the tolerance, so it becomes a
`Line` of its own; `TxtWriter` then writes blocks in y order, so the raised line is emitted
*first*. The comment on that tolerance says "30 % of the font size merges … a superscript with
its body" — it was reduced to 18 % and the superscript case was lost with it. (Raising it back is
not an option: 30 % merges tight-leading lines, which is what the reduction was for.)

**Patch — `TxtWriter.attachScripts` + `Para.lineRight`.** The writer now carries each line's own
right edge (a new `Para` list, read by `TxtWriter` only, so the .docx cannot move) and attaches a
marker back onto the line it ends when three measured conditions hold: the marker is 92 % of the
line's type or less, it sits within 0.85 of that size of the line's baseline, and **it starts
where the line ends** (`mx` within ±0.3 em of `lineRight`). Above only — a subscript is left alone
(see §6 for why that boundary was drawn by measurement, not taste).

**Proof.**

```
journal-2col-with-footnotes
  rows intact      44 → 47      reflowed 3 → 0      absent 0 → 0
  .txt             28| … to 71.4 per cent.1
  verify_txt       9/12 applicable, 9 passed  PASS   →  unchanged  PASS
```

---

## 3. 601_fillable_admission_form — the ticks are genuinely ABSENT; the answer is misplaced

### 3a. The two ticks: absent, and provably from the appearance stream

The `3` is not a digit. It is ZapfDingbats `0x33`, the check mark. The page's content stream —
dumped in full, 2 911 bytes — draws the four "Documents enclosed" item names and **no mark of any
kind**. The marks exist only here:

```
/AP << /N << /Off 49 0 R /Yes 51 0 R >> >>   /AS /Yes      (enclosed_1)
51 0 obj << /Type /XObject /Subtype /Form /BBox [0 0 9 9]
           /Resources << /Font << /ZaDb 50 0 R >> >> >>
   stream: q 0 w BT 0 g .9 1.7999992 Td /ZaDb 9 Tf (3) Tj ET Q
```

PyMuPDF sees the mark because MuPDF paints every annotation's appearance into the page's display
list before extracting text. PDFBox does not, and the engine has **two independent guards**, both
of which stop it:

```java
// PdfToWord.readAnnotationAppearances, original line 2324
// A widget's appearance is the field's /V, and that is already painted onto
// the page by paintField; reading it again would draw the answer twice.
if (ann.isHidden() || ann instanceof PDAnnotationWidget) continue;      // guard 1
...
if (entry == null || !entry.isStream()) continue;   // a state dictionary   // guard 2
```

Guard 1 skips every widget. Guard 2 would have skipped it anyway: a tick box's `/AP /N` is a
*state dictionary* (`/Off`, `/Yes`), not a stream, and only `/AS` says which one is painted. And
`widgetValue()` (line 2648) returns `null` for `/Btn` by design — "a box that is on says nothing
a reader can read" — so nothing else in the engine can carry the mark either. The comment's
justification is also stale for this path: `paintField` is `PdfEngine`'s *form-filling* code, not
the converter; a PDF that arrives already filled is never painted by it.

**Patch.** Read `/AP /N` for `/Btn` widgets, selecting the stream `/AS` names; skip an `/Off`
state; skip a box the page's own content stream already prints in (`pageDrawsInside`, so a value
painted over its own letter boxes cannot interleave with them); snap the appearance's glyph to the
nearest baseline the page draws, within 0.6 em (the tick is drawn 1.8 pt up inside a 9×9 box, so
it sits 4.2 pt above "Class X marksheet" and would otherwise be a line of its own *and* distort
the page's line-gap median into eight blank lines between every label — measured, that is exactly
what happened on the first attempt); and drop a glyph the page already draws at the same point.

**Proof, and the reason it ships OFF.** With `-Dp2w.tickmark=1`:

```
601_fillable_admission_form   rows absent 2 → 0,  split 1 → 3
                              31|         3
                              32|            Class X marksheet
                              verify_txt  7 passed PASS → 6 passed FAIL
                                          t12_word_invention  source=560  txt=2
```

Both characters of the delta are the tick (`Counter` diff: `added {'3': 2}`, `removed {}`).
`verify_txt.py` **deliberately deletes the mark from its own source truth** — its `dropped_symbol`
step removes the WinAnsi reading of a ZapfDingbats appearance because "the glyph walk never sees
it (it is not page content)" — while its *word* truth (PyMuPDF) still contains it. So the
instrument asks for the word and forbids the character. That is a disagreement between two
instruments about whether a check mark is text, and it is not the writer's to settle, so the read
is behind `-Dp2w.tickmark=1` (default off, gate stays green) with the measurement recorded in the
code comment. **The tick is absent, the patch recovers it, and landing it needs a ruling on
`dropped_symbol` first.**

### 3b. "General" — the leading hypothesis, confirmed as a POSITION bug

The `category` ComboBox holds `/V (General)`; the page draws "Category" at x=48 and nothing else
on that line. The unpatched .txt carries it as **line 1 of the file**:

```
1| General
2|
3|           ADMISSION FORM
```

**Root cause, quoted** — `PdfToWord.readPage`, original lines 966-969:

```java
Para p = new Para();
p.runs.add(new Run(v, false, false, 11f));
p.top = 0;
```

`top = 0` is the top of the page. `TxtWriter.hoistLastPara` bails on it (`if (Float.isNaN(top) ||
top <= 0f) return blocks;`, original line 187) and the column order sorts it first. The paragraph
also has no `lines`, so `appendPara` writes it with **zero indent** — it has neither an x nor a y.

**Patch.** `Para` gains `txtX`/`txtY` (page space, read by `TxtWriter` only — `Para.top` could not
carry it because `DocxWriter` reads `top`), set from the widget's `/Rect`; `TxtWriter.paraTop`
orders by `txtY`; `appendPara` indents by `column(txtX, charW)`; and `placeAnchored` inserts the
paragraph at its own y among the page's blocks, because a page carrying a table is returned
unsorted by `pageOrderByColumn` and an answer added before the page's paragraphs otherwise stays
first.

**Proof.**

```
601_fillable_admission_form
  1| General                →   23|          Category
  …                              24|                                                      General
  verify_txt  7/12 applicable, 7 passed PASS  →  unchanged PASS
```

---

## 4. Account_Opening_Form_Fillable_filled — the 8 rows are PRESENT, at the head of the file

The unpatched .txt begins with the nine typed answers, in field order, unindented, above the
document's own title:

```
1| 12/01/2000      4| hsjw862            7| 726bwksii
2| jalapur         5| 8469164578494949   8| Gautam
3| 89              6| jsw246444946       9| 25/10/1999
4|                   ACCOUNT OPENING FORM FOR RESIDENT INDIVIDUAL (PART -I)
```

Same code path as §3b (`p.top = 0`, no x). After the patch each answer sits at its own field's
box — measured `/Rect [444.469 739.419 546.516 752.175]` → page top y = 841.89 − 752.175 = 89.7,
which is where the .txt now writes it — and the title is line 1 again.

```
12/01/2000  →  placed at y=89.7, x=444.5 (its field)     jalapur → x=68.8, y=117.3
verify_txt  10/12 applicable, 8 passed  FAIL → unchanged FAIL (t06, t09: pre-existing)
```

Residual, stated plainly: the answer is on its own .txt line rather than on the label's line. That
is the row-integrity class of §7, not this defect — the answer is at the field's row and its own
column, and every other row of this document (155 of 549) fails the same way for the same reason.

---

## 5. 041122-Account_Opening_Form — "Staģ PF NO." is present, in place, one character corrupt

**Not absent.** The row is in the unpatched .txt, at the right x and y:

```
183|  …(huge indent)…  Sta\uFFFD
184|  …(huge indent)…   PF NO.
```

**The glyph.** The content stream draws the word with the Identity-H font:

```
/C2_0 1 Tf  6 0 0 6 346.8984 641.041 Tm  <00DC00F700E40123> Tj
```

`00DC`→gid 220 `S`, `00F7`→247 `t`, `00E4`→228 `a`, `0123`→**291**. In the embedded subset
(`Effra-Regular`, `FontFile2` xref 135, 1225 glyphs) gid 291 is named `glyph00291` in `post`, has
no `cmap` entry, and the font carries **no `/ToUnicode`**. It is unnameable, and it is the `ff`
ligature — the document's own text proves it: `Diģerently` = Differently, `oģered` = offered,
`aģect` = affect, `eģected` = effected, `Staģ` = Staff (a bank form's "Staff PF No.").

**Why the reference says "ģ".** With Identity-H and no `/ToUnicode`, MuPDF falls back to treating
the CID as the codepoint: 0x0123 = **U+0123 = "ģ"**. The reference's character is the CID, not the
glyph. The engine emits U+FFFD for the same glyph — 127 of them in this document, exactly
`verify_txt`'s own `t06_encoding … txt=127`. Both decoders are guessing; neither has the
information.

**No writer patch is possible, and none is offered.** The character cannot be recovered from the
font's dictionaries (no ToUnicode, unnamed post entry, absent from cmap), so this is a
source-side naming gap — the same conclusion the repo reached on 30 Nov (`18-ANNOTATION-DOUBLE-
COUNT`, §6: "041122's t06 is a source-side limit, not a writer fault"). **The 8 absent rows here
are a one-character disagreement between two decoders, not lost text.**

**The leading hypothesis is refuted for this document: `041122-Account_Opening_Form` has zero
widgets.** Measured over all 9 pages: `sum(len(list(pg.widgets())) for pg in doc) == 0`.

---

## 6. Population: how many of the 236 share each cause

Census over all 244 corpus PDFs (PyMuPDF widget walk) and over all 244 baseline .txt files:

| cause | documents | evidence |
|:--|--:|:--|
| carries **any** form widget | **3** | 601 (2 ticks + 1 value), Account_fillable (5 ticks + 9 values), checkbox-acroform-08 (4 ticks + 2 values) |
| loses a row because a **widget value** is at the head of the file | **2** | 601, Account_fillable — both fixed by the `txtX/txtY` anchor |
| loses a row because a **tick** is unread | **2** (of those 3) | 601 (2 rows), Account_fillable (5 chars; no row moves) — needs `-Dp2w.tickmark=1` |
| **script marker on its own line** | **5** | journal + eq-display-02, eq-inline-01, eq-integral-04, eq-mixed-06 — the attach pass fires on these and nowhere else |
| **ligature glyph with no name** (U+FFFD) | **2** | exactly the two Account forms (127 and 127 characters) |

Corpus-wide row census, all 244 documents, 9 528 rows, before → after:

```
intact 5317 → 5325      reflowed 81 → 73      split 3794 → 3795
corrupted 214 → 214     absent 122 → 121
documents whose .txt changed at all: 9
```

**So the two families in the brief account for at most 4 of the 17 documents** (journal 3 rows +
601 2 rows, plus the Account forms' misplaced answers). The rest of the absent-row population is a
different cause, and it is identifiable: 21 documents carry at least one entirely-absent row, and
they are dominated by

```
19/423  Prakashan_Print_Fidelity_Handbook      11/22  77_arabic_rtl_document
15/19   script-kannada-05                       8/17   script-telugu-03
13/22   script-tamil-01                         7/23   script-gujarati-04
12/20   script-malayalam-06                     3/16   script-bengali-02
11/22   script-devanagari-heavy-08              2/18   script-mixed-indian-07
```

— i.e. the Indic-script and RTL documents, where the row differs from the .txt by a character
(`ವಿಳಾಾಸ:` vs the .txt's form, `தலை` `மை` split, `:` dropped in RTL). **Not forms, not
superscripts.** These patches touch none of them.

---

## 7. What is patched, what is not, and the gate

**Patched (2 files, 386 insertions):**

1. `PdfToWord.Para.txtX/txtY` + `formValuesOf(…, boxes, …)` + `readPage` — a hoisted `/V` carries
   the box it came from instead of `top = 0`.
2. `PdfToWord.pageDrawsInside` / `fieldTypeOf` / `drawnOnPage` + the appearance walk — a `/Btn`'s
   mark is read from the `/AS`-named `/AP /N` stream, snapped to the page's baseline, deduped, and
   skipped where the page already prints in the box. **Behind `-Dp2w.tickmark=1`.**
3. `PdfToWord.Para.lineRight` — each line's own right edge, for the .txt only.
4. `TxtWriter.placeAnchored` — an answer with no lines is written at its own y, not at the head.
5. `TxtWriter.attachScripts` + the override map — a raised marker is appended to the line it ends.

**Gate, 244 documents, base build vs patched build (`verify_txt.py`):**

```
PASS → FAIL : 0        FAIL → PASS : 0
documents whose .txt changed: 9
documents with one MORE failing check: 1   (eq-mixed-06, t04_structure line-count arithmetic)
documents with one FEWER failing check: 1  (eq-integral-04)
```

With `-Dp2w.tickmark=1` the delta is `601 PASS → FAIL (t12 +2)`, `Account_fillable 8 → 7 passed
(t12 +5)`, `checkbox-acroform-08 unchanged` — every added character is a tick.

**NOT patched, deliberately:** *rows on one line.* 3 794 of 9 528 rows (40 %) are split across
several .txt lines because the model keeps two cells on one baseline as two `Line`s and `TxtWriter`
writes each `Line` as its own line — `txt-rows.py` documents this class, and it is why the 601
tick sits on the line above its label rather than beside it, and why the anchored answers sit on
their own line. Joining same-baseline lines is a much larger change (155 of 549 rows in the
Account forms alone, and every one of them would move) and it was not attempted inside a fix
whose subject is absence.

---

## 8. Files

* `PATCH-widget-value-and-script-marker.diff` — the patch, `git diff` against HEAD.
* `601_fillable_admission_form.txt` — patched output, default flags ("General" at its field).
* `journal-2col-with-footnotes.txt` — patched output (`per cent.1`, `incorrectly.2`, `hard.3`).
* `Account_Opening_Form_Fillable_filled.txt` — patched output (title first, answers at their fields).

## Open questions

* Whether a checkbox tick is text. The writer can carry it (proved) and the row census wants it;
  `verify_txt.py`'s `dropped_symbol` step deliberately removes it from source truth, so landing it
  costs `t12_word_invention` one character per tick. That ruling is the corpus owner's, so the read
  ships behind `-Dp2w.tickmark=1`.
* The 13 other documents behind the parent's "17" are not identifiable from the two families here;
  my own census puts the absent-row population at 21 documents, dominated by the Indic/RTL set in
  §6. A name list from the parent's tool would let the same per-row method be applied to them.
