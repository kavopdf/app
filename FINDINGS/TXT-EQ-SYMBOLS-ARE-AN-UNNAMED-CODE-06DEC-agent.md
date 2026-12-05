# t07 on the four eq-* documents: can the source side reconcile ∫ ∑ ∣ √ principled-ly?

Question: is there a rule — not a table of four documents — by which `verify_txt.py`'s source
side can reconcile the characters glyph truth reads (ASCII `Z` `X` `p`, and `\x0c`) with the
characters the writer emits (U+222B ∫, U+2211 ∑, U+221A √, U+2223 ∣), so `t07_symbol_counts`
stops failing `eq-integral-04`, `eq-matrix-05`, `eq-inline-01`, `eq-mixed-06`?

**Answer: yes — and it is small.** The two readers disagree for one reason only: the font's
`/ToUnicode` CMap does not cover these codes, so each reader falls back. MuPDF falls back to the
code; PDFBox falls back to the glyph's **name** and a published name→Unicode list that happens to
contain the TeX names. The rule is to give the source side the second fallback. Measured over the
36 PDFs shipped in the repo, that rule changes exactly those four documents and nothing else.

Everything below marked **[measured]** was run in this sandbox on
`benchmarks/corpus-extra/eq-*.pdf` (PyMuPDF 1.28.6) or read out of the PDF font dictionaries;
**[read]** is code I read but did not execute; **[inferred]** is reasoning I could not execute.

## 1. The two code paths

**Source side — `tools/p2w-bench/verify_txt.py`, `glyph_truth()` (l.642), decode loop l.796–860.**
`trace = pg.get_texttrace()` (l.696) gives one `(unicode, gid)` per glyph; the loop takes
`d_ch = chr(ucs)` — *the extractor's* character — then offers exactly one correction:

```python
table = _annex_d(base)              # l.796
...
got = d_ch                          # l.853 — the extractor's character, kept verbatim
if table is not None:
    code = _single_byte_code(d_ch, enc)
    if code is not None and table[code]:
        got = chr(table[code])
```

`_annex_d()` (l.370) returns the Annex D table **only** for a `/BaseFont` that starts with
"symbol"; `_single_byte_code()` (l.438) maps the declared character back to a code through the
font's `/Encoding`, and returns `None` when `/Encoding` is absent or is a dict. For these
documents both gates are shut **[measured]**: `MTLQKC+CMEX10` is not a Symbol face, and
`/Encoding` is `null` on CMEX10, CMSY10 and CMMI10. So `table is None`, `got = d_ch`, and
`stats["from_glyphs"]` stays 0 — the Annex D machinery never runs (confirmed: `from_glyphs: 0`,
`declared: 528/464/946/630` on the four files).

Why `d_ch` is `'Z'`: CMEX10's `/ToUnicode` (xref 103, `CMapName /TeX-cmex10-builtin-0`) is
**partial** — it maps 0x30–0x43 (the PUA bracket pieces), 0x9F→U+221A, 0xD0–0xDA (Greek), and
nothing else. Codes 88, 90 and 112 are simply absent **[measured]**, so MuPDF falls back to the
code as a character: `chr(90)='Z'`, `chr(88)='X'`, `chr(112)='p'`, `chr(12)='\x0c'`.

**Writer side — `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java`, `GlyphCollector`
(l.1983, `extends PDFTextStripper`) → `processTextPosition()` (l.2191) → `String u =
tp.getUnicode()`.** The TextPosition is built by PDFBox's `LegacyPDFStreamEngine.showGlyph()`,
which calls `font.toUnicode(code, GLYPHLIST)` and, only if that is null, coerces `(char) code`.
The chain for these fonts **[read]**: `PDSimpleFont.toUnicode(code, glyphList)` → ToUnicode CMap
miss → `encoding.getName(code)` (the encoding comes from the embedded Type1 program, since the
PDF `/Encoding` is absent) → `glyphList.toUnicode(name)`. That glyph list is
`GlyphList.DEFAULT` **plus `additional.txt`**, merged in `LegacyPDFStreamEngine`'s static
initialiser ("load additional glyph list for Unicode mapping"). `additional.txt` (152 entries)
contains exactly `integraldisplay;222B`, `summationdisplay;2211`, `radicalbig;221A`,
`vextendsingle;2223` **[measured — the file was fetched and grepped]**. So the writer resolves
the code through the glyph name and never falls back to the code at all. `PdfToWord`'s own
`isJunk()`/`decodeThroughFont()` rescue (l.2197, l.2782) is not involved: `'Z'` is not junk and
never reaches it.

## 2. Which reader is right — the writer

The font dictionaries say so, in three independent places on `eq-integral-04` **[measured]**:

| where | what it says |
|---|---|
| `/FontDescriptor /CharSet` (xref 88) | `/integraldisplay/radicalbig/summationdisplay` |
| embedded Type1 program (xref 87) `/Encoding` | `dup 90 /integraldisplay put`, `dup 112 /radicalbig put`, `dup 88 /summationdisplay put` |
| `/ToUnicode` (xref 103) | says nothing about 90, 88 or 112 |

