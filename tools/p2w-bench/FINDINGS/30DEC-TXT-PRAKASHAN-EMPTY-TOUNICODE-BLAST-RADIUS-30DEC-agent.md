# Prakashan, the narrow empty-ToUnicode fallback — blast-radius census

Read-only run, 30 Dec 2026. Repo `kavopdf/app` cloned `--depth 1` at `37cb7ddfde95bad115b03c44fabcba9ea400844a`.
Nothing under the clone was modified, nothing was built, nothing was committed.

**Headline.** The arm's precondition is real on Prakashan (its CMap really does carry
`<0034> <>`), the mechanism it targets is measured, and the .txt-side payoff is real (+1 clean
document at best). **The blast radius itself is not measurable from this repo** — the 244 corpus
PDFs are not in it and are not reachable from here — and the one thing I *could* establish from
the code is a hard-fail mode the arm walks into on any document where a particular count
condition holds. Verdict: **not worth building until a read-only screen over the PDFs is run**
(section 6 gives the exact screen).

---

## 1. The exact code path where an empty ToUnicode destination becomes nothing

`app/src/main/java/com/kavopdf/app/engine/PdfToWord.java` (11,274 lines at HEAD):

| line | what happens |
|:--|:--|
| `:2311` | `protected void processTextPosition(TextPosition tp)` — the single glyph-entry point for the whole engine |
| `:2313` | `String u = tp.getUnicode();` — PDFBox's answer for the glyph; **empty string** when the font's `/ToUnicode` maps the code to an empty destination, and also empty when the CMap omits the code |
| `:2319` | `if (f0 != null && isJunk(u)) { String again = decodeThroughFont(tp, f0); ... }` — `isJunk("")` is true (`isJunk`, `:2989`: an empty string is junk) |
| `:3085` | `decodeThroughFont` asks `font.toUnicode(code, GlyphList)` then `font.toUnicode(code)`; for this glyph both answer null, so `again` stays empty and `u` stays empty |
| `:2341` | the U+FFFD arm (ligature identity from the glyph outline) — does not apply here, `u` is `""` not U+FFFD |
| **`:2345`** | **`if (u == null || u.isEmpty()) return;`** — the glyph is dropped here and never enters the `Glyph` model |

Everything downstream reads that model: `TxtWriter` writes the .txt from `Para.lines`, and the
.docx is built from the same `runs`/`boxes`. So **any document the arm fires on moves both the
.txt and the .docx bytes** — the "both legs are owed" risk in the 30 Dec finding is correct.

Two facts about the arm's precondition that the finding does not state:

* **The engine cannot currently test it.** There is no ToUnicode-CMap parsing anywhere in
  `app/src` — `grep -n bfchar` over the Java sources returns nothing, and `PdfToWord` only ever
  calls `font.toUnicode(...)`. "an explicit `bfchar` whose destination is empty" means new code:
  either a COS-stream parse of the `/ToUnicode` stream, or a distinction between
  `font.toUnicode(code) == null` (code omitted) and `!= null && isEmpty()` (empty destination) —
  **that PDFBox distinction is unverified here** and would need a probe before it is relied on.
* `processTextPosition` fires for every glyph in the corpus, but the arm as written only *emits*
  for glyphs whose code is in `0x20..0x7E`, so the change to the model is confined to those.

## 2. What the repo does measure about Prakashan (all quoted from the repo's own findings)

* **The five lost characters** are `3 × '4'` (code 0x34), one `'H'` (0x48), one `'.'` (0x2E) —
  `FINDINGS/28DEC-THE-5-CHARACTERS-PRAKASHAN-LOSES-ARE-GLYPHS-WITH-NO-TOUNICODE-28DEC-fixer.md`.
  `t01` is 57 boundary disagreements with a character deficit of exactly 5 after `dup_chars`.
* **The empty destination is explicit, not merely omitted.**
  `FINDINGS/29DEC-THE-GUTTER-IS-THE-MECHANISM-THAT-LOSES-THE-19-WORDS-...-29DEC-fixer.md`
  (attempt 2): "The Gurmukhi font's `/ToUnicode` (xref 165) carries `<0034> <>` — a bfchar whose
  destination is **empty**". `FINDINGS/TXT-REMAINING-4-01DEC.md` §4: "43 `/ToUnicode` entries have
  an **empty** destination across 14 faces". (The 24DEC finding's wording — "each font's CMap
  omits the code" — is looser: `verify_txt._cmap_named_codes`'s regex requires a non-empty
  destination, so an empty-destination code is invisible to it and lands in the "omitted"
  bucket.)
