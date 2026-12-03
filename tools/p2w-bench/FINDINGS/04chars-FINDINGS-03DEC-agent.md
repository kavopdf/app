# `04_chars_missing` — the 67, split into genuine loss and instrument fault

**3 Dec 2026. Read-only census at HEAD `b5ee7c2`, engine `e2e92d44fae74de4`.** No engine file touched, no
check edited, nothing deleted, nothing committed. Every number below was produced in this run from the
244-document corpus, from `.docx` files built by the engine at HEAD, from the corpus PDFs, and from the
two committed stores (`benchmarks/gverify/*.json`, `benchmarks/gverify-lo/*.json`).

---

## 0. Bottom line

| | answer |
|---|---|
| documents failing `04_chars_missing` | **67 of 236 scored** (8 `page_count_refused`) |
| **genuine character loss** — a character a reader sees once on the source page that the engine's `.docx` does not carry | **0 documents** |
| characters absent from the `.docx` at all | **9**, in 4 documents — every one of the 9 is a *second copy* of a glyph the page draws twice, or a form-widget appearance glyph. Not one is content (§6) |
| **instrument fault** — the `.docx` carries every character and `04` charges it anyway | **67 of 67**, in three proved mechanisms (§3–§5) and one open one (§7) |
| the largest single mechanism | **shape text**: 45 documents, **12,228 characters inside `<w:txbxContent>`**. It is a **perfect separator** at HEAD: 45 of 45 documents that carry shape text fail `04`; **0** of the 169 that pass carry any |
| the check's own fault | `04` compares the **source PDF's text layer** against **Google's exported text layer** and charges the engine. It is the only text-fidelity number the pipeline has, and it answers a question the document cannot be asked. The correct rule is a three-way comparison — §8, with the exact diff |

Two things the brief asked for, answered plainly:

* **"root cause of the genuine half"** — there is no genuine half. The nearest thing to one is 9 characters
  in 4 documents, and §6 shows each of the 9 is a duplicate glyph or a widget appearance. I will not
  invent an engine bug to fill the bucket.
* **"which documents would be fixed by which change"** — §9. No single change fixes all 45 shape-text
  documents: the flag that owns 7 of them (`p2w.zganchor=false`) frees **5,617 characters with zero
  character change**; the other 38 carry **6,611 characters** in boxes the writer must keep (stamps,
  boxed tables, rotated labels).

---

## 1. What was measured, and on what

```
bash tools/p2w-bench/corpus-fetch.sh          # 244 PDFs, 0 missing
bash tools/p2w-bench/build-engine.sh          # engine built (36 s)
java ConvertAll /scratch/work/p2w/corpus /scratch/work/out     # 244 .docx, 0 failed
python3 regress.engine_fingerprint("docx")    # e2e92d44fae74de4
```

`e2e92d44fae74de4` is the `engine` stamp on **all 236** scored rows of `benchmarks/gverify/*.json`, so the
`.docx` files counted here are the ones those Google verdicts describe. `benchmarks/gverify-lo/*.json` is
stamped with the same engine and carries **per-check numbers** (the Google store carries pass/fail only) —
that is the LibreOffice render of the same `.docx`, used below as a second importer, never as the truth.

**The unit.** `04` counts characters (`verify_google.py:5037-5040`):

```python
s_chars      = collections.Counter(norm_text(s_text))     # source PDF, via runs()
g_char_count = collections.Counter(norm_text(g_text))     # Google's exported PDF, via runs()
chars_missing = s_chars - g_char_count
checks["04_chars_missing"] = (0, sum(chars_missing.values()), not chars_missing)
```

`norm_text` (`verify_google.py:351`) strips whitespace, C0 and `U+200B`. **It counts glyph instances, not
characters.** That distinction turns out to be the whole of §4.

**The docx side.** `word/document.xml`, every `<w:t>`, split into those inside `<w:txbxContent>` and those
outside, both normalised with the check's own `norm_text`. `04` never reads the `.docx` for text:
`compare(src, gd, docx_path)` receives it and uses it for other checks only (`grep -c txbxContent
verify_google.py` = 0).

---

## 2. The split

