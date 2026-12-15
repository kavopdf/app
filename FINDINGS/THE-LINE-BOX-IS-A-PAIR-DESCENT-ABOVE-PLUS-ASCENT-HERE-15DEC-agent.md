# The line box is a PAIR — `descent(line above) + ascent(this line)` — and the writer charges one 1.15 em constant. 78_mixed_english_devanagari_line: LibreOffice 2 → 1 page, Google untouched by construction.

**15 Dec 2026 · measurement run · engine in the tree `512ec65` (`cfc62ded2403cb34` as the corpus build stamp) ·
one candidate patch built, measured on LibreOffice, and left **uncommitted** on branch
`fixer/78-mixed-line-height` · nothing pushed, nothing deleted, no check touched**

---

## 0. What this run was asked to find, and what it found

`78_mixed_english_devanagari_line` is the one LibreOffice page-count refusal that Google already renders
at its source count (1 page). It was refused 2 for 1 in LibreOffice on the engine in the tree, and the
earlier record said the model believed the page had 130 tw of slack while LibreOffice laid it 4.0 pt past
the paper.

The rule is a line-height rule and it is general:

> **The reader does not lay a line box; it lays a PAIR. The advance from one baseline to the next is
> `descent(all faces on the line above) + w:before + ascent(all faces on this line)`. When the two lines
> carry the same face that is the face's own box. When they carry DIFFERENT faces it is the UNION of the
> two — the taller ascent from one and the deeper descent from the other — and it is larger than either
> face's own box. `DocxWriter` charges one constant `AUTO_LINE_EM * size` (1.15 em) for every proportional
> line, so every mixed Latin/Devanagari line is charged 1.477 em as 1.15 em.**

Everything below is a measurement. Each number names the tool that produced it.

---

## 1. The measured per-line error, on this document

### 1.1 What the page drew

`PyMuPDF` `page.get_text("dict")` on `/scratch/work/p2w/corpus/78_mixed_english_devanagari_line.pdf`:

    page      1 page, A4, 595.30 x 841.89 pt
    baselines 21 distinct, every one 11.0 pt NotoSans / NotoSansDevanagari
              57.80  84.30 110.80 137.30 | 191.00 217.50 244.00 270.50 | 324.30 350.80 377.30
              403.80 | 457.50 484.00 510.50 537.00 | 590.80 617.30 643.80 | 697.50 724.00
    pitch     26.50 pt inside a block, 53.70 / 53.80 pt across a block gap - 21 lines, two values
    last ink  735.00  (baseline 724.00 + 11.0)

The emitted `w:sectPr` (`word/document.xml`) is `pgSz 11906x16838`, `pgMar top=1082 right=0 bottom=0
left=0` — so the text area runs to the paper's bottom edge at **841.89 pt**, and the source leaves
**106.89 pt** of paper under its last line.

### 1.2 What LibreOffice laid, on the engine in the tree

`soffice --headless --convert-to pdf`, page count by `PyMuPDF`: **2 pages for 1**. Page 1 holds 25 rows and
page 2 holds exactly one line (`कर्नाटक राज्य अनुवाद विभाग, बेंगलुरु ५६० ००९`, baseline 55.20).

    HEAD baselines, page 1
      55.20  83.40 111.60 139.80 | 195.20 223.40 251.60 279.80 | 335.30
      365.40 375.60 | 402.00 410.90 | 457.20 | 512.60 542.70 553.60 | 580.20 | 610.30 620.50
      678.80 707.00 737.10 746.10 | 804.30
    last ink 815.30

The pitch inside a Devanagari block is **28.20 pt against the source's 26.50** — **+1.70 pt on every
line**, and it is cumulative. Drift against the source, row by row (source baseline minus rendered
baseline, `PyMuPDF` on both files):

