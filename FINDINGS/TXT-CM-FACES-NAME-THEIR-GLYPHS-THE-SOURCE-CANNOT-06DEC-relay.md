# The TeX faces name their glyphs; the .txt source side cannot read them

**06 Dec 2026, relay slot 10:28. Outcome: lead. Nothing landed; the instrument was reverted.**

## What was measured

Five of the thirteen .txt failures are documents that set their mathematics in Computer Modern.
The .txt is right and the SOURCE SIDE is wrong, and the census says so:

| document | check | source | txt |
|---|---|---:|---:|
| `eq-inline-01` | t07_symbol_counts | 7 | 8 |
| `eq-integral-04` | t07_symbol_counts | 12 | 22 |
| `eq-matrix-05` | t07_symbol_counts | 14 | 58 |
| `eq-mixed-06` | t07_symbol_counts | 57 | 62 |
| `Prakashan_Print_Fidelity_Handbook` | t07_symbol_counts | 1171 | 1120 |

On `eq-inline-01` the single "invented" character is **U+221A SQUARE ROOT** and nothing else:
`SRC {U+03C0: 5, U+2212: 2}  TXT {U+03C0: 5, U+2212: 2, U+221A: 1}`.

## Three independent readings of one glyph, and only one of them is the page

The glyph is CMEX10 code **0x70 (112)**.

1. **The page.** Rendered at 300 dpi (`/scratch/work/eq_crop.png`, 2000×163), the line reads
   `T = 2π√(m/k)`. It is a radical. This is the truth and it is not a reader's opinion.
2. **The font program.** The embedded Type1 PFA declares its own encoding in cleartext:
   `dup 112 /radicalbig put`. The glyph at that code is a radical, in the font's own words.
3. **The two readers.** `get_text()` reads code 112 through StandardEncoding and returns the
   letter **"p"**; `get_texttrace()` returns **U+FFFD** for the same glyph. Neither can name it.

The writer emits **U+221A**, which is what the page drew. `verify_txt.py` therefore charges it as
an invented symbol (`t07`), and the same substitution breaks word boundaries (`t01` 91.9 on
`eq-inline-01`, 84.0 on `eq-mixed-06`) and invents words (`t12`). One source-side defect is
being counted as three checks on five documents.

## Blast radius, counted not assumed

A census of all 244 corpus PDFs found **six** documents that use any `CM[A-Z]{2}\d+` face
(CMEX10, CMMI10, CMMI8, CMSY10, CMSY8), and **90** code→glyph-name entries in total across
them. Every entry was read out of the embedded font programs:

    cmex10 {0x0C: U+2223, 0x50: U+2211, 0x58: U+2211, 0x5A: U+222B, 0x70: U+221A}
    cmsy10 {0x00: U+2212, 0x01: U+00B7, 0x02: U+00D7, 0x6A: U+007C, 0x70: U+221A}
    cmsy8  {0x00: U+2212, 0x31: U+221E}
    cmmi10 / cmmi8 — Greek letters and italics, already named correctly by the reader

Most of the 90 are identity (a letter named as itself), so the table can only move the five
documents above.

## What was tried, and what it measured

`TEX_ENCODING` (the static table above, no new dependency), `_tex_table()` keyed like
`_annex_d`, a `tex_by` map built beside `facts`, and — because the trace cannot name the glyph —
a wildcard alignment: locate the span with `.` at each unnamed glyph, read the declaration's
character at that position back as the CODE, and name it from the table.

**Measured after the patch: no change on any of the five documents.** `eq-inline-01` still
`source=7 txt=8`. Debug instrumentation showed why: `tex_by` is populated and the span's face
resolves (`DBG span CMEX10 texmap True`), but the span **never reaches the alignment block** —
51 of the document's 946 glyphs pass through the mapped-span branch and none of them carries
U+FFFD, so the radical's span is dropped between the length guard
(`len(stext) != len(chars)`) and the wildcard search. The repair is one branch away, but it was
not proved, so it was reverted rather than left in the tree as dead code.

## What the next run should do, in one line

Put the TeX naming **before** the length guard: build `stext` with the face's table applied to
unnamed glyphs, and align on the declaration's characters rather than on `stext`. Then measure
the five documents and the corpus.

## Evidence left behind

* `/scratch/work/eq_crop.png` — the 300 dpi render of the equation line.
* `/scratch/work/cmex10.pfa` — the embedded font program, `/Encoding` in cleartext at byte 7275.
* `python3 tools/p2w-bench/verify_txt.py <pdf> <txt>` reproduces every number above.

## Not this run's work, recorded so it is not re-derived

The `.txt` store was re-scored for 20 documents by `txt_rank.py`'s rotation during this slot:
**244 scored, 231 clean, 13 failing — unchanged before and after.** No document's verdict moved.