| bucket | documents | characters | what it is |
|---|---:|---:|---|
| **A — shape text** | **45** | **12,228 inside `<w:txbxContent>`** | The characters are in the `.docx`, inside an anchored DrawingML shape. Google imports a shape as a picture; the characters are ink, not text. `04` reads only the text layer. §3 |
| **B — the source text layer over-reports** | **5** | **181 duplicated glyph instances** | The source PDF draws one glyph twice at one point (faux-bold double draw) or draws one Indic mark as two component glyphs. `04` counts both copies as two characters. §4 |
| **C — character substitution** | **3** | **14** | The engine wrote the *correct* character (`∫ ∑ √`) where the source's font `ToUnicode` lies (`CMEX10` `Z`/`X`/`p`). A multiset test cannot tell substitution from loss. §5 |
| **D — absent from the `.docx`** | **4** | **9** | The only characters that are not in the file. §6 shows all 9 are duplicate glyph copies or widget appearance glyphs. |
| **E — not attributable here** | **12** | — | The `.docx` is complete, LibreOffice keeps every character, Google loses some. The mechanism is inside Google's import and this sandbox cannot reach it. §7 |

A and E are disjoint; B/C/D overlap on two documents (`script-kannada-05` is B+D, `eq-mixed-06` is C+D).
45 + 4 (B-only) + 2 (C-only) + 2 (D-only) + 12 (E) + 2 (overlap) = **67**.

### The separator, over all 236 scored documents (measured this run, my own `.docx`)

| carries `<w:txbxContent>` | fails `04` | documents |
|---|---|---:|
| no | no | 169 |
| no | yes | 22 |
| **yes** | **yes** | **45** |
| yes | no | **0** |

Every document that carries shape text fails `04`, with no exception in either direction. This is the same
separation the repo recorded on 23 Nov (`FINDINGS/04_chars_missing-25_invisible_text-TXBX-IS-RASTERISED-1750-agent.md`:
"54 of 54 documents that carry shape text, 0 of 30 Google-clean") and it still holds at HEAD.

---

## 3. Bucket A — shape text: 45 documents, 12,228 characters

### What the writer does

Body text, stamp text and boxed tables are written as a **`wp:anchor` drawing containing
`<wps:txbx><w:txbxContent>`**. One emitter, `DocxWriter.java:5680-5745`, called from `anchorBox()`
(`DocxWriter.java:2855`; call sites 3192, 3207, 3571, 3634, 3658, 3722, 4517, 4551, 4645) and from
`stampBox()` (`DocxWriter.java:5283`). The file already says what Google does with it, in its own words,
at `DocxWriter.java:411-425`:

> "Google Docs does not read the text of a floating drawing. A `wps:txbx` inside a `wp:anchor` with
> `backBehindDoc` comes back from Drive as pixels with no text layer, so every character in it is missing
> from the export, while LibreOffice keeps all of them."

### The evidence I added this run

**(i) The characters are all there.** For all 45 documents, `norm_text(source)` − `norm_text(.docx)` is
**0** after the duplicate-glyph collapse of §4 — including the ones whose whole page is in boxes
(`15_stamp_on_scanned_page`: 17 characters, all 17 inside the single shape). Table in §10.

**(ii) LibreOffice reads every one of them.** `gverify-lo/*.json` (same engine) records
`04_chars_missing.render = 0` for **44 of the 45**; the exception is `eq-matrix-05` which is bucket E.

**(iii) The Google side is already measured in the repo, causally.** On
`27_two_column_left_short_txtpos` the same file records a before/after on Google: shape text 4 → 0 and
`04`/`45` going 40/42 → 42/42. Google does not *drop* the shape — it rasterises it: one image per
`<w:drawing>`, 152 of 153 documents (`FINDINGS/04-chars-missing-GOOGLE-RASTERISES-THE-BOX-CHECK-FIX-IS-NOT-THE-FIX-26NOV-relay.md`).
That measurement is the repo's, not mine; I could not re-take it (no Drive access, §11).

**(iv) New this run — the anchor rule is position-only, proven on the `.docx` side.** Converting all 45
documents with `-Dp2w.zganchor=false` (`ZERO_GAP_ANCHOR`, `DocxWriter.java:309`):

| | result |
|---|---|
| documents whose shape text disappears **entirely** | **7** — `311_fir_police_form` (3→0), `353_admit_card` (1→0), `80_gstin_pan_cin_ifsc_table` (3→0), `academic-paper-ieee-2col-abstract` (51→0), `eq-display-02` (23→0), `legal-pleading-us-02` (3→0), `policy-2col-spanning-section-heading` (62→0) |
| characters freed from shapes | **5,617** |
| characters changed in the document | **0 in all 45** (verified: `norm_text` total identical before and after) |
| documents still carrying shape text | **38**, 6,611 characters — these boxes are `stampBox()` and boxed tables, which the flag does not touch |

