# The text-matrix size arm: fixes the 1 pt body, breaks the page count

**22 Dec 2026 · fixer run (03:05 slot) · Stage B · engine in the tree `bd92cc904b0c3beb` → arm `3052943124924784`**

Row: `regression:041122-Account_Opening_Form` (pending.py row 1, attempt **4 of 5**).
Every number below was printed by a tool in this run; nothing is remembered.

---

## 1. What was found, before any change

`041122-Account_Opening_Form` emits its whole body at **1 pt**. Measured on the committed corpus build:

```
041122-Account_Opening_Form        run sz: 1174 [('2', 1174)]
Account_Opening_Form_Fillable_filled run sz: 1189 [('2', 1167), ('14', 17), ('20', 5)]
52_one_cm_margin_wide_body         run sz: 38 [('17', 18), ('19', 12), ('18', 4), ('16', 2)]
```

`w:sz="2"` is 1 pt. 1174 of 1174 text runs. Corpus-wide this is **2 documents of 244**, both
`Account_Opening_Form` and `Account_Opening_Form_Fillable_filled`; every other document's dominant
`w:sz` is 13–22 (6.5–11 pt). The defect is real, it is bounded, and it is the row-1 document.

## 2. Why the size is 1 pt — MEASURED, not reasoned

`PdfToWord.java:2257-2258` (HEAD):

```java
g.sizePt = tp.getFontSizeInPt() > 0 ? tp.getFontSizeInPt() : tp.getFontSize();
g.size   = tp.getFontSize() > 0 ? tp.getFontSize() : tp.getFontSizeInPt();
```

A one-line debug print in that block, rebuilt, on the real corpus PDF:

```
DBG size: fs=1.0 inPt=6.0 trmY=6.0 sizePt=6.0 size=1.0     (x6, then the document)
```

The page sets `Tf 1.0` and carries the real size in the text matrix (`Tm 6 0 0 6 …`).
`getFontSize()` returns the **raw Tf operand, 1.0**; `getFontSizeInPt()` and `getYScale()` both
return the true drawn size, 6.0.

The emitted `w:sz` comes from `g.size`, not `g.sizePt` — `Line.size = g.size`
(`PdfToWord.java:4596`), then `new Run(text, bold, italic, size, …)` (`:5935`) and
`halfPointsDown(run.sizePt)` (`DocxWriter.java:7727`). So the run is written at 1 pt while the
geometry (`g.sizePt = 6.0`) is already correct. That is why the page count was right and the
text was tiny: **the layout was built at 6 pt and only the glyphs were shrunk.**

Is `getYScale()` a safe replacement for `getFontSize()` corpus-wide? Probed 60 documents,
page 1 of each, every distinct `(fs, inPt, trmY)` triple:

```
01_stamp_rotated_15deg_upright  fs=8.500  inPt=8.000  trmY=8.500
01_stamp_rotated_15deg_upright  fs=10.500 inPt=10.000 trmY=10.500
13_stamp_non_english            fs=12.500 inPt=12.000 trmY=12.500
041122-Account_Opening_Form     fs=1.000  inPt=6.000  trmY=6.000
```

`trmY` equals `getFontSize()` everywhere `getFontSize()` is right, including the half-point sizes
(8.5, 7.5, 10.5, 12.5 — so `inPt` **is** the rounded value the code comment at `:2251` says it is,
and the comment is correct). `getYScale()` is the unrounded size and the true size.

## 3. The arm

```java
g.size = tp.getYScale() > 0 ? tp.getYScale()
        : (tp.getFontSize() > 0 ? tp.getFontSize() : tp.getFontSizeInPt());
```

Built (`build-engine.sh`), corpus converted (`corpus-convert.py --force -j 4`, 244 documents,
4.0 min, engine `3052943124924784`).

## 4. Blast radius — the docx half

`word/document.xml` sha256 for all 244, before vs after:

```
documents whose word/document.xml changed: 17
  041122-Account_Opening_Form, Account_Opening_Form_Fillable_filled,
  05_round_company_seal_curved_text, 08_two_overlapping_stamps, 13_stamp_non_english,
  14_stamp_chars_positioned_td, 305_vaccination_certificate, 312_affidavit_stamp_paper,
  318_court_summons_form, 344_customs_declaration, 352_certificate_ornate_border,
  371_experience_certificate, 38_faux_bold_italic_synthesised, 411_nested_xobject_transforms,
  60_page_border, Prakashan_Print_Fidelity_Handbook, very-long-single-column-table
```

