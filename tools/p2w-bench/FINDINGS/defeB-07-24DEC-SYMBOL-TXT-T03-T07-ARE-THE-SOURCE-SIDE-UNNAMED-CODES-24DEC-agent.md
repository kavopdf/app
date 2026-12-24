# Prakashan_Print_Fidelity_Handbook — why t03_symbols and t07_symbol_counts fail

Read-only research, 24 Dec 2026. No repo file changed; the measurement used a patched *copy* of
`tools/p2w-bench/verify_txt.py` in /scratch/work (vt_patched.py). No engine run, no conversion.

## The source of the .txt

`tools/engine-verify/--help/Prakashan_Print_Fidelity_Handbook.txt` (46,125 bytes, 10 pages, 244 .txt
in that directory = the whole corpus) reproduces `tools/p2w-bench/txt/RANKING-TXT.csv` exactly:
t01 98.3, t03 421/390, t07 1169/1120, t12 88. `txt/FRESH.json` says the .txt corpus is current on
engine 869a5d96fa0b516d, 244 documents, 2026-12-24T08:01:15. To regenerate it:
`python3 tools/p2w-bench/txt-fresh.py` (runs corpus-convert.py, then verify_txt.py).

## The mechanism

- 10 pages, 22,239 glyphs walked by glyph_truth(). `declared = glyphs = 22239`, `from_glyphs = 0`,
  `unnameable = 0`: every span of this document falls through to the raw declaration.
- 72 glyphs on pages 1 and 8 (43 distinct codes) are drawn in Type0/Identity-H fonts whose
  /ToUnicode CMap OMITS the code (e.g. BNATPL+Noto-Serif-Devanagari, xref 197, has 47 bfchar
  entries and no entry for 0x25B; QXPZAC+Noto-Nastaliq-Urdu omits 0x3CC, drawn 13 times).
- PyMuPDF's two paths disagree: `get_texttrace()` answers U+FFFD, `get_text()` prints chr(code)
  as a character ('\u025b' for code 0x25B, '\u03cc' for 0x3CC, '7' for 0x37).
- 52 of the 72 are non-ASCII (31 distinct characters) — the t03/t07 population. The other 20 are
  ASCII ('7','=','4','<','H','E','.','1','>','I','V').
- The writer emits NOTHING for them: PdfToWord.GlyphCollector.processTextPosition (l.2239) gets
  u = tp.getUnicode() null, isJunk() sends it to decodeThroughFont (l.2993) which resolves nothing
  because the subset's glyph names are `glyph00603` etc., ligatureThroughGlyphs (l.3094) only
  knows f/i/l, and l.2273 `if (u == null || u.isEmpty()) return;` drops the glyph. Measured: the
  .txt carries 0 U+FFFD, 0 of the 31 characters and 0 of the 20 ASCII fallbacks.
- So the checker charges the writer for characters the page never drew: the page draws a
  Devanagari / Urdu conjunct glyph that neither side can name.
- The existing "unnamed code" arm (verify_txt.py l.1221) never fires because `_unnameable_codes`
  (l.391) only collects codes whose CMap entry IS U+FFFD, not codes the CMap omits.

## The 32 short characters (source count vs .txt count)