So for those 7 documents the boxes carry position and nothing else: turning the rule off costs no
character and removes every box. For the other 38 the box is the only carrier the writer has for a stamp
or a table, and a stamp *is* a box.

**(v) The latch.** `ctx.positioned` is a page-local latch (`DocxWriter.java:3633, 3657, 3726, 4516, 4550,
4650`): once one line on a page is anchored — by a gap wider than `GAP_CAP_TW` (2400 twips = 120 pt,
`DocxWriter.java:267`), by the zero-gap rule, or by a stamp — **every later line on that page is anchored
too** (`para()`, `DocxWriter.java:3188`). That is why 62 boxes appear on `policy-2col-spanning-section-heading`
and 51 on `academic-paper-ieee-2col-abstract`. Measured at HEAD with `-Dp2w.pagepos=0` (the latch off):
21 boxes removed across 7 documents, 0 characters changed. The latch has been cut down a long way since
25 Nov (then: 24,920 characters); it is no longer the multiplier it was.

---

## 4. Bucket B — the source text layer over-reports: 5 documents, 181 glyph instances

`04` counts glyph instances. Where a page draws one glyph twice at one point, or draws one Indic mark as
two component glyphs, `04` counts two characters and charges the writer for the second.

### The measurement

For each source page, collapse every glyph to one count per `(page, codepoint, x, y)` — the same ink at
the same point is one character:

| document | raw source glyphs | distinct (char, page, position) | `.docx` | over-report |
|---|---:|---:|---:|---:|
| `38_faux_bold_italic_synthesised` | 955 | 871 | 936 | **84** |
| `script-kannada-05` | 1028 | 988 | 989 | **40** |
| `script-devanagari-heavy-08` | 896 | 858 | 858 | **38** |
| `script-telugu-03` | 902 | 892 | 893 | **10** |
| `script-gujarati-04` | 546 | 537 | 537 | **9** |

After the collapse, `source − .docx` is **0** on four of the five and **1** on Kannada (§6).

### The proof that the doubling is not content — a re-export experiment

`script-kannada-05`. The source page draws `ವಿಳಾಸ` with **two** `U+0CBE` glyphs at **one origin**
(measured: both at x = 97.5, y = 122.2):

```
source span 'ಕಚೇರಿ ವಿಳಾಾಸ'
  [('ಕ',51.1) ('ಚ',57.4) ('ೇ',66.2) ('ರ',70.7) ('ಿ',77.9) (' ',77.8) ('ವ',81.0)
   ('ಿ',90.0) ('ಳ',90.0) ('ಾ',97.5) ('ಾ',97.5) ('ಸ',102.4)]
```

The engine's `.docx` holds the correct single codepoint — `ವಿಳಾಸ` = `0CB5 0CBF 0CB3 0CBE 0CB8`, verified
in `word/document.xml`. I then rendered that `.docx` through LibreOffice and re-extracted it:

```
LibreOffice render of the SAME .docx
  [('ಕ',51.2) ('ಚ',57.5) ('ೇ',66.3) ('ರ',70.8) ('ಿ',78.0) (' ',77.9) ('ವ',81.1)
   ('ಿ',90.1) ('ಳ',90.1) ('ಾ',97.6) ('ಾ',97.6) ('ಸ',102.5)]
```

**A `.docx` that contains ONE `U+0CBE` exports to a PDF whose text layer reports TWO, at the same origin.**
The doubling is a property of the glyph→Unicode mapping of the face, not of the document. The source PDF
does the same thing, so the source's count of 85 `ಾ` against the `.docx`'s 48 is a measurement artefact of
the same size on both sides of one comparison.

The same experiment on `script-devanagari-heavy-08`: the `.docx` holds 36 `ं` and 34 `य`; its LibreOffice
render extracts **48 `ं` and 60 `य`** — exactly the source's counts — and `04` reads **0** missing.
The source draws the duplicate at one origin every time (`आययोजन`: two `य` both at x = 300.1;
`कार्यक्रमोंं`: two `ं` both at x = 272.4).