**227 of 244 are byte-identical**, so they cannot move under any renderer. Only the 17 need measuring.

## 5. The 17, measured on LibreOffice through ONE instrument

Both legs rendered with the same `soffice` on this pod (`--headless`, own profile) and scored with
`verify_google.py` (42 checks). Comparing the patched leg against a store built on a *different*
`soffice` invocation is not valid — that comparison produced 46 phantom "regressions", almost all
`54_image_dpi` and `35_rotation`, which no font-size change can cause. The control below is
same-instrument, HEAD vs arm.

| document | HEAD | arm | fixed | new failure |
|---|---|---|---|---|
| `38_faux_bold_italic_synthesised` | 38 | **42** | 04, 18, 59, 60 | — |
| `05_round_company_seal_curved_text` | 40 | **41** | 60 | — |
| `08_two_overlapping_stamps` | 40 | **41** | 18 | — |
| `14_stamp_chars_positioned_td` | 40 | **41** | 18 | — |
| `60_page_border` | 40 | **41** | 60 | — |
| `Prakashan_Print_Fidelity_Handbook` | 24 | **37** | 14 checks | 61_blank_not_filled |
| `041122-Account_Opening_Form` | 26 | 27 | 10, 23, 25, 34a, 42 | **01_page_count**, 14, 32, 55 |
| `Account_Opening_Form_Fillable_filled` | 26 | 26 | 10, 23, 34a, 42 | **01_page_count**, 14, 32, 55 |
| `352_certificate_ornate_border` | 39 | 38 | — | 26_text_overlap |
| `411_nested_xobject_transforms` | 38 | 37 | — | 34a_span_size_match |
| 7 others | — | — | — | — (verdict identical) |

**5 better / 5 worse / 7 unchanged.**

## 6. Why it is refuted — the page count, and it is the row's own document

```
041122-Account_Opening_Form           pages src=9  head=9  after=11
Account_Opening_Form_Fillable_filled  pages src=9  head=9  after=11
```

The 1 pt body was the *only* reason the page count was right. The layout model is already 6 pt
(`g.sizePt`), the page's own baselines place the lines, and 1 pt glyphs sit inside that model
without overflowing. Draw the glyphs at the size the page actually names and the document runs
**2 pages long** — a page-count refusal, on the primary renderer, on the document the row exists
for. `regress.py` refuses a change that makes a document refused that was not refused before
(29179b1d2), and Stage A forbids adding a refusal. This arm adds two.

It also makes two documents lose one check each (`352_certificate_ornate_border`,
`411_nested_xobject_transforms`), so even the narrowed "skip the Tf=1.0 case" version — which would
leave the account forms at 1 pt — is still a trade, not a fix.

## 7. What this establishes for the next run

1. **The 1 pt body is real and it is 2 documents**, not a corpus-wide defect. Do not go looking for
   it elsewhere; 242 of 244 emit sane sizes.
2. **The size is not the only thing that has to move.** The line model is 6 pt already. Fixing the
   glyph size without re-fitting the line box / row height makes the document 2 pages long. The arm
   to try next is size **plus** the line geometry in one change — `Line.bottom = g.py + g.size`
   (`:4603`) and the row pitch — measured on the page count first, because the page count is what
   decides it.
3. **`getYScale()` is the correct size expression** and it is free on 227 documents. Whatever is
   tried on those 2 forms, this is the size term to use, not `getFontSize()`.
4. **`Prakashan_Print_Fidelity_Handbook` 24 → 37** is the largest single-document move found in this
   run, and it is blocked only by `61_blank_not_filled`. That document is worth an arm of its own:
   the same size term, and find what fills a blank that is now empty.
5. **Instrument discipline.** The committed `benchmarks/gverify-lo` rows were rendered by a different
   `soffice` invocation than a plain `--headless --convert-to pdf` on this pod; diffing against them
   invents `54_image_dpi` and `35_rotation` failures on documents whose bytes never changed. Any
   before/after must be same-instrument, and the byte-identical argument is stronger than re-rendering.

## 8. Tree state

`PdfToWord.java` is back at HEAD. The engine, the corpus cache and the store are on
`bd92cc904b0c3beb`, so no number in `BASELINE.md` is describing a tree that no longer exists.
The arm is recorded as attempt 4 of 5 on `regression:041122-Account_Opening_Form`, outcome refuted.