| code point | char | name | source | txt |
|---|---|---|---|---|
| U+00AC | ¬ | NOT SIGN | 2 | 0 |
| U+00E8 | è | LATIN SMALL LETTER E WITH GRAVE | 2 | 0 |
| U+0118 | Ę | LATIN CAPITAL LETTER E WITH OGONEK | 2 | 0 |
| U+012F | į | LATIN SMALL LETTER I WITH OGONEK | 1 | 0 |
| U+0136 | Ķ | LATIN CAPITAL LETTER K WITH CEDILLA | 1 | 0 |
| U+0139 | Ĺ | LATIN CAPITAL LETTER L WITH ACUTE | 1 | 0 |
| U+013F | Ŀ | LATIN CAPITAL LETTER L WITH MIDDLE DOT | 1 | 0 |
| U+014C | Ō | LATIN CAPITAL LETTER O WITH MACRON | 1 | 0 |
| U+016C | Ŭ | LATIN CAPITAL LETTER U WITH BREVE | 2 | 0 |
| U+0170 | Ű | LATIN CAPITAL LETTER U WITH DOUBLE ACUTE | 1 | 0 |
| U+0174 | Ŵ | LATIN CAPITAL LETTER W WITH CIRCUMFLEX | 1 | 0 |
| U+017C | ż | LATIN SMALL LETTER Z WITH DOT ABOVE | 1 | 0 |
| U+0184 | Ƅ | LATIN CAPITAL LETTER TONE SIX | 1 | 0 |
| U+019A | ƚ | LATIN SMALL LETTER L WITH BAR | 1 | 0 |
| U+01AC | Ƭ | LATIN CAPITAL LETTER T WITH HOOK | 1 | 0 |
| U+01C7 | Ǉ | LATIN CAPITAL LETTER LJ | 1 | 0 |
| U+01E5 | ǥ | LATIN SMALL LETTER G WITH STROKE | 1 | 0 |
| U+01EC | Ǭ | LATIN CAPITAL LETTER O WITH OGONEK AND MACRON | 1 | 0 |
| U+020A | Ȋ | LATIN CAPITAL LETTER I WITH INVERTED BREVE | 1 | 0 |
| U+0215 | ȕ | LATIN SMALL LETTER U WITH DOUBLE GRAVE | 1 | 0 |
| U+0222 | Ȣ | LATIN CAPITAL LETTER OU | 1 | 0 |
| U+0243 | Ƀ | LATIN CAPITAL LETTER B WITH STROKE | 2 | 0 |
| U+0259 | ə | LATIN SMALL LETTER SCHWA | 2 | 0 |
| U+025B | ɛ | LATIN SMALL LETTER OPEN E | 2 | 0 |
| U+025D | ɝ | LATIN SMALL LETTER REVERSED OPEN E WITH HOOK | 1 | 0 |
| U+0275 | ɵ | LATIN SMALL LETTER BARRED O | 2 | 0 |
| U+0282 | ʂ | LATIN SMALL LETTER S WITH HOOK | 1 | 0 |
| U+0298 | ʘ | LATIN LETTER BILABIAL CLICK | 1 | 0 |
| U+02B7 | ʷ | MODIFIER LETTER SMALL W | 1 | 0 |
| U+02BE | ʾ | MODIFIER LETTER RIGHT HALF RING | 1 | 0 |
| U+03CC | ό | GREEK SMALL LETTER OMICRON WITH TONOS | 14 | 1 |
| U+03CD | ύ | GREEK SMALL LETTER UPSILON WITH TONOS | 1 | 0 |

## Measured effect of the one change (patched copy)

| check | base | patched |
|---|---|---|
| t01_word_accuracy | 98.3 FAIL | 100.0 PASS |
| t03_symbols | 421 / 390 FAIL | 390 / 390 PASS |
| t07_symbol_counts | 1169 / 1120 FAIL | 1117 / 1120 PASS (0 short, 0 invented) |
| t12_word_invention | 23240 / 88 FAIL | 23168 / 96 FAIL |

## Blast radius, measured

All 34 PDFs in `benchmarks/corpus-extra/` (the only corpus PDFs in the repo) run before and after:
only Prakashan changes a verdict. The six eq-* documents are unchanged — their codes ARE named by
the font (/Encoding `dup 90 /integraldisplay put`), so the guard skips them, which is the rule
`FINDINGS/TXT-EQ-SYMBOLS-ARE-AN-UNNAMED-CODE-06DEC-agent.md` recommended.

The other 210 corpus PDFs are not in the repo (corpus-fetch.sh pulls them from release zips), so
their blast radius is NOT measured here.