`38_faux_bold_italic_synthesised` is the other face of the same coin: the page draws the line
`PROJECT REPORT — CIVIL` **twice at x = 56.0, y = 98.4**. Two runs, identical text, identical position.
The `.docx` writes it once. 19 of its characters are charged as missing; LibreOffice's render of the same
`.docx` also reads 19, because the render has one copy and the source's text layer has two.

**Consequence.** No writer change can fix bucket B: the writer already holds the correct characters, and
any change that made `04` pass would have to *add a duplicate* — which is exactly the kind of
check-pleasing defect the pipeline forbids.

---

## 5. Bucket C — character substitution: 3 documents, 14 characters

`eq-integral-04` (10), `eq-mixed-06` (3 of its 8), `eq-inline-01` (1). The source PDF's math fonts carry a
wrong `ToUnicode`; the engine reads the glyph and writes the right character. Measured on
`eq-integral-04`:

| source font | source text layer says | count | `.docx` holds | count |
|---|---|---:|---|---:|
| `CMEX10` (extensible operators) | `Z` | 7 (six runs, one of them `ZZ`) | `∫` | 7 |
| `CMEX10` | `X` | 2 | `∑` | 2 |
| `CMEX10` | `p` (radical) | 1 | `√` | 2 (1 from `CMSY10` `√`) |

`eq-mixed-06` is the same file shape (`Z`→`∫` 1, `X`→`∑` 1, `CMEX10 p`→`√` 1, `ς`→`σ` 1);
`eq-inline-01` is one `CMEX10 p`→`√`.

`04` is a multiset test: it sees `z` vanish and `∫` appear and calls that a lost `z`. It cannot tell
substitution from loss — which is why the docx is *more* faithful to the printed page than the source's
own text layer here. Nothing to fix in the engine; the check needs a different question (§8).

---

## 6. Bucket D — the 9 characters that are not in the `.docx`

This is the only place in the 67 where a character present in the source's text layer is absent from the
file the engine writes. Per document:

| document | missing | what it is | is a reader missing something? |
|---|---:|---|---|
| `601_fillable_admission_form` | 2 × `3` | ZapfDingbats `3` — the tick glyph. It appears in **four** appearance streams in the file (xrefs 51, 57, 63, 69, each `BT /ZaDb 9 Tf (3) Tj ET`); text extraction reports **two** of them on the page, at (48.9, 326.6) and (48.9, 346.6). The `.docx` contains **0** `U+2713` and **0** `3`. `PdfToWord.java:2655-2671` returns `null` for a `Btn` field on purpose, with a docblock saying so | **No.** It is form *state*, not text; `51_form_fields` reads it from the field list. But it is the one visible mark the file does not reproduce — if the user's rule covers ticks, this is the one real gap |
| `eq-mixed-06` | `i`×2, `j`×1, `p`×2 | subscript letters in the rebuilt `β = …` equation. The source draws its `ij` clusters twice (two spans, same glyphs, 6.2 pt apart — subscript and superscript positions) and the writer keeps one of each | **No.** Duplicate copies; the equation is rebuilt and both copies are the same glyph |
| `script-kannada-05` | `ೀ` ×1 | the second component glyph of one matra at x = 57.89 (§4) | **No.** Same matra, second component |
| `script-tamil-01` | `க` ×1 | one duplicate `க` in a cluster the source draws twice | **No.** Duplicate copy |

`601` and `eq-mixed-06` also show the shortfall in LibreOffice's render of the same `.docx`
(`gverify-lo` 04 render = 2 and 9), which confirms it is in the file and not in the measurement.

**Verdict: 0 documents, 0 characters of genuine, visible character loss.** The one candidate worth a
decision is the pair of tick marks — and that is a policy question about form state, not a defect the
character check should be charging.

---

## 7. Bucket E — 12 documents this sandbox cannot attribute

`25_signature_block_underscores_txtpos`, `381_incident_report_timeline`, `383_api_docs_page`,
`417_rotate180_and_mirrored`, `58_header_rule_footer_rule`, `602_bookmarked_annual_report`,
`form16-part-b`, `one-page-rotated-180-degrees`, `script-mixed-indian-07`,
`table-across-page-break-repeated-header`, `very-long-single-column-table`, `eq-matrix-05`.

Measured about them, this run:

* **no `<w:txbxContent>` anywhere** — 0 boxes, so the shape mechanism cannot be theirs;
* **`norm_text(source) − norm_text(.docx)` = 0** — the file holds every character, and its total matches
  the source's exactly (e.g. `very-long-single-column-table` 4,120 = 4,120);
* **LibreOffice's render of the same `.docx` loses nothing** — `gverify-lo` 04 render = 0 on 11 of the 12
  (`eq-matrix-05` reads 1, and its `.docx` carries 54 characters *more* than the source);
* they are page-break-heavy (7 of the 12 carry `<w:br w:type="page"/>`) and 7 of the 12 also fail
  `27_text_off_page` in the Google render.

So: the characters exist, one importer keeps them, Google does not. **The mechanism is inside Google's
import and I cannot measure it from here** — the same wall the 29 Nov census hit on 12 documents
(`FINDINGS/04_chars_missing-census-144928-e7c1.md` §7). The one export that would settle it is named in
§11. I am not going to invent an engine construct to cover these.

---

## 8. The check is asking a question the document cannot answer — the correct rule

Three separate faults, all in `verify_google.py:5037-5040` and its inputs.

**Fault 1 — it charges the engine for a difference created after the file.** `04` compares the *source
PDF's* text layer to *Google's exported* text layer. On 63 of the 67 the `.docx` holds every character, so
nothing the writer could do differently would put a character back. The pipeline's own text-fidelity
number for the writer (`RANKING.csv` `chars_missing`) is not a check at all.

**Fault 2 — its unit is a glyph instance, not a character.** Two glyphs at one origin with one codepoint
are one character of content; `04` counts two (§4). A correct document is failed by its own source.

**Fault 3 — a multiset test cannot distinguish substitution from loss.** `∫` for `Z` reads as a lost `Z`
(§5), and a rasterised shape reads as a lost word (§3).

### The rule

`04` should ask the question the document can answer, and the importer's behaviour should be its own
number:

* **`04` = what the file carries that the render does not** — `norm_text(docx) − norm_text(render)`.
  This is the construct's question: if Google's import does not expose a character the file has, that is
  a real, user-visible defect and it still fails. It is not silenceable.
* **`04a` = what the source carries that the file does not** — `norm_text(source) − norm_text(docx)`.
  This is the writer's question, it is what "nothing may be lost" actually means, and it is the number the
  fixer should steer by. It is *stricter* than today's `04` in the direction that matters: it fires on the
  9 characters of §6, which today's `04` cannot separate from the 12,000 of §3.
* **Both sides counted by ink**: collapse glyphs to one per `(page, codepoint, x, y)` before counting.

### The exact change (`tools/p2w-bench/verify_google.py:5037-5040`)

```python
    # 04 counts CHARACTERS, and a character is one thing a reader sees at one point on the page.
    # Two glyphs sharing a codepoint AND an origin are ONE character: measured on
    # script-kannada-05, a .docx holding a single U+0CBE re-exports to a PDF whose text layer
    # reports two at the same origin, and the source page does the same, so a per-glyph count
    # charges a correct document for its own source's duplication (181 glyph instances over 5
    # documents). The same collapse removes the faux-bold double draw on 38 (84 instances).
    s_chars = _ink(s_runs)                       # source, one per (page, char, x, y)
    g_chars = _ink(g_runs)                       # Google's export, same unit
    d_chars = _ink_docx(docx_path)               # the file the engine wrote, same unit
    # THE FILE IS THE ENGINE'S OUTPUT. A character in the source that the .docx does not carry
    # is the writer's loss and nothing else - it is the only number a fixer can act on.
    writer_loss = s_chars - d_chars
    # A character the file carries that Google's export does not is the CONSTRUCT's loss: the
    # shape Google rasterises, the row it pushes off the sheet. Real, user-visible, and charged
    # to the writer only because the writer chose the construct.
    import_loss = d_chars - g_chars
    checks["04a_writer_chars_missing"] = (0, sum(writer_loss.values()), not writer_loss)
    checks["04_chars_missing"] = (0, sum(import_loss.values()), not import_loss)
```