| source row | source y | LO y | LO − source |
|---|---|---|---|
| 1 कर्नाटक राज्य अनुवाद विभाग | 57.80 | 55.20 | −2.60 |
| 2 पावती संख्या … | 84.30 | 83.40 | −0.90 |
| 3 दिनांक: ०५ सितंबर २०२५ | 110.80 | 111.60 | +0.80 |
| 4 नाम: अनन्या रंगप्पा | 137.30 | 139.80 | +2.50 |
| 5 विवरण | 191.00 | 195.20 | +4.20 |
| 6 अनुवाद शुल्क … | 217.50 | 223.40 | +5.90 |
| 7 प्रमाणीकरण शुल्क … | 244.00 | 251.60 | +7.60 |
| 8 कुल राशि … | 270.50 | 279.80 | +9.30 |
| 9 अंग्रेजी और देवनागरी एक ही पंक्ति में | 324.30 | 335.30 | +11.00 |
| 10 Invoice No KTB . /2025/4471 | 350.80 | 365.40 | +14.60 |
| … | | | |
| 21 कर्नाटक राज्य अनुवाद विभाग, बेंगलुरु … | 724.00 | 804.30 (page 1) / 55.20 (page 2) | +80.30 / one sheet |

**+2.35 pt per line, cumulative**: the last line that stays on page 1 (`मुख्य अनुवादक`, source 697.50)
lands at 804.30 — **+106.80 pt** — and 106.80 pt against the 106.89 pt of paper the source left under its
own last line is the page break, to a fifth of a point.

### 1.3 Where the +2.35 pt comes from — the probe

A purpose-built probe document (`/scratch/work/probe/probe.docx`, built by
`/scratch/work/probe/mk.py`): one paragraph per line, 11 pt, `w:before="0" w:line="240"
w:lineRule="auto"`, rendered by `soffice --headless`, pitch read off the rendered baselines by `PyMuPDF`:

    line above / line          LO pitch   the pair it is made of
    Devanagari / Devanagari     14.30     0.408 + 0.896 = 1.304 em
    Latin      / Latin          15.00     0.293 + 1.069 = 1.362 em
    Devanagari / Latin          16.30     0.408 + 1.069 = 1.477 em
    Latin      / mixed          15.00     0.293 + 1.069 = 1.362 em
    mixed      / mixed          16.20     0.408 + 1.069 = 1.477 em
    mixed      / Devanagari     14.40     0.408 + 0.896 = 1.304 em

The two faces' own ascent/descent, from the files LibreOffice actually renders
(`fontTools`, hhea, unitsPerEm 1000):

    NotoSans-Regular            ascent 1.069  descent 0.293  box 1.362
    NotoSansDevanagari-Regular  ascent 0.896  descent 0.408  box 1.304

Every pitch above is `max(descent over the faces on the line above) + max(ascent over the faces on this
line)`, to within the 0.05 pt the render quantises to. The two faces' own boxes are 1.362 and 1.304 em;
**the mixed line's pair is 1.477 em — larger than either face's box**, because its ascent is the Latin
face's and its descent is the Devanagari one. That is the whole defect: it is not that the model's single
ratio is a little low, it is that **a mixed-script line's box is not any face's box and cannot be
represented by one ratio at all.**

**Every line on this document is 11 pt** (`<w:sz w:val="22"/>` on all 31 paragraphs, 11.0 pt on every
`PyMuPDF` span), so the size axis is fixed here and the error is entirely per-face. The rule is written in
em, but the model's charge is not: `w:line="240" w:lineRule="auto"` is a **fixed 12.00 pt** at every size,
so the error is `pair x size - 12.00 pt` and it grows with the type — the mixed line is 4.25 pt short at
11 pt, **7.20 pt at 13 pt**, and at 5 pt the same constant over-charges it by 4.63 pt. The size axis is
where this class gets worse, and 11 pt is the mild end of it.

The writer charges, on every one of these lines, `w:line="240" w:lineRule="auto"` and
`spacingTw()` reads `w:line` as twips: **12.00 pt**. So at 11 pt the model is short by

    pure Devanagari line   +2.30 pt        (14.30 − 12.00)
    pure Latin line        +3.00 pt        (15.00 − 12.00)
    mixed Latin/Devanagari  +4.20 pt        (16.20 − 12.00)   <- the worst case of the class
    transition into a Latin line from a Devanagari one  +4.30 pt (16.30 − 12.00)

