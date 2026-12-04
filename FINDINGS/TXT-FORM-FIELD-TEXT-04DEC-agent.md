# Text in form fields and superscripts dropped by the .txt writer — proven, patched, measured

Engine: `kavopdf/app` @ `b94a002` (public clone), PDFBox-Android 2.0.27.0, JDK 17.
Build: `bash tools/p2w-bench/build-engine.sh` (35 s). Converter: `tools/engine-verify/ConvertOne`.
Both `.txt` files supplied reproduce **byte-identically** from the unpatched engine, so every
number below is measured on the same code the brief measured.

Reference for every count: PyMuPDF `page.get_text()`, whitespace-normalised, non-empty lines.
`absent` = a reference line with no matching line in the `.txt`. This reproduces the brief's own
absent counts exactly (601: 2; journal: 3), so it is the same measurement even where the
denominator differs (the brief's 20/60 vs my 23/69 are segmentation choices, the absences match
one for one).

## Verdict up front

| Document | Brief's hypothesis | Proven cause | Status |
|---|---|---|---|
| `601_fillable_admission_form` | text in a form field | **correct** — the tick glyph lives only in the widget's `/AP /N` state stream, which `readAnnotationAppearances` skips twice | **fixed** |
| `journal-2col-with-footnotes` | (not a form) | **superscript baseline** — the raised footnote marker is clustered onto a line of its own by `toLines` | **fixed** |
| `041122-Account_Opening_Form` | text in a form field | **refuted** — the file has **0 widgets** and is not a form (`is_form_pdf` 0); it loses the same 114 rows as its fillable sibling because 113 of them contain a glyph the engine maps to **U+FFFD** ("Sta\uFFFD" where the page draws "Staģ") | not this defect |
| `Account_Opening_Form_Fillable_filled` | text in a form field | **refuted as a form-field loss** — 352 widgets, but only 14 hold a value and every value is already in the `.txt`; its 114 absent rows are the same 127 U+FFFD characters, character for character identical to the non-fillable 041122 | not this defect |

The hypothesis is right for one of the two forms and wrong for the other two documents. Being a
fillable form is not what loses the rows — a widget's *value* was already being read.

---

## 1. `601_fillable_admission_form` — a tick is not in the page, and two guards drop it

**The text is not in the content stream.** The page's 2 911-byte content stream draws 20 text
objects and four `9x9 re` checkbox squares; it contains no ZapfDingbats font and no tick
(`page.get_fonts()` lists only `hebo` and `helv`).

**The text is in the widget.** `page.widgets()` lists 11 fields. The two ticked ones:

```
enclosed_1  CheckBox  V='Yes'  /AS /Yes  /Rect [48 506 57 515]
            /AP << /N << /Off 49 0 R  /Yes 51 0 R >> >>
xref 51     /Type/XObject /Subtype/Form /BBox[0 0 9 9] /Resources<</Font<</ZaDb 50 0 R>>>>
            stream:  q 0 w BT 0 g .9 1.7999992 Td /ZaDb 9 Tf (3) Tj ET Q
```

`(3)` in ZapfDingbats is the check mark. `/Off` (xref 49) is `q 0 w Q` — empty. So the only copy of
the mark is the `/Yes` state's appearance stream, and the reference extractor reads it: PyMuPDF
puts `'3'`, `'3'` on the page; `pdftotext -layout` puts `3   Class X marksheet` on one row.

**The code path that drops it — three independent guards, any one of which is fatal.**

`PdfToWord.readAnnotationAppearances` (pre-patch, `PdfToWord.java:2324-2332`):

```java
// A widget's appearance is the field's /V, and that is already painted onto
// the page by paintField; reading it again would draw the answer twice.
if (ann.isHidden() || ann instanceof PDAnnotationWidget) continue;      // (1)
PDAppearanceEntry entry = apd.getNormalAppearance();
if (entry == null || !entry.isStream()) continue;   // a state dictionary   (2)
```

1. `ann instanceof PDAnnotationWidget` — every widget is skipped before its appearance is looked
   at.
2. Even without that, a checkbox's `/N` is a **state dictionary**, not a stream, so
   `!entry.isStream()` drops it too.
3. `widgetValue()` (`PdfToWord.java:2655`) returns `null` for `Btn` by design — its own comment
   says so: *"the two tick marks (ZapfDingbats "3", the check glyph) still did not arrive at all.
   A box that is on says nothing a reader can read"*. So `annotationTextOf()` and
   `formValuesOf()` contribute nothing either.