with `_ink(runs)` = `Counter` over `(page, char, round(x,1), round(y,1))` and `_ink_docx(path)` = the same
collapse over the `.docx`'s `<w:t>` (position taken from the run's own `w:ind`/`w:spacing` when present,
else the document order). **No threshold is touched and nothing is silenced**: `04` still fails every
document in bucket A and bucket E — it simply says "the construct" instead of "the text"; and `04a` fails
`601`, `eq-mixed-06`, `script-kannada-05`, `script-tamil-01`, which today's `04` cannot separate from
noise.

If a three-way split is too much for one landing, the minimal honest change is `04a` **added** next to
`04` — one new key, no change to any existing verdict, and the fixer finally gets a number that means
"the writer lost this".

---

## 9. Which change fixes which documents

No engine change was landed (the rules require a Google before/after, and §11 says why I cannot take one).
What each change *would* do, measured on the `.docx` side this run:

| change | file:line | documents affected | characters freed from shapes | characters changed | measured on Google? |
|---|---|---:|---:|---:|---|
| `-Dp2w.zganchor=false` (`ZERO_GAP_ANCHOR` off) | `DocxWriter.java:309` | **7** — `311`, `353`, `80`, `academic-paper-ieee-2col-abstract`, `eq-display-02`, `legal-pleading-us-02`, `policy-2col-spanning-section-heading` | **5,617** | **0** | **No — must be** |
| stop the page latch (`ctx.positioned` per line, not per page) | `DocxWriter.java:3633, 3657, 3726, 4516, 4550, 4650` → `para():3188` | **7** (measured with `-Dp2w.pagepos=0`) | 21 boxes | 0 | **No — must be** |
| write the tick's appearance glyph instead of `null` | `PdfToWord.java:2655-2671` | **1** — `601_fillable_admission_form` | — | +2 characters | **No — must be** |
| leave `stampBox` alone | `DocxWriter.java:5283` | 38 documents, 6,611 characters | — | — | the box is the only carrier a stamp has |
| the detector rule of §8 | `verify_google.py:5037-5040` | all 67 | — | — | instrument only; no Google render needed to land it, but the store must be re-read |

**The proposed engine change for bucket A, in one sentence:** stop latching, and stop using a text box for
a line whose gap the flow can spend. Concretely, in `para()` (`DocxWriter.java:3188`) replace the
page-wide `ctx.positioned` gate with a per-line decision, and in the three branches that set
`ctx.positioned = true` on a too-wide gap (3633, 3657, 4516, 4550) anchor **that line** and leave the
latch alone; keep `PAGE_POSITION_ON_ANCHOR` (`DocxWriter.java:337`) only for the case it was written for,
a page whose flow has genuinely run out of room. Measured effect at HEAD: 21 boxes, 0 characters. It is a
small change with a small effect — which is the honest size of it, and why I am not proposing it as *the*
fix for 45 documents.

`stampBox` and boxed tables cannot be fixed this way: OOXML has no other carrier for text inside a shape.
Those 38 documents and 6,611 characters stay a construct Google cannot read, and the only honest options
are (a) accept the picture, (b) write the stamp text a second time as flow text, which would add
characters and fail `05_chars_extra`, or (c) let `04` name it as a construct cost rather than a text loss.

---

## 10. The 67, one row each

`box` = characters inside `<w:txbxContent>`; `resid` = characters in the source that the `.docx` does not
carry after the duplicate-glyph collapse; `LO04` = `04_chars_missing`'s render count in the LibreOffice
store (same engine).