and the two lines of this document that are mixed on one baseline measure exactly that: the advance into
`Invoice No KTB . /2025/4471` (para 9) is **+4.25 pt** and the advance into `Translator` (para 26) is
**+4.25 pt**, against the +2.35 pt of a single-face line.

### 1.4 The second class on the page: the 10 floored fragments

10 of the 31 paragraphs are continuation fragments written `w:line="13" w:lineRule="auto"` (the known
floored-line construct at `DocxWriter.java:313-318`). The model charges them `13/20 = 0.65 pt`;
LibreOffice clamps a proportional spacing at half a line and lays **8.9 to 10.9 pt** on this page
(measured advances: 10.20, 8.90, 10.90, 10.20, 9.00 — the fragments that share a baseline collapse onto
it, so they do not cost 7.16 each).

### 1.5 The three numbers in the brief are one arithmetic, and it reproduces

The landed LO-faithful page test (`loAutoDeficitTw`, `DocxWriter.java:868`, commit `ac47574e2`) computes,
per paragraph, `charge = round(max(line,120)/240 * em * size * 20)` and adds `charge − line`. Replicated
in Python over the emitted `word/document.xml` of the tree build:

    per floored fragment, 11 pt NotoSansDevanagari   charge 143 tw − line 13  = 130 tw  (6.50 pt)
    per proportional line,  11 pt NotoSansDevanagari charge 287 tw − line 240 =  47 tw  (2.35 pt)
    per proportional line,  11 pt NotoSans          charge 300 tw − line 240 =  60 tw  (3.00 pt)
    loDef[0] over the page = 2320 tw (116.0 pt), floored fragments = 10

    writtenTw (p2w.debugFlow, engine in the tree)   14386
    pageBudgetTw                                    16836
    loDebt = 14386 + 2320 − 16836                 =  −130 tw

**−130 tw is the "130 tw of slack"**, and **6.50 pt is the "≈6.6 pt"** — both are the floored fragment's
LO clamp, and the arm therefore does nothing, because its own debt is negative. What it is short by is the
difference between its per-face table and the pair:

* it reads **one** face per paragraph and takes the **last** `w:ascii` in the XML
  (`loAutoDeficitOfParagraph`, `DocxWriter.java:918-921`), so a mixed line is charged as its last face and
  not as the pair — 2.35 pt where the reader lays 4.25 pt;
* it charges the pair's worth per paragraph but the reader's advance depends on the line **above** it,
  which that function never looks at.

And the 4.0 pt: rewriting the emitted `word/document.xml` in the zip and re-rendering, the page turns over
to 1 sheet when the last paragraph's `w:before` comes down from 277 to 197 (**−80 tw = −4.0 pt**) and not
at 217 (−60 tw = −3.0 pt). So **LibreOffice needs 4.0 pt of the 106.8 pt the model is short, because the
model's own 106.89 pt of paper under the last line absorbs the rest.**

---

## 2. The general rule

> **A proportional line (`w:lineRule="auto"`) must be charged, and have removed from `w:before`, the box
> the reader will actually put back: `descent(line above) + ascent(this line)`, each taken as the maximum
> over the faces present on that line. Not one constant ratio of the size, and not one face's ratio.**

Two places in `DocxWriter.java`:

| where | what it says now | what it must say |
|---|---|---|
| `spacing()`, **`DocxWriter.java:309`** — `int boxTw = (int) Math.round(AUTO_LINE_EM * Math.max(1f, size) * TWIPS_PER_PT);` | the auto construct takes **1.15 em** out of `w:before` for every line, whatever faces are on it | take `prevDescEm + readerAscEm` em out, where both are maxima over the faces on the respective lines |
| `loAutoDeficitOfParagraph()`, **`DocxWriter.java:918-921`** (`face = …` — the last `w:ascii` scanned) and **`:933`** (`float em = loFaceEm(face)`) | the reader's box is one face's ratio, read off the last run of the paragraph | the same pair, over all faces on the paragraph **and on the paragraph before it** |