The claim in guard (1) — that the value is "already painted onto the page by `paintField`" — is
false for the converter: `paintField` is the *form-filling* path, and the page model never
receives the field's text at its position. That is visible in the unpatched `.txt`: the combo
box's value `General` is present, but hoisted to **line 1**, above the letterhead, instead of on
the `Category` row.

## 2. `journal-2col-with-footnotes` — a superscript is a line, and `toLines` is a baseline test

Not a form (`is_form_pdf` 0, 0 widgets). The three absent rows are `…71.4 per cent.1`,
`…converted incorrectly.2`, `…even where it is hard.3`. The digits **are** in the `.txt`, on three
rows of their own:

```
<                                         1
<          accuracy fell from 96.1 per cent to 71.4 per cent.
---
>          accuracy fell from 96.1 per cent to 71.4 per cent.1
```

Geometry, from `get_text("dict")`:

```
body   'accuracy fell from 96.1 per cent to 71.4 per cent.'  size 8.90  origin y 184.59
super  '1'                                                   size 7.12  origin y 180.14   (raised 4.45 pt)
```

`PdfToWord.toLines` (`PdfToWord.java:3849`) clusters strictly by baseline:

```java
float tol = Math.max(0.9f, g.size * 0.18f);          // 1.60 pt at 8.9 pt
if (current == null || Math.abs(g.y - prevY) > tol) { current = new Line(); ... }
```

4.45 pt clears 1.60 pt, so the marker becomes its own `Line`, its own `Para`, its own `.txt` row.
The tolerance is deliberately tight — the comment records that 30 % "merged a superscript with its
body" — so this is a known trade, and the cost is exactly these three rows.