| document | bucket | src glyphs | src deduped | .docx | box | resid | LO04 |
|---|---|---:|---:|---:|---:|---:|---:|
| 01_stamp_rotated_15deg_upright | A | 1218 | 1218 | 1218 | 35 |  | 0 |
| 02_stamp_rotated_15deg_upleft | A | 1184 | 1184 | 1184 | 20 |  | 0 |
| 03_stamp_vertical_90deg | A | 1370 | 1370 | 1370 | 43 |  | 0 |
| 04_stamp_180deg_upside_down | A | 829 | 829 | 829 | 24 |  | 0 |
| 06_rect_paid_stamp_red_transparent | A | 1227 | 1227 | 1227 | 4 |  | 0 |
| 07_stamp_over_table | A | 1028 | 1028 | 1028 | 29 |  | 0 |
| 08_two_overlapping_stamps | A | 712 | 712 | 712 | 38 |  | 0 |
| 09_stamp_font_not_embedded | A | 1004 | 1004 | 1004 | 16 |  | 0 |
| 11_stamp_with_signature_image | A | 929 | 929 | 929 | 41 |  | 0 |
| 13_stamp_non_english | A | 766 | 766 | 766 | 43 |  | 0 |
| 14_stamp_chars_positioned_td | A | 787 | 787 | 787 | 30 |  | 0 |
| 15_stamp_on_scanned_page | A | 17 | 17 | 17 | 17 |  | 0 |
| 20_numbered_list_separate_column_txtpos | A | 1675 | 1675 | 1675 | 195 |  | 0 |
| 305_vaccination_certificate | A | 650 | 650 | 650 | 113 |  | 0 |
| 311_fir_police_form | A | 1183 | 1183 | 1183 | 176 |  | 0 |
| 312_affidavit_stamp_paper | A | 1125 | 1125 | 1125 | 35 |  | 0 |
| 318_court_summons_form | A | 833 | 833 | 833 | 38 |  | 0 |
| 322_mutual_fund_factsheet | A | 1112 | 1112 | 1112 | 311 |  | 0 |
| 323_credit_card_statement | A | 921 | 921 | 921 | 194 |  | 0 |
| 330_cad_drawing_sheet | A | 417 | 417 | 417 | 65 |  | 0 |
| 331_pid_diagram | A | 263 | 263 | 263 | 215 |  | 0 |
| 344_customs_declaration | A | 935 | 935 | 935 | 7 |  | 0 |
| 352_certificate_ornate_border | A | 390 | 390 | 390 | 35 |  | 0 |
| 353_admit_card | A | 797 | 797 | 797 | 24 |  | 0 |
| 364_event_ticket | A | 497 | 497 | 497 | 44 |  | 0 |
| 371_experience_certificate | A | 781 | 781 | 781 | 35 |  | 0 |
| 400_comic_page_speech_bubbles | A | 274 | 274 | 274 | 246 |  | 0 |
| 411_nested_xobject_transforms | A | 92 | 92 | 113 | 23 |  | 0 |
| 43_red_stamp_over_black_text | A | 1196 | 1196 | 1196 | 28 |  | 0 |
| 65_two_col_full_width_figure_caption | A | 1593 | 1593 | 1593 | 535 |  | 0 |
| 66_two_col_footnotes_bottom | A | 1508 | 1508 | 1508 | 374 |  | 0 |
| 69_two_col_legal_numbered_clauses | A | 1710 | 1710 | 1710 | 1155 |  | 0 |
| 80_gstin_pan_cin_ifsc_table | A | 1042 | 1042 | 1042 | 63 |  | 0 |
| academic-paper-ieee-2col-abstract | A | 5447 | 5447 | 5447 | 2505 |  | 0 |
| admit-card | A | 1249 | 1249 | 1249 | 47 |  | 0 |
| delivery-challan | A | 1188 | 1188 | 1188 | 33 |  | 0 |
| eq-display-02 | A | 643 | 643 | 644 | 152 |  | 0 |
| gst-invoice-horizontal-rules-only | A | 1064 | 1064 | 1064 | 128 |  | 0 |
| legal-lineno-table-04 | A | 908 | 908 | 908 | 392 |  | 0 |
| legal-pleading-us-02 | A | 1415 | 1415 | 1415 | 111 |  | 0 |
| magazine-2col-pullquote-spanning | A | 1961 | 1961 | 1961 | 1811 |  | 0 |
| newspaper-2col-fullwidth-headline | A | 2980 | 2980 | 2980 | 106 |  | 0 |
| policy-2col-spanning-section-heading | A | 2827 | 2827 | 2827 | 2586 |  | 0 |
| property-tax-receipt | A | 1338 | 1338 | 1338 | 16 |  | 0 |
| table-with-rotated-header | A | 876 | 876 | 876 | 90 |  | 0 |
| 38_faux_bold_italic_synthesised | B | 955 | 871 | 936 | 0 |  | 19 |
| script-devanagari-heavy-08 | B | 896 | 858 | 858 | 0 |  | 0 |
| script-gujarati-04 | B | 546 | 537 | 537 | 0 |  | 0 |
| script-telugu-03 | B | 902 | 892 | 893 | 0 |  | 0 |
| script-kannada-05 | B+D | 1028 | 988 | 989 | 0 | 1 | 0 |
| eq-integral-04 | C | 526 | 526 | 526 | 0 | 10 | 10 |
| eq-inline-01 | C | 943 | 943 | 943 | 0 | 1 | 1 |
| eq-mixed-06 | C+D | 626 | 626 | 627 | 0 | 8 | 9 |
| 601_fillable_admission_form | D | 473 | 473 | 471 | 0 | 2 | 2 |
| script-tamil-01 | D | 788 | 788 | 787 | 0 | 1 | 1 |
| 25_signature_block_underscores_txtpos | E | 1322 | 1322 | 1322 | 0 |  | 0 |
| 381_incident_report_timeline | E | 1131 | 1131 | 1131 | 0 |  | 0 |
| 383_api_docs_page | E | 999 | 999 | 999 | 0 |  | 0 |
| 417_rotate180_and_mirrored | E | 338 | 338 | 338 | 0 |  | 0 |
| 58_header_rule_footer_rule | E | 1306 | 1306 | 1306 | 0 |  | 0 |
| 602_bookmarked_annual_report | E | 693 | 693 | 693 | 0 |  | 0 |
| eq-matrix-05 | E | 409 | 409 | 463 | 0 |  | 1 |
| form16-part-b | E | 2308 | 2308 | 2308 | 0 |  | 0 |
| one-page-rotated-180-degrees | E | 1632 | 1632 | 1632 | 0 |  | 0 |
| script-mixed-indian-07 | E | 766 | 766 | 766 | 0 |  | 0 |
| table-across-page-break-repeated-header | E | 3444 | 3444 | 3444 | 0 |  | 0 |
| very-long-single-column-table | E | 4120 | 4120 | 4120 | 0 |  | 0 |