`eq-matrix-05`'s 44 invented `∣` are the same story: the code is 12, the font names it
`/vextendsingle`, `additional.txt` maps it to U+2223, and glyph truth carries `\x0c` — an ASCII
control character, which is why the brief sees "44 ∣ invented with no ASCII deficit" **[inferred
from the counts: 44 = the exact drawn count of `vextendsingle` in that file]**.

So glyph truth's ASCII is not a character the page drew; it is the *absence* of a name. The
writer's ∫/∑/√/∣ is the correct character for the page, and the repo has already measured the
same conclusion on the .docx leg (`tools/p2w-bench/FINDINGS/04chars-FINDINGS-03DEC-agent.md` §5:
bucket C, "the engine wrote the correct character where the source's font ToUnicode lies").

## 3. The rule

**Give `glyph_truth()` the same second fallback the writer already uses: when the extractor's
character for a glyph is the bare code (`chr(unicode) == chr(code)`, i.e. the font's `/ToUnicode`
CMap carries no mapping for that code), recover the code as `ord(d_ch)`, read the glyph's name
from the font's own encoding (PDF `/Encoding /Differences`, else the builtin `/Encoding` array in
the embedded Type1 program — the same array `/CharSet` corroborates), and resolve that name
through the published glyph list the file already treats as legitimate evidence: Adobe's AGL plus
the "additional" TeX names list. If the name does not resolve, contribute nothing (the existing
dingbat rule, unchanged).**

Why this is a rule and not a corpus fit: it keys on the **font**, never on a document. It is the
same shape as the Annex D branch that is already in the file (`_annex_d` + `_single_byte_code`),
generalised from "a face called Symbol" to "any face that names its own glyphs"; the only new data
is a published name→Unicode list, which is the same standing as the 256-entry Annex D table
already embedded for exactly this purpose. It is also the same list the writer uses, so it cannot
drift from it — and it is not writer-fitting in the sense `check-writer-independence.py` polices,
because the list is a vendor-neutral published artifact, not the writer's output.

**Would it fire on ordinary English text?** No — not in any way that changes a character. Its
*trigger* (a code the CMap omits) is not rare: 13 of the 36 shipped PDFs have at least one partial
`/ToUnicode` **[measured]**. Its *effect* is empty unless the font's name resolves to something
other than `chr(code)` — and for Latin text the name *is* the letter (`/A`→`A`, `/comma`→`,`), so
the output is byte-identical. That is the test the disqualifier asks for, and it passes.

**Blast radius, measured:** over all 36 PDFs in `benchmarks/**`, the set of fonts where a
CMap-omitted code carries a name that resolves to a different, non-ASCII character is non-empty on
**4 documents — the four eq-* files, and no other document** (names involved: `integraldisplay`,
`summationdisplay`, `summationtext`, `radicalbig`, `vextendsingle`). Zero ordinary-English
documents are touched.

**Documents closed: 4 of 4**, on the measured character lists — `eq-integral-04` gains ∫7 ∑2 √1
(its `.docx` holds ∫7 ∑2 √2, the second √ already arriving via CMSY10's `ToUnicode`) **[measured
for the source side; the .txt counts are the repo's own measurement in 04chars §5]**;
`eq-matrix-05` gains ∣44 (exactly the 44 invented); `eq-inline-01` gains √1; `eq-mixed-06` gains
∫1 ∑1 √1.

## 4. What this does not do, and what I could not verify

- **t07 is a whole-file multiset, and I could not run the .txt leg.** The bench corpus
  (`/scratch/work/p2w/corpus`) is absent from this sandbox, no `.txt` artifact for these documents
  is in the repo, and there is no JDK, so the .txt side is taken from the repo's own measurements
  rather than re-measured here. The rule closes every character those measurements name; a fifth,
  unrelated character could in principle still fail a document. The one known candidate is
  `eq-mixed-06`'s final sigma (U+03C2 vs U+03C3) **[inferred]** — my glyph-truth run reads σ×5 on
  that file, so it may already agree, but I did not confirm it against a .txt.
- **It does not repair the writer.** If a font's `/ToUnicode` lies *and* its names are missing,
  the source side still contributes nothing; that defect stays where it is (t03/t07 lose it, and
  the honest place to say so is a check that counts unnamed glyphs, not a character multiset).
- **The alternative, if the rule is judged too large.** The smallest table-free variant — "a code
  the CMap omits is a code the font did not name for the reader, so contribute nothing" — is
  principled and costs 5 lines, but it closes **0 of 4**: it deletes the false `Z` and leaves the
  .txt's ∫ invented. The source side is not impoverished of *evidence* here (the glyph names are
  in the file); it is impoverished of a *name table*. Either the source side gets one, or the
  character cannot be reconciled at all — there is no third option that is not writer-fitting.