The existing `loFaceEm` table (`DocxWriter.java:951-963`) is the right measurement from the wrong side: it
holds each face's own box (ascent + descent + line gap) — 1.3036 for NotoSansDevanagari, 1.3636 for
NotoSans — and the probe in §1.3 confirms both. It cannot express a line that carries two faces, which is
why the pair has to be two numbers.

**Why this direction and not the whitespace shave:** `w:before` is charged 1:1 by LibreOffice, Word **and**
Google Docs, and the correction only ever **removes** from it — for the two faces measured here the pair is
1.189, 1.304, 1.362 or 1.477 em against the 1.15 em charged, so `w:before` falls by 0.039 to 0.327 em and
`w:line` does not move. A reader that honours `auto` therefore lays **less or the same**, never more, and
the line is put exactly on the pitch the page drew instead of 1.7–4.3 pt below it. That is the property the
refused `w:lineRule="exact"` arm (`THE-FLOORED-LINE-ARM-CLEARS-THREE-LO-REFUSALS-AND-MAKES-SIX-GOOGLE-ONES-15DEC-fixer.md`)
lacks: that arm moved points **between** readers. This one moves them out of the page in every reader.

---

## 3. The candidate patch, and what it measured

Branch `fixer/78-mixed-line-height`, **uncommitted**, engine rebuilt by
`bash tools/p2w-bench/build-engine.sh`. Three code changes (the full hunk set, comments omitted here, is
`git diff app/` in the sandbox):

```java
// 1. DocxWriter.java:294  measured per-face metrics (fontTools hhea + the probe in §1.3)
private static float faceAscEm(String face) {
    if (face == null) return -1f;
    switch (face) {
        case "NotoSans":           return 1.069f;
        case "NotoSansDevanagari": return 0.896f;
        default:                   return -1f;   // unmeasured: no claim, keep AUTO_LINE_EM
    }
}
private static float faceDescEm(String face) {   // 0.293f / 0.408f, same shape
    ...
}
private static float readerAscEm = -1f, readerDescEm = -1f;
private static float prevDescEm = -1f;

// 2. DocxWriter.java:325, new, once per flow line
private static void measureReaderLine(java.util.List<PdfToWord.Run> runs, boolean pageStart) {
    prevDescEm = pageStart ? -1f : readerDescEm;
    float asc = -1f, desc = -1f;
    for (PdfToWord.Run r : runs) {
        if (r == null || r.text == null || r.text.trim().isEmpty()) continue;
        String face = r.font == null ? "" : faceName(r.font);
        float a = faceAscEm(face), d = faceDescEm(face);
        if (a < 0f || d < 0f) { asc = -1f; desc = -1f; break; }   // one unmeasured face: no claim
        asc = Math.max(asc, a);
        desc = Math.max(desc, d);
    }
    readerAscEm = asc; readerDescEm = desc;
}
private static void forgetReaderLine() { readerAscEm = -1f; readerDescEm = -1f; prevDescEm = -1f; }

// 3. spacing(), the line that was DocxWriter.java:309 (now :412)
float boxEm = AUTO_LINE_EM;
if (readerAscEm >= 0f && readerDescEm >= 0f && prevDescEm >= 0f) boxEm = prevDescEm + readerAscEm;
int boxTw = (int) Math.round(boxEm * Math.max(1f, size) * TWIPS_PER_PT);

// 4. call site: flowFromBox (DocxWriter.java:6891), before the paragraph is written
boolean readerPageStart = ctx.newPage;
ctx.newPage = false;
measureReaderLine(b.runs, readerPageStart);

// 5. the tab-row writer (DocxWriter.java:5955) makes no claim
forgetReaderLine();
```

### 3.1 LibreOffice, on this document

    soffice --headless --convert-to pdf, page count by PyMuPDF
    78_mixed_english_devanagari_line   source 1   HEAD 2   patched 1      CLEARED

The patched page's baselines, `PyMuPDF`:

    55.20 81.70 108.20 134.70 | 188.40 214.90 241.40 267.90 | 321.70 351.80 362.00 | 384.80 393.70
    436.40 | 490.10 516.60 527.50 | 550.50 577.00 587.20 | 643.80 670.30 696.80 705.80 | 762.30 788.80
    last ink 799.80, against the paper's 841.89 -> 42.09 pt of paper to spare