This is the same defect `attachMarks()` already fixes for combining marks ("A baseline that holds
nothing but vowel signs is not a line of text").

---

## 3. The patch (one file, `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java`)

`/scratch/output/form-field-text.patch`. Three changes.

**(a) Read a widget's appearance when, and only when, the value path has nothing to write**
(`readAnnotationAppearances`, now line 2326-2352). A text field keeps the old behaviour — its `/V`
is text and is already written, so its appearance is still skipped and nothing is doubled. A
button's `/V` is a *state name*, `widgetValue()` returns `null`, so its appearance is read.

**(b) Resolve the state dictionary** — new `stateAppearanceOf()` (line 2483). `/AS` names the
state the reader sees (`/Yes`), falling back to `/V`; the stream for that state is drawn. The
`/Off` stream is empty, so an unticked box still contributes nothing.

**(c) Snap the mark onto the row it annotates** (line 2415). A tick glyph is set to fill a 9×9 pt
box, so its baseline is 1.8 pt above the 8 pt label beside it. Read literally that is a row of its
own, and two of them took the page's line-pitch estimate from 22 pt to under 3 pt — the `.txt`
went from 51 lines to 188, with blank runs of eight lines between every field. The mark now takes
the baseline of the nearest text already read on the page when one stands within a quarter of an
em. This is asked **only of a widget's own appearance**, so a stamp, a note or a free-text box
keeps the coordinates its appearance draws.

**(d) `attachSuperscripts()`** (line 4234, called at 4134) — puts a raised, smaller, narrow run
back onto the line it marks, exactly as `attachMarks()` does for combining marks. Three geometric
guards: at most 90 % of the host's size; raised by more than 0.2 pt and at most 55 % of the host's
size (ordinary leading is ~1.2 em, so a real separate line never qualifies); narrow (≤ 4 em and
≤ half the host's width) and standing on the host's own extent. A run that qualifies for nothing
is **kept** as its own line, never deleted.

---

## 4. Proof

### The two documents

```
601_fillable_admission_form   before 21/23   after 23/23   (absent: '3', '3' -> none)
journal-2col-with-footnotes   before 66/69   after 69/69   (absent: the three superscript rows -> none)

--- 601 diff (whole file) ---
31a32
>           3
33a35
>           3

--- journal diff (whole file) ---
27,28c27,28
<                                          1
<          accuracy fell from 96.1 per cent to 71.4 per cent.
---
>          accuracy fell from 96.1 per cent to 71.4 per cent.1
61,62c61,62 …  96,97c96,97 …   (the same, for markers 2 and 3)
```

The `.docx` changed too, and correctly — it is the same glyph list:

```
before   ...Documents enclosedClass X marksheetClass XII m...
after    ...Documents enclosed3 Class X marksheet3 Class XII...
before   ...from 96.1 per cent to 71.4 per cent. while they gen...
after    ...from 96.1 per cent to 71.4 per cent.1 while they ge...
```

Note on the `.txt` rendering of the tick: it lands on the label's **row** in the model (the `.docx`
shows `3 Class X marksheet`), but `TxtWriter` writes each line of a row as its own `.txt` row, so
the `.txt` reads

```
          3
            Class X marksheet
```

which is what `pdftotext` (without `-layout`) and PyMuPDF both produce. Only `pdftotext -layout`
joins them into `3   Class X marksheet`. Changing that is a `TxtWriter` layout decision, not a text
loss, and was left alone.

### Nothing else regressed — measured over every PDF in the repo

Corpus available in this sandbox: 70 PDFs (2 sent + 3 real-world + 43 `fixtures/torture` + 22
`fixtures/gaps`), 65 of which open; 13 refuse to load identically before and after. Baseline and
patched engines were built separately from a pristine copy of the tree, and both corpora converted
with `ConvertOne`:

```
scorable documents: 56
  identical absent-line count: 54
  improved:                     2   (601: 2->0, journal: 3->0)
  worse:                        0
  .txt files whose BYTES changed: 2   (exactly the two targets)
  .docx word/document.xml changed: 2  (exactly the two targets)
```

So 54 of 56 documents produced a byte-identical `.txt`, and no document's `.docx` content moved
except the two being fixed. `311_fir_police_form`, the only other real form in the tree, has **no
widgets at all** and its one absent row (`12/3, 4th Cross, Kadugodi, Bengaluru 560067`, wrapped in
the `.txt`) is unchanged by the patch — a different defect.

---

## 5. How many of the 213 documents?

**Not measurable here** — the 213-document corpus is not in this sandbox, and the local 56 are
mostly synthetic torture fixtures, so any ratio from them is not a rate for the corpus. What can
be stated with evidence:

* **The brief's own count is the floor: 4 of 213 (1.9 %) lose whole rows, and this patch closes 1
  of them outright** (`601`). The second form in that list, `Account_Opening_Form_Fillable_filled`,
  is **not** this defect — its rows are lost to U+FFFD, not to a widget (section 0).
* **The class is narrower than "forms are common".** A form loses nothing from its text fields —
  `/V` was already read and written. It loses text only when a **widget's selected state stream
  draws a glyph**: a ticked checkbox, a selected radio button, or a push button whose caption is
  in the appearance. On the local set that is 1 document in 65 (601 draws `(3)` twice; the 50 other
  widget-bearing files draw nothing in their selected state).
* **A form can be a form without AcroForm widgets.** `311_fir_police_form` is a scanned/printed
  form with zero widgets; `041122-Account_Opening_Form` is a "form" with zero widgets. So
  "fillable" is the thing to count, not "form" — and the only fillable form in the tree besides
  601 that carries a state-drawing widget is none.
* **After the patch the class is closed by construction**: the writer now reads every appearance a
  viewer paints, so a document cannot lose a mark that a viewer draws. A census is no longer
  needed to keep it from regressing.

An honest number for the corpus therefore needs one command against the 213 (see Open questions).

---

## 6. Reproduce

```
cd tools/engine-verify
java -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
     ConvertOne /scratch/input/601_fillable_admission_form.pdf /scratch/work/after
diff /scratch/input/601_fillable_admission_form.txt /scratch/work/after/601_fillable_admission_form.txt
```

Delivered alongside this note: `form-field-text.patch`, and the two fixed `.txt` files.

## Open questions

* **The 213-document corpus is not in this sandbox**, so the corpus-wide count of documents with a
  state-drawing widget is not stated rather than guessed. The census is one pass:
  `for each pdf: any(page.widgets()) where the /AP /N stream named by /AS draws a Tj`.
* **The U+FFFD family** (127 characters in each Account_Opening document, 113 of 114 absent rows)
  is a character-mapping defect, not this one. It needs its own fix; it is untouched here.
* **`.txt` row-joining for a row's fields** (`TxtWriter` writes each line of a row on its own row,
  so a tick and its label are two `.txt` rows where `pdftotext -layout` writes one). A layout
  decision for whoever owns `TxtWriter`; the words are all present either way.
