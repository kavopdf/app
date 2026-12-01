# t12_word_invention: two annotation faults, one guard missing, PROVEN on 600 - and the exact
# cost of landing it

**Measured 01 Dec 2026, relay/fixer slot claimed 07:19 IST.** Engine HEAD `b030e6edde531cbf`,
corpus 214 PDFs, converted corpus warm (stamp `a05b20eb05fe0fc8`).

## The measurement, before and after

`600_reviewed_invoice_with_annotations` fails exactly one `.txt` check, `t12_word_invention`,
and the 21 "invented" words are **not** invented: they are three lines the engine hoists to the
top of the page from the annotation dictionary.

| | before | after | how measured |
|---|---|---|---|
| `verify_txt.py` | **7 passed / 1 failed** | **8 passed / 0 failed - PASS** | `verify_txt.py <pdf> <txt>`, both runs, same file names |
| t12 invented words | **21** (`rate for hsn 8536 confirmed with po.` 7, `checked against po 4471 ... 25.` 13, `approved` 1) | **0** | multiset diff of `txt` vs `page.get_text()`, printed by the check |
| `.txt` words | 150 | 130 | `wc -w` |
| `.docx` paragraphs | 67 | 65 | count of `<w:p` in `word/document.xml` |
| `.docx` bytes | `a749a723706d` | `9aeb189e5450` | sha256, first 12 |

The two lines removed from the `.txt` are exactly the two paragraphs removed from the `.docx`:
`Rate for HSN 8536 confirmed with PO.` and `Checked against PO 4471. Quantity on line 3 raised
from 20 to 25.` The third line, `Approved`, stays - it is the stamp's `/Contents`, the stamp's
appearance prints `APPROVED`, and the reader now knows that, so the check accepts it.

## The fault, in the source

`PdfToWord.java`, the hoist loop at `:956` (inside `if (chars >= MIN_TEXT_CHARS)`):

```java
for (Run ar : annotationRuns(pdPage)) {
    if (flat.contains(ar.text.replaceAll("\\s+", " ").toLowerCase(Locale.ROOT))) {
        continue;                       // the CONTENT STREAM's test
    }
```

Two things were missing from it, and both were already in the loop directly above it:

1. **`drawnByAppearance(apDrawn, ar.text)` was not applied.** The content-stream test cannot
   see an appearance stream. A FreeText box draws its words in `/AP /N` *and* carries them in
   `/Contents`, so the box's text arrived twice: 13 words. The form-value loop at `:952` has
   applied exactly this guard since 21 Nov - "the widget case and this one are the same bug in
   two places", which `FINDINGS/t12-annotation-text-is-not-in-the-source-reader-0206.md` said
   and this run confirms in the other half.
2. **`annotationRuns()` hoisted `/Contents` of every non-widget annotation, including `/Text`.**
   A sticky note never prints; it draws an icon and keeps its body in a panel. That is the 7
   words `Rate for HSN 8536 confirmed with PO.`

Patch: `PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch` (15 lines added, 0 removed, one file).

## Blast radius: 1 of 214, measured, not modelled

A census of every annotation on every corpus PDF (`PyMuPDF`, `page.annots()`, all 214):

| subtype | documents |
|---|---:|
| `Text` (sticky note) | **1** - `600_reviewed_invoice_with_annotations` |
| `FreeText` | **1** - `600_reviewed_invoice_with_annotations` |
| `Highlight` / `Underline` / `StrikeOut` / `Caret` | 1 each - the same document |
| any other subtype | 0 |

**Only one document in the corpus carries an annotation of any kind**, so this patch can move
`600` and nothing else - it cannot make another document worse, in either format. That is the
whole blast radius, and it is why the patch is worth carrying even though it lands nothing today.

## Why it is a LEAD and not a landed change

The patch is in `PdfToWord.java`, which `txt_gate.py`'s own docstring calls the file that
"moves both" formats. So the gate wants the `.docx` table measured on the new engine, and
`score-slice.py --status` on this pod reads **`scored 0/213, 213 to go`** - the measurement store
is not in git, so a fresh pod pays the full **~43 minutes**, on top of a ~7-minute re-conversion.
That is 50 minutes of the slot's 90, and the slot also has to claim, prove and report. Starting
it was the wrong bet, so the run proved the patch on one document instead of half-measuring 213.

**The next run that wants to land this must do it in this order, and start by minute 10:**

```
git apply tools/p2w-bench/PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch
bash tools/p2w-bench/build-engine.sh                        # 35-38 s
python3 tools/p2w-bench/corpus-convert.py --force -j 4      # ~7 min, 214 docs
python3 tools/p2w-bench/score-slice.py                      # repeat until DONE, ~43 min
python3 tools/p2w-bench/rank.py                             # publishes RANKING.csv + STATE.json
python3 tools/p2w-bench/regress.py --stamp --only docx
python3 tools/p2w-bench/regress.py --check                  # leg 3
python3 tools/p2w-bench/txt_gate.py --score 60              # txt re-convert + score + its own gate
```

Expected: `.txt` 209 -> **210** clean (600). The `.docx` half is *expected* to improve and is
**not measured**: 600's last Google run (engine `f4ce54f257d15f1c`) failed `05_chars_extra`, and
the two paragraphs this patch removes are exactly text the page does not show.

## What would falsify this

- `verify_txt.py` on 600 with the patch and an unpatched build, in the same slot: done, this is
  that measurement, and it is a two-command reproduction (`build-engine.sh`, `ConvertOne`).
- The census: `python3` + `fitz`, 214 PDFs, `annots()` - 30 s, no engine involved.

## A second lead, measured but NOT fixed: `fi` arrives as U+FFFD on the two account forms

`041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` each carry **127**
U+FFFD in their `.txt` and fail `t06_encoding` (source 47,477 glyphs, 127 undecodable) and
`t09_page_furniture` (owed 29, present 125). The U+FFFD are ligatures:

```
Fields marked asterix (*) are mandatory.Please ?ll up in BLOCK letters only and use black ink
(For o?ce use only)
```

**The source PDF's own text layer is wrong here, so this is not a simple reader bug.** PyMuPDF
reads the same glyph as `Ĥ` (U+0124): `Please Ĥll up in BLOCK letters`. The embedded font's
ToUnicode maps the `fi` ligature glyph to a character that is neither `fi` nor representable, so
`font.toUnicode()` cannot be trusted for it. The fix has to come from the **glyph name** in the
font's encoding (`fi` -> `f`+`i`, and the same for `fl`, `ff`, `ffi`, `ffl`), not from the
ToUnicode map - `decodeThroughFont()` at `PdfToWord.java:2520` is where the name is already in
hand. Two documents, both in the `.txt` and probably in the `.docx` as well. Not attempted: it
moves both formats and the same 50-minute measurement stands in front of it.