**Every advance the page drew is now laid at the pitch the page drew**: 26.50, 26.50, 26.50, **53.70**,
26.50, 26.50, 26.50, **53.80**, … , 26.50, 26.50, 26.50 — the source's own 26.50 / 53.70 / 53.80, exactly,
on **every one of the 21 lines that is not preceded by a floored fragment** (the exceptions are listed in
§3.2). The page's whole offset is a constant −2.6 pt (the first line's placement, unchanged by
this patch).

What the emitted `w:before` did, paragraph by paragraph (`word/document.xml`, HEAD → patched):

    Devanagari line after a Devanagari line   277 -> 243   −34 tw  (1.70 pt = 1.304 − 1.15 em)
    Latin-only line after a Devanagari line   264 -> 192   −72 tw  (3.60 pt = 1.477 − 1.15 em)
    mixed line after a Devanagari line        277 -> 205   −72 tw  (3.60 pt = 1.477 − 1.15 em)
    floored fragments                           unchanged (the floor branch is not this arm)
    sum of w:before+w:line over the page       13304 -> 12430

### 3.2 The residual, named precisely

The patched page's last baseline is **788.80 against the source's 724.00 — +64.80 pt**, and every one of
the advances that is still off the source's pitch is an advance **immediately after a floored fragment**:

    321.70 -> 351.80  30.1  (source 26.5)   after the floor "में" on the same baseline
    351.80 -> 362.00  10.2  (source  0.0)   the floor itself
    384.80 -> 393.70   8.9  (source  0.0)   the four floors ":" "Rs" ". 4,200.00" "केवल …" collapsed
    516.60 -> 527.50  10.9  (source  0.0)   the floor "translation Hindi में।"
    577.00 -> 587.20  10.2  (source  0.0)   the floors "/8891" and "दिनांक …"
    696.80 -> 705.80   9.0  (source  0.0)   the floors ":" and "श्री एच. एस. प्रकाश …"

So the line-height rule is complete and the remaining **64.8 pt is entirely the floored-line class**, which
this patch deliberately does not touch: that class was proved structurally unfixable by any `w:lineRule`
value (the two renderers need opposite declarations) and its named arm is the **reader-side fragment
merge**, not a spacing token. The page has 42.09 pt of paper to spare with the fragments still on it, so
this document does not need that arm; a document with more fragments per page would.

One more, stated because it is the one line the document is named after: `Invoice No KTB . /2025/4471` is
written by the **tab-row** writer (`<w:tabs>` in its `w:pPr`), which the patch leaves on the constant box —
it still advances 30.1 pt where the page drew 26.5. Applying the pair there is not measured and is not
claimed here.

### 3.3 Google — not measured, and why that is not a gap in the argument

**Google was not measured by this run.** `gpage.py` uploads through a GitHub release and exports through
Drive, and this hour another process owns those calls; no Google number appears anywhere in this file.

What can be said without measuring it is a monotonicity argument, and it is checkable in the diff: the
patch changes only `w:before`, only downward, and only by `(pair − 1.15 em) × size`, with `w:line` left at
240. Google Docs charges `w:before + max((w:line/240)·lineHeight(face,size), 0.069·size)`
(`DocxWriter.java:198-205`), so it too lays less or the same and cannot gain a sheet. On this document
Google already renders 1 page, and a shorter page is still 1 page. That is an argument, not a measurement,
and the next run that owns the Drive calls must take the two Google counts before anything lands.

---

## 4. Blast radius, counted over all 244

Two full conversions of the corpus, `ConvertAll`, engine in the tree vs the patched engine, and a
`sha256` of `word/document.xml` per document:

    documents whose word/document.xml changed   2 of 244
        40_devanagari_shaping_font.docx
        78_mixed_english_devanagari_line.docx
    documents whose .txt changed                0 of 244
    parts other than word/document.xml that changed in any document   0
        (whole-file hashes differ for all 244 because the zip carries a build timestamp;
         per-part hashes are identical everywhere except the two document.xml above)