* **Scale on this one document:** 72 drawn glyphs, 43 distinct codes, 14 Identity-H faces, pages
  1 and 8 (24DEC). Of those, the ASCII ones the source census *keeps* are
  `'7','=','4','<','H','E','.','1','>','I','V'` — "the 20 ASCII fallbacks … stay in the census —
  that is why t01 is 98.6 and not 100" (24DEC). Every other empty-destination code is non-ASCII
  (`0x00e8`, `0x03cd`, `0x0118`, …) and the source census *drops* `chr(code)` for them.
* **Why the narrow filter is the right shape.** The refuted broad arm (29 Dec, attempt 4) was
  "when `u` is empty, build the string from `tp.getCharacterCodes()` for 0x20..0xFFFF". On
  Prakashan alone it turned a 1-check failure into a 3-check failure: `t07_symbol_counts`
  1117 vs 1171 and `t12_word_invention` 23189 vs 60, "invents ~60 words" — and those ~60 come
  from the non-ASCII codes the `0x20..0x7E` filter excludes. So the narrowing is principled, not
  cosmetic.
* **The .txt payoff is exactly as claimed.** `verify_txt.py:2874` is `if not (src_c - txt_c):
  lost = 0` — zero character deficit caps the lost-word count at 0 and `t01` reads 100.0
  whatever the 57 boundary tokens do. Confirmed in the file at HEAD.

## 3. The 244-document state (measured from the repo)

`tools/p2w-bench/txt/RESTAMP-TXT.jsonl`, last record per document:

* **244 documents**; **1 failing**: `Prakashan_Print_Fidelity_Handbook`, `t01_word_accuracy`
  only. 243 clean — reproduces the stated baseline.
* All 244 last records carry the same verifier hash `5615d26f9ea2b760`, so the table is one
  instrument generation, not a mix.

## 4. What I could NOT measure — the census itself

**The corpus PDFs are not in the repo.** `find . -name '*.pdf'` gives 178 files: probes,
`tools/engine-verify/fixtures/*`, `benchmarks/corpus-extra`, `benchmarks/realworld`, the two
synthetic stamp/scan sets. The pipeline's corpus path is `/scratch/work/p2w/corpus`
(`tools/p2w-bench/18disp_rank1.py:48`, `gmeasure.py:74`) and does not exist here. The Drive
folder id hard-coded in `gmeasure.py` holds *experiment* documents (Google renders named
`<doc>__<arm>`), and a Drive search for a corpus PDF (`name = 'Prakashan_Print_Fidelity_Handbook.pdf'`,
`mimeType = 'application/pdf' and name contains 'Prakashan'`) returns **0 files**.

Therefore, **not measured**:

* **how many of the 244 documents the narrow arm would fire on** — requires reading each PDF's
  `/ToUnicode` streams; the repo holds no such census;
* **whether any of them currently passes `t01`** (i.e. could regress) — same reason;
* **the .docx-move count** the arm would cause, and so the Google/LibreOffice cost.

No repo record fills the gap: `_unnameable_codes` (`verify_txt.py:391`) `continue`s on an empty
destination (`if dst.upper().strip("0") == "": continue`), and `_cmap_named_codes` (`:513`) cannot
see one either, so empty-destination codes are never counted anywhere in the recorded stats
(`omitted_codes`, `unnameable`, `dropped_symbol` are the only counters, and none appears in any
committed json/csv).

What I *can* bound it with, from the repo:

* **1 document is documented as carrying empty-destination bfchar entries: Prakashan.** The only
  other document ever measured for it is `601_fillable_admission_form` (01 Dec, unchanged by the
  empty-destination trial).
* **A proxy candidate pool: 13 corpus documents are named for Indic/script content**
  (`script-tamil-01`, `script-malayalam-06`, `script-kannada-05`, `script-gujarati-04`,
  `script-bengali-02`, `script-devanagari-heavy-08`, `script-mixed-indian-07`,
  `40_devanagari_shaping_font`, `76_devanagari_table`, `77_arabic_rtl_document`,
  `78_mixed_english_devanagari_line`, `300_prescription_rx`) — **all 13 currently clean**. These
  are the documents most likely to carry a subset Type0 font with a broken ToUnicode, and any of
  them the arm fires on is a candidate regression.