Totals: 45 A, 4 B-only, 2 C-only, 2 D-only, 12 E, 2 overlap = 67. Shape text 12,228 characters; duplicate
glyph instances 181; substitutions 14; characters absent from the `.docx` 9.

---

## 11. What is not measured here, and the test that would close it

**I could not take a Google render.** `grender.py` needs three Drive calls (upload → copy as
`application/vnd.google-apps.document` → export PDF); this sandbox has the Drive tools but no way to stage
a local `.docx` into the upload path (`GOOGLEDRIVE_UPLOAD_FILE`/`CREATE_FILE` require an `s3key` belonging
to the calling project, and a `/scratch` path is refused), so the Google side of §3 and all of §7 rests on
the repo's recorded measurements, not on mine. Every Google-side statement above is labelled as the repo's
or is marked as not determinable.

**The three exports that would close the remaining questions** (each one document, ~2 minutes):

1. `15_stamp_on_scanned_page` — 17 characters, **all 17** inside one shape, and `displacement.runs_matched`
   in the Google store is **0**. If `PAID`-class text is absent from the export's text layer while the
   page's other text is present, bucket A's mechanism is confirmed on the cleanest possible document.
2. `very-long-single-column-table` — 4,120 characters, 0 shapes, 0 residual, LibreOffice keeps all of it.
   One export and a character diff says what Google takes and whether bucket E is a construct cost or an
   artefact.
3. `601_fillable_admission_form` — does the export carry the two tick marks? That decides whether the one
   candidate for genuine loss in §6 is real.

Then, before any engine change lands: `regress.py --check` on the full corpus, and the before/after on
Google for the 7 documents of §9's first row (prediction, to be tested and not assumed: `04` passes,
characters unchanged, `18_displacement` unchanged).

---

## 12. Reproduce

```bash
git clone --depth 1 https://github.com/kavopdf/app.git CS && cd CS          # HEAD b5ee7c2
bash tools/p2w-bench/corpus-fetch.sh                                        # 244 PDFs
bash tools/p2w-bench/build-engine.sh                                        # engine e2e92d44fae74de4
cd tools/engine-verify
java -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
     ConvertAll /scratch/work/p2w/corpus /scratch/work/out                 # 244 .docx
# the counterfactual arms used in §3(iv) and §3(v):
java -Dp2w.zganchor=false -cp "…" ConvertOne <pdf> /scratch/work/arm
java -Dp2w.pagepos=0      -cp "…" ConvertOne <pdf> /scratch/work/arm3
# the re-export experiment of §4:
soffice --headless --convert-to pdf --outdir lo out/script-kannada-05.docx
```

The census script (per-document source glyphs, deduped source, `.docx`, box text, residual) is in the run's
`census.py` / `final.py`; the tables above are their direct output.