LibreOffice page counts, `soffice` + `PyMuPDF`, both arms on both changed documents:

    40_devanagari_shaping_font          source 1   HEAD 1   patched 1     same
    78_mixed_english_devanagari_line    source 1   HEAD 2   patched 1     CLEARED

The other 242 are byte-identical in `word/document.xml` and in the `.txt`, so their render is unchanged by
construction and was not re-rendered. The radius is this small because the face table holds only the two
faces measured by the probe; any document whose flow lines carry another face falls back to `AUTO_LINE_EM`
exactly as before.

---

## 5. What would refute it

1. **A Google count above the source's for either changed document.** The patch's only defence on the
   primary renderer is that it removes points from `w:before` and adds none. If `gpage.py` puts
   `40_devanagari_shaping_font` or `78_mixed_english_devanagari_line` at 2 sheets under the patch, the
   monotonicity argument is wrong somewhere in the auto construct and the arm is refused on the Google leg
   exactly as the `exact` arm was.
2. **A document that gets worse in LibreOffice under the patch.** Only two documents' bytes move, and both
   are measured above; a third one moving means the fallback for unmeasured faces is not airtight (for
   instance a run whose `faceName()` resolves into the table while the reader substitutes something else).
3. **A probe line whose pitch is not `max(descent above) + max(ascent here)`.** This is the rule's whole
   content. A face pair at another size, or a line carrying three faces, that lays a pitch this does not
   predict refutes the pair model — in particular if the reader lays the **max of the boxes** rather than
   the **union of ascent and descent** for some face combination, since those differ by construction
   (1.477 vs 1.362 em here).
4. **A `w:before` of zero or less on a line the pair would take below zero.** `b = before + line − box` is
   floored at zero by the existing branch (`if (b < 0) { lineOut = before+line; b = 0; }`), which puts the
   line into the floored class instead. If a page's tightest pitch is under the pair, the patch silently
   converts an auto line into a floored fragment and the reader clamps it — that would show as a *worse*
   LibreOffice page on a document whose lines are set tighter than 1.477 em. Not observed here: the
   smallest `before` after the patch on this document is 0 (the first line and the floors, both already
   zero).
5. **The per-document reading of the pair when the line above is in a table or an anchored box.** The patch
   resets `prevDescEm` only at a page start, so a line that follows a table is charged the descent of the
   last text line, not of the table's last row. A document whose page-break lands there is where that shows
   up; none in the two changed documents does.

---

## 6. What was measured, what was not

Measured, each by the tool named beside it:

* the source's 21 baselines, pitches and ink bottom (`PyMuPDF`, `get_text("dict")`);
* LibreOffice's baselines and page count on the tree engine and on the patched one (`soffice`, `PyMuPDF`);
* the six-line probe of the pair model at 11 pt, and the two faces' ascent/descent (`soffice`, `PyMuPDF`,
  `fontTools`);
* the per-paragraph advance error on this document, model vs reader (the emitted `w:before`/`w:line` read
  out of `word/document.xml`, against the rendered baselines);
* the replica of `loAutoDeficitOfParagraph` over the emitted body, and `loDebt = −130 tw` against
  `writtenTw = 14386` and `pageBudgetTw = 16836` (`p2w.debugFlow`);
* the 4.0 pt bisect on the emitted zip (`soffice`, `PyMuPDF`);
* the corpus diff, 244 of 244, and the LibreOffice page count of both changed documents.

Not measured:

* **Google, on either arm, for any document** — see §3.3. No Google number is quoted in this file.
* the pixel leg (`share@5px`) under the patch;
* LibreOffice page counts for the 242 documents whose bytes did not change (they are byte-identical in
  `word/document.xml`, which is the only part this patch can reach);
* the pair term on tab rows, on table-following lines, and on faces outside the two measured here.

Nothing was committed, nothing was pushed, nothing was deleted, no check or detector was touched, and the
engine in the tree is unchanged: the patch sits uncommitted on branch `fixer/78-mixed-line-height` and the
`out/` classes in the sandbox are the patched build.
