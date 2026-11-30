# The .txt tail is two PdfToWord defects, and the docx restamp is 213-from-zero on a cold pod

Measured 30 Nov, slot 14:17 IST, engine `94a1bbbf417eb7d0`, gate PASS on the tree as it stands.
Nothing was landed. What follows is the measurement, so the next run starts from a number and not
from a guess.

## 1. The five .txt failures are all model-side, so no TxtWriter change can clear one

`tools/p2w-bench/txt/RANKING-TXT.csv`, 209 of 214 clean, read here and re-derived with
`verify_txt.compare()` on the converted corpus:

| document | failing checks | what the characters are |
|:--|:--|:--|
| `041122-Account_Opening_Form` | t06_encoding, t09_page_furniture, t12_word_invention | t12: 14 chars |
| `Account_Opening_Form_Fillable_filled` | t06_encoding, t09_page_furniture, t12_word_invention | t12: 14 chars, the same 14 |
| `600_reviewed_invoice_with_annotations` | t12_word_invention | t12: 83 chars |
| `601_fillable_admission_form` | t01_word_accuracy | t01 97.6 %, the word `3` missing **twice** |
| `Prakashan_Print_Fidelity_Handbook` | t01, t03_symbols, t07_symbol_counts, t12 | t12: many |

Every one of these is a defect in the `Para` model that `PdfToWord.convert()` builds, not in the
writer that prints it. `TxtWriter.java` is the one file excluded from the docx fingerprint
(`regress.py:105 DOCX_EXCLUDES = ("TxtWriter.java",)`), so it is the only cheap door left - and it
does not reach any of these five.

The two that are one check away from clean are both **appearance-stream text**:

* **`601`** - the two missing characters are ZapfDingbats `3` (the tick glyph) at
  `(48.9, 326.5)` and `(48.9, 346.5)`, drawn by two `Btn` widgets whose `/V` is `Yes`. `PdfToWord`
  already says so in its own comment at line 2564: *"the two tick marks (ZapfDingbats "3", the check
  glyph) still did not arrive at all"*. `widgetValue()` returns `null` for `Btn` by design and
  nothing else reads the widget's `/AP /N`. So the page's ink is lost and the `.txt` is two
  characters short.
* **`600`** - measured, patched and reverted this run (see §2).

## 2. The annotation double-draw, measured before and after

`PdfToWord.java:956` walks `annotationRuns(pdPage)` and guards only against the string already
being in the page's own text layer. The loop two lines above it - the form-value loop - also calls
`drawnByAppearance(apDrawn, v)`, because `readAnnotationAppearances()` has already put what the
annotation's `/AP /N` draws onto the page. The annotation-run loop is missing that guard, so a
`/FreeText` box arrives twice.

Patch: `PATCHES/ANNOTATION-AP-GUARD-30NOV.patch` (21 lines, one guard plus its note). Built in 36 s,
converted through `ConvertOne`, scored with the committed `verify_txt.compare()`:

| | t12 invented chars | .txt md5 |
|:--|:--|:--|
| before | **83** | `d393e04c85c11c030c049ca68014fb61` |
| after | **30** | `31feedd9659154a1e7d1528f9677a8b1` |

The 53 characters removed are exactly the sentence `Checked against PO 4471. Quantity on line 3
raised from 20 to 25.`, which the page draws once through the `/AP /N` and which the annotation loop
appended a second time. **The patch is correct and it is not sufficient**: `600` stays open at 30
characters, and those 30 are a different thing - see §3.

## 3. What the last 30 characters are, and why they need a ruling, not a patch

After the guard, the `.txt` still carries, at lines 1-2 of the page:

```
Rate for HSN 8536 confirmed with PO.
Approved
```

`Rate for HSN 8536 confirmed with PO.` is the `/Contents` of a `/Text` (sticky-note) annotation. Its
appearance stream draws an **icon**, not words. The writer hoists the `/Contents` to the top of the
page as a body paragraph, so the `.txt` contains a sentence the page never drew, and `t12` counts
every character of it.

There are two ways to make `600` clean and they are not the same decision:

1. **Stop hoisting a `/Contents` that the annotation's own appearance does not draw.** `600` becomes
   clean. The reviewer's note is gone from the `.txt` and from the `.docx`.
2. **Teach `verify_txt._src_text()` to read `/Text` `/Contents`** so the reference side contains the
   words the document actually carries. `600` becomes clean without losing content, but it changes
   the instrument that grades 214 documents, and every `.txt` number would then need re-scoring
   (`restamp_txt.py`, which works).

This run did not choose. Deleting a reviewer's comment to satisfy a character count is a product
decision, not a bug fix, and the brief's rule is that a document matches **its original** - the
original does hold that sentence, in the annotation. Recorded for the classifier: `600` needs
ruling (1) or (2), and whichever is chosen, the guard in §2 is a prerequisite for both.

## 4. The docx wall, quantified on a cold pod

The gate's second leg is a **global** engine fingerprint (`regress.py:108 engine_fingerprint`, one
sha256 over every `engine/*.java` minus `TxtWriter.java` for the docx table), and `RANKING.csv`
carries no per-row engine id (`engine` column absent; 213 rows, 0 blank). So a change to
`PdfToWord.java` invalidates **all 213** rows, not the ones whose bytes moved.

On this pod, `/scratch/work/p2w/dist2` holds **0 of 214** per-document measurement files: the
measurement state does not travel between pods, only the published table does. A restamp is
therefore 214 conversions (~10 min, `corpus-slice.py`) plus 213 measurements from zero, and the
29 Nov measurement of a full pass was **54 minutes**. That is more than the slot has left after the
diagnosis, so `PATCHES/ANNOTATION-AP-GUARD-30NOV.patch` stays a lead: measured on its document,
priced at one restamp.

## 5. `P2W-COMPLETE-213-30NOV.patch` does not rescue a short window - measured

The patch exists (written by an agent, never applied) and it applies cleanly and compiles. Its
stated claim is that a chunk whose `prerender()` spends the whole window then measures nothing, so
a document soffice will not render keeps the corpus at 204 of 213 for ever.

A/B on the real `run()` loop, one document (`01_stamp_rotated_15deg_upright`), fresh `PRE` and
`DIST`, driven through `benchmarks/p2w.py` itself:

* **neutrality, proven.** Patched and unpatched produce a **byte-identical** result file -
  `md5 f4faae76c2b0e9a34ddccf03237146f6` both - `share5 0.0`, `n 68963`, 13 s each. The patch
  changes no number for a document that renders.
* **the rescue, not proven.** With a two-document corpus where one `.docx` is deliberately
  unrenderable, a **60 s** budget measures **0 of 2 on the patched code** - `prerender()` now stops
  at 65 % of the window, and the loop's own `end - 25` guard then refuses to start the one document
  that did render. At 150 s the probe did not finish inside one call. So the patch's headline
  number is **unmeasured**, and the 25 s start-guard, not the prerender share, is what binds on a
  short window. Anyone who lands this patch expecting 204 -> 213 on a 150 s window should measure
  that first.

Nothing was deleted, no probe document was pushed to Drive, and the engine tree is back at
`94a1bbbf417eb7d0` with the gate PASSing.
