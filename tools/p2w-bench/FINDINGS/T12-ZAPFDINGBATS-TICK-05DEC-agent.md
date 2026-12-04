# The ZapfDingbats tick: the fix is to keep it out of the .txt, not to translate it

**05 Dec 2026, agent slot 04:23 IST.** Engine `cfb72e1` + one uncommitted file. Corpus: 36 PDFs
(`benchmarks/corpus-extra` 34 + `benchmarks/realworld` 2), converted with
`tools/engine-verify/ConvertOne` and scored with `verify_txt.py`. Nothing committed, nothing pushed.

Read first: `FINDINGS/TXT-T12-TICK-IS-A-ZAPFDINGBATS-CODE-5DEC-fixer.md` (the diagnosis; not
re-derived here), `FINDINGS/TXT-DINGBAT-APPEARANCE-AND-EMPTY-DESTINATION-01DEC-relay.md` (the
instrument's rule), `FINDINGS/601-tick-is-a-widget-appearance-2342.md` (where the tick lives).

---

## 1. The diagnosis holds, and one number in it is off by one glyph

The mechanism is as the fixer file says: the appearance stream is `/ZaDb 9 Tf (3) Tj`, the file
declares `/BaseFont /ZapfDingbats /Encoding /WinAnsiEncoding` (object 50), and a reader that believes
the declaration reads code 0x33 as the digit `3`.

**0x33 is glyph a19, not a20.** The ZapfDingbats AFM shipped inside pdfbox-android
(`libs/aar/assets/com/tom_roush/pdfbox/resources/afm/ZapfDingbats.afm`) gives the face's own
encoding, code by code: `33:a1 … 51:a19 52:a20`. So code 0x33 = a19 = **U+2713 CHECK MARK**, and
a20 = U+2714 HEAVY CHECK MARK is code 0x34. Rendered and compared, not asserted: the widget's
appearance Form (xref 51) drawn alone at 1200 dpi has an ink box of 103x108 px with a fill of
0.239; ZapfDingbats code 0x33 rendered standalone is 103x108 / 0.239, code 0x34 is 117x108 / 0.365.
The page draws the light check mark.

The full table was built from that AFM (code -> glyph name) crossed with the Unicode Dingbats block,
and every one of the 193 named codes was validated by `unicodedata.name()` against the glyph's
identity (0x33 -> "CHECK MARK", 0x40 -> "MALTESE CROSS", 0xE5 -> "BLACK-FEATHERED RIGHTWARDS ARROW",
...). 9 codes are unnamed (a192..a200 variants).

## 2. What was tried, and what the measurements said

### Variant B - decode through the face's own table (the fix the previous file named). REFUTED.

One helper `symbolFaceText(PDFont, int[])` + a `ZAPF_DINGBATS` table (193 codes) and a `SYMBOL` table
(Annex D.5, copied from the instrument's own `SYMBOL_ENCODING` so both sides agree), called from
`GlyphCollector.processTextPosition`. The .txt then carries `\u2713 Class X marksheet`.

| document | check | before | after | verdict |
|:--|:--|:--|:--|:--|
| 601_fillable_admission_form | t12_word_invention | 2 invented | **2 invented** | still FAIL |
| 601_fillable_admission_form | t07_symbol_counts | 0 / 0 pass | **0 / 2** | **NEW FAIL** |
| Account_Opening_Form_Fillable_filled | t12_word_invention | 5 invented | **5 invented** | still FAIL |
| Account_Opening_Form_Fillable_filled | t07_symbol_counts | 723 / 723 pass | **723 / 728** | **NEW FAIL** |

It cannot work, and the reason is structural, not a bug in the table. `t12` is a character multiset
difference against `glyph_truth`, and `glyph_truth` deliberately contributes **nothing** for a glyph
drawn through a face with no Annex D table (`dingbat = True` -> `continue`). A .txt carrying U+2713
is therefore charged exactly as a .txt carrying `3` was, and `t07` adds a second failure because
U+2713 is a non-ASCII character the source never had. Translating the code on the engine side alone
moves the wrong character, not the count.

It also puts the .docx at risk: Word renders a symbol-font run **by code**, so the `3` in
ZapfDingbats IS the tick today, and U+2713 in the same face is a missing glyph. That is the content
loss `5f025c38` was landed to stop.

### Variant A - a dingbat glyph contributes nothing to the .txt. LANDED (uncommitted).

One helper `txtTextOf(Line)` + its one call site in `buildPara`, where `Para.lines` - the .txt's
line strings, read by `TxtWriter` and by nothing else - is filled. `Para.lines` never reaches
`DocxWriter`, which reads `runs` and `boxes`, so the .docx cannot move. Symbol is deliberately not
included: Annex D names its codes, the source side names them too, and a .txt that dropped them
would lose characters the page drew.

## 3. Measurement, per document per check

`verify_txt.py`, same tree, before = `cfb72e1` clean, after = the patch. `[source, txt, ok, applicable]`.

| document | check | before | after |
|:--|:--|:--|:--|
| 601_fillable_admission_form | t01_word_accuracy | 100, 100.0, pass | 100, 100.0, pass |
| | t02_position | 19, 95, pass | 21, 95, pass |
| | t03_symbols | 0, 0, pass (abstains) | 0, 0, pass (abstains) |
| | t04_structure | 19, 20, pass | 19, 20, pass |
| | t06_encoding | 539, 0, pass | 539, 0, pass |
| | t07_symbol_counts | 0, 0, pass (abstains) | 0, 0, pass (abstains) |
| | t08_line_order | 16, 16, pass | 18, 18, pass |
| | t09_page_furniture | 0, 0, pass (abstains) | 0, 0, pass (abstains) |
| | **t12_word_invention** | **560, 2, FAIL** | **560, 0, PASS** |
| | verdict | 6 of 7 applicable passed, FAIL | **7 of 7, PASS** |
| Account_Opening_Form_Fillable_filled | t01_word_accuracy | 100, 99.9, pass | 100, 99.9, pass |
| | t02_position | 571, 0, pass (abstains) | 571, 0, pass (abstains) |
| | t03_symbols | 8, 8, pass | 8, 8, pass |
| | t04_structure | 535, 635, pass | 535, 630, pass |
| | t06_encoding | 47562, 127, FAIL | 47562, 127, FAIL (pre-existing, 15 Nov) |
| | t07_symbol_counts | 723, 723, pass | 723, 723, pass |
| | t08_line_order | 264, 264, pass | 264, 264, pass |
| | t09_page_furniture | 29, 68, FAIL | 29, 68, FAIL (pre-existing, 15 Nov) |
| | **t12_word_invention** | **48939, 5, FAIL** | **48939, 0, PASS** |
| | verdict | 7 of 10 passed, FAIL | **8 of 10 passed, FAIL** (t06, t09 only) |

The two checks the brief named as must-not-regress do not move: `t01` 100.0 / 99.9, `t03` 0 / 8,
`t07` 0-0 / 723-723. Three counts move and no verdict does: `t02` 19->21 pairs and `t08` 16->18 on
601 (the two label rows now MATCH the source's own line, so the ruler and the order check have two
more lines to agree about, and agree), `t04` 635->630 .txt lines on Account (the five tick-only
lines are gone).

The .txt itself, in full:

```
-          3 Class X marksheet          +            Class X marksheet
-          3 Class XII marksheet        +            Class XII marksheet
```
and on Account five lines that held nothing but a `3` are gone.

## 4. Blast radius

All 36 documents converted and scored, before and after, on the same tree.

| | count |
|:--|:--|
| documents scored | 36 (34 others + the 2 targets) |
| check values compared | 432 |
| check values unchanged | 427 |
| check values improved | 2 (the two t12 rows) |
| check values whose count moved, verdict unchanged | 3 (t02, t08 on 601; t04 on Account) |
| check values that got worse | **0** |
| documents whose verdict changed | 1 - 601, FAIL -> PASS |
| documents worse | **0** |
| .docx parts differing before/after | **0 of 36** (every entry inside every .docx is byte-identical; only the zip's own entry timestamps move, which they also do between two runs of the unchanged engine) |
| .txt files whose bytes changed | **2 of 36** - exactly the two defect documents |

Only four documents in the corpus name a ZapfDingbats or Symbol face at all
(`601_fillable_admission_form`, `Account_Opening_Form_Fillable_filled`,
`041122-Account_Opening_Form`, `Prakashan_Print_Fidelity_Handbook`), so the population the change can
reach is four, and two of those are untouched because their Symbol face is not a dingbat face and
their ticks are page content, not appearance ink.

## 5. What is not done

* **The instrument half.** `FINDINGS/TXT-T12-TICK-...-fixer.md` asked for both sides to translate
  the code. With the engine writing nothing, the two sides already agree on "nothing", so the
  instrument change is no longer needed for these two documents - and it would be the WRONG change
  now: teaching `glyph_truth` to read appearance ink as U+2713 would make the source side claim a
  character it currently (deliberately) refuses to name, and every other .txt that omits it would
  then be charged.
* **The .docx side.** Out of scope by the brief and unmeasured here. The patch cannot move it (proof
  above: 0 of 36 .docx parts differ), so no docx re-measure is owed for the .txt verdict - but
  `PdfToWord.java` is inside `engine_fingerprint("docx")`, so `scope.py` will still say the docx
  table is stale, and it already was.
* **Symbol faces in appearance streams.** No corpus document has one (checked by scanning every
  object for `Symbol`; Prakashan's is page text). Decoding Symbol through Annex D.5 is the right fix
  when one appears, and the table for it is in the reverted Variant B - it needs the glyph's codes,
  which only `processTextPosition` has, which is also the only place that would move the .docx.

## 6. What would falsify this

A document whose .txt legitimately needs the tick character - i.e. one where the source side DOES
name the ZapfDingbats glyph (a /ToUnicode on the face, or a face whose glyph names are in the glyph
list) - would show `t01` or `t03` losing a character this patch dropped; none exists in the corpus,
so the claim "a dingbat glyph contributes nothing to the .txt" is proved only for faces whose
encoding nothing can name.
