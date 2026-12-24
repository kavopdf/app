# defect-group:symbol, attempt 2 of 6 (24 Dec) — a code the font's CMap OMITS is unnamed too

LANDED. `tools/p2w-bench/verify_txt.py`: the source-side census stops asserting a character
for a code the page's own font never named, when the font carries a /ToUnicode that omits it.

## What the row's document fails, before

`Prakashan_Print_Fidelity_Handbook`, `python3 tools/p2w-bench/verify_txt.py <pdf> <txt>` at HEAD:

    t01_word_accuracy   source=100    txt=98.3    FAIL
    t03_symbols         source=421    txt=390     FAIL
    t07_symbol_counts   source=1169   txt=1120    FAIL
    t12_word_invention  source=23240  txt=88      FAIL
    11/12 applicable, 7 passed, 1 abstained

## The mechanism, measured

* 72 glyphs drawn on pages 1 and 8, 43 distinct codes, in 14 Identity-H faces
  (Noto-Serif-Devanagari 0x25B, Noto-Nastaliq-Urdu 0x3CC drawn 13 times, Noto-Sans-Telugu
  0xAC, ...). Each font's /ToUnicode CMap **omits** the code — no bfchar entry, so it does not
  answer U+FFFD either. `_unnameable_codes()` only collects codes that ANSWER U+FFFD, so the
  existing unnamed-code arm never saw one of them.
* `get_texttrace()` answers U+FFFD for them (the glyph walk cannot name them); the writer's
  GlyphCollector gets a null Unicode, `decodeThroughFont` resolves nothing, and the glyph is
  DROPPED (PdfToWord.java l.2273). The .txt carries none of them.
* The declaration prints the CODE as a character: `chr(0x25B)` = 'ɛ' where the page drew a
  Devanagari conjunct, '¬' for 0xAC, 'ό' for 0x3CC. The source side was therefore asserting a
  character the page did not draw, and charging the writer for losing it.

## The change

`verify_txt.py` glyph_truth(), a new block after the U+FFFD arm:

* new `_cmap_named_codes(doc, xref)` — every code the font's /ToUnicode names (bfchar + bfrange),
  or None when the face carries no CMap at all.
* a drawn glyph (trace unicode 0 or U+FFFD) whose code is NOT in its font's CMap is counted per
  code; that many copies of `chr(code)` are removed from the declaration.
* guards, all read from the page: only a face that CARRIES a /ToUnicode; only a glyph the walk
  itself could not name; the declared count must equal the drawn count, or exceed it for a
  character above ASCII (measured: 'ό' is drawn 13 times by an Urdu omitted code and once as
  Greek text, declaration 14 — a multiset census, so removing the walk's own 13 leaves the real
  one). An ASCII code whose counts disagree is left alone: a digit the page also sets as text
  cannot be told from the code (the 20 ASCII fallbacks '7','=','4','<','H','E','.','1','>','I','V'
  stay in the census — that is why t01 is 98.6 and not 100).

## Measured, whole corpus, before and after

`python3 tools/p2w-bench/restamp_txt.py --run --force` (244 scored) then `--apply`:

    moved 1 document of 244
      Prakashan_Print_Fidelity_Handbook  t01 t03 t07 t12 -> t01 t12   (passed 7 -> 9)
    clean 240 -> 240,  worse: none

After: t03_symbols 390/390 PASS, t07_symbol_counts PASS. Remaining: t01 98.6 (dotted leaders,
the Telugu/Kannada/Gurmukhi words, the ASCII fallbacks above) and t12 89 — other defects, not
this one.

Gates: `bash tools/p2w-bench/txt-gate/regress-txt-gate.sh` -> GATE: PASS, 244 compared, 1
improved (400_comic_page_speech_bubbles rows 14 -> 15), no document worse.
`python3 tools/p2w-bench/regress.py --check` -> PASS (no engine change; the docx half is
untouched — verify_txt.py is not an engine file).

## A second defect found on the way, and fixed in the same run

`restamp_txt.py done()` wrote

        out[r["document"]] = r
        if (r.get("verifier") or "") != verifier_hash():
            continue    # scored by a different verify_txt.py - re-score it

— a `continue` as the last statement of the loop, so it did nothing and a row scored by an older
verify_txt.py still counted as scored. Measured: after this verifier change,
`restamp_txt.py --run --force --budget 250` scored 0 documents in 23 s and answered "every
document is now scored", while all 45,745 records in RESTAMP-TXT.jsonl carried an older verifier
hash — the exact defect the verifier field was added to end. Fixed: the loop now deletes the rows
whose verifier hash is not the current one. After the fix the same command scored 244 in 14 s.

## What would re-open the row

The remaining t01 (98.6) and t12 (89) on this document are not this mechanism: the lost words are
dotted leaders and the three Indic words plus the ASCII code fallbacks. The next arm is the
ASCII-fallback class ('7','=','4','<','H','E','.','1','>','I','V') where the code collides with
ordinary text — it needs a per-span position, and the positional pairing was measured to break
on page 8 (the Urdu face reorders: 31 of 68 flagged positions match the declaration, 37 do not).
