# t17 v3 fired on three lines the page really draws - v4 asks the page

Written 06 Dec 2026 by the fixer, on a fresh clone, corpus converted 244/244 on engine
`ebbffd9f8191d9ca`, structure run **before and after** on the same converted corpus.

## What v3 did

`t17_token_split` v3 counts any `.txt` line whose visible content is delimiters and nothing else
(`/ | \ - :`) as a token that was cut. Its docstring justified that with "No page draws a line whose
only content is a slash; such a line is always a fragment of the one above it."

**Measured: false for dashes.** A page does draw a dash rule as its own baseline.

| document | page, measured with PyMuPDF `get_text('words')` | .txt line v3 flagged |
|:--|:--|:--|
| `392_statistical_console_output` | `---` alone at y=227.0, **1 word** on that baseline | line 20 `'---'` |
| `71_invoice_space_aligned_no_rules` | `----------------------------------------` alone at y=165.0 and again at y=360.0, **1 word** each | lines 8 and 21 `'------------'` |

Both lines are what the page drew. Writing them is correct; v3 scored a genuine line as a defect on
3 of the 6 documents it failed.

## What v4 does

The test the docstring always wanted: a bare-delimiter line is a fragment only when the page does
**not** draw that string on a baseline of its own. The check already receives the page's words, so it
now groups them by baseline (`round(y,0)`), collects the ones whose whole text is delimiter-only, and
passes a `.txt` line that matches one of them.

## Measured, 244 documents, same converted corpus

| | before (v3) | after (v4) |
|:--|--:|--:|
| documents failing at least one structure check | **33** | **31** |
| `t15_page_width` | 22 | 22 |
| `t16_columns` | 7 | 7 |
| `t17_token_split` | 5 | **3** |
| `t18_structure` | 2 | 2 |

Now passing: `392_statistical_console_output`, `71_invoice_space_aligned_no_rules`.
Newly failing: **none** (checked by set difference against the v3 failing list, 33 names).

Still failing, correctly: `77_arabic_rtl_document` (`/` sits on the SAME baseline as
`رقم الفاتورة : 2025 0884 ME/INV/`), `78_mixed_english_devanagari_line` (`:` twice, no such baseline),
`script-mixed-indian-07` (`-` and `/`, no such baseline). Those three are real cut tokens.

## What this does NOT do

It changes no document's output. It removes two documents from a defect list they were never on,
which is why it lands without a corpus reconversion (`regress.py --check`: PASS, scope `txt`).
The 3 remaining t17 documents are the work; the writer-side wrap in `TxtWriter.appendTable`
(`line 1536`) was changed to break at a space and produced **byte-identical** output on all 10
documents converted with it - the bare-delimiter lines are not produced by that wrap at all, so the
next attempt on t17 must start from the three documents' own page geometry, not from the wrap.