## 5. The one hard-fail mode I *could* establish from the code alone

`verify_txt.py` glyph_truth, the CMap-omitted block (`~:1673-1693` at HEAD):

```python
if _code in _named:            # the glyph program names it -> assert the named character
    ...
if _ch.isspace(): continue
if _have != _n and not (ord(_ch) > 127 and _have > _n):
    continue                   # ASCII and declared != drawn -> left alone
declared_page = declared_page.replace(_ch, "", _n)   # else REMOVED from the source
```

and `t12_word_invention` (`:3422-3424`) is `invented_chars == 0` — **no tolerance at all**.

So for any document, and any empty-destination code in `0x20..0x7E`:

* **declared count ≠ drawn count** (the character also occurs as real text) → the source census
  keeps `chr(code)`; the arm emitting `chr(code)` *matches* the source. This is Prakashan's state
  ("the 20 ASCII fallbacks … stay in the census"), and it is the state in which the arm gains.
* **declared count == drawn count** (the character exists only as this artifact) → the source
  census **removes** `chr(code)`; the arm emitting it creates surplus → `invented_chars > 0` →
  **`t12_word_invention` FAIL, hard, on a document that is clean today.**

That is the exact regression shape: the arm is instrument-aligned only in the "counts disagree"
state, and it is a guaranteed t12 failure in the "counts agree" state. Prakashan is in the safe
state; **no other document's state is known**.

Second, separate cost: the .docx bytes move on every firing document, so both renderer legs are
owed. The nearest measured price in the repo for a .docx-moving arm is 29 Dec attempt 1: **14 of
244 `word/document.xml` moved → 5 Google regressions, 2 of them a clean document made unclean,
and the arm was reverted** ("a `.txt` gain does not buy a Google loss").

## 6. Verdict

**Is the arm worth building? Not on the evidence available. Run a screen first; build only if the
screen is clean.**

* **Expected effect on the 244-document .txt clean count: +1 at best** (243 → 244), and only if
  the arm fires on Prakashan and on no clean document in the "counts agree" state. **Expected
  effect if it fires on an unmeasured clean document in that state: −1 or worse** (t12 is
  zero-tolerance, and the docx leg is a second, separate exposure). It cannot move the count by
  more than +1 — Prakashan is the only failing document.
* **Evidence for:** the mechanism is measured on Prakashan at the file level (`<0034> <>`, xref
  165, 43 empty-destination entries, 14 faces); the 5-character deficit is exactly the
  empty-destination ASCII codes; the cap at `verify_txt.py:2874` is confirmed; the narrowing to
  `0x20..0x7E` excludes precisely the non-ASCII codes that made the broad arm invent ~60 words.
* **Evidence against:** no corpus-wide count of firing documents exists and cannot be produced
  from this repo; the instrument's own ASCII rule (section 5) turns the arm into a hard t12
  failure in one of the two count states; `t12` has zero tolerance; the .docx leg moves on every
  firing document and the repo's own record says a .txt gain does not buy a Google loss.

**The screen to run before any build (read-only, over the 244 PDFs, needs the corpus):** for each
document, for each font with a `/ToUnicode` stream, collect the `bfchar` sources whose destination
is empty and whose code is in `0x20..0x7E`; for each such code, compare the source-side declared
count of `chr(code)` against the number of drawn glyphs carrying that code (the two numbers
`verify_txt.glyph_truth` already computes). Report per document: (a) fires? (b) how many codes,
(c) how many codes with declared == drawn (the dangerous state). Build only if (c) is 0 corpus-wide
and (a) is {Prakashan}; if (c) > 0, the arm needs a guard the engine cannot express today, and it
is not worth building.

## Open questions

* The corpus PDFs (`/scratch/work/p2w/corpus`, 244 files) were not reachable from this sandbox and
  are not in the repo or the Drive folder referenced in `gmeasure.py` — the firing count, the
  per-document declared-vs-drawn counts, and the .docx-move count all need them.
* Whether PDFBox at the pinned `com.tom_roush.pdfbox` version distinguishes an empty destination
  (`toUnicode` → `""`) from an omitted code (`toUnicode` → `null`) — that would make the arm's
  guard a two-line change instead of a CMap parse; not verified here (no build allowed).
* Prakashan's current Google/LibreOffice verdict (whether the .docx leg is already unclean on it,
  which would reduce the docx-leg exposure of the arm to that one document) is not recorded in any
  file I could locate in this repo.
