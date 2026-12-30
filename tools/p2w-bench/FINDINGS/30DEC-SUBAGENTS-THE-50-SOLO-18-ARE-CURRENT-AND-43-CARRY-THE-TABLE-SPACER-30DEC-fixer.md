# Two subagent readings, 30 Dec 19:03 fixer slot — the 50 solo-18 records are current on bytes; 43 of the 50 carry the engine's table spacer

Both are read-only censuses. Files: `30DEC-SOLO-18-STORE-50.csv`, `30DEC-SPACER-CENSUS-50-SOLO-18.csv`.

## A — are the 50 solo-`18_displacement` records current against the engine in the tree?

**Yes, on bytes.** Every one of the 50 `benchmarks/gverify/<name>.json` records carries a `docxml`
that equals the sha256 in the committed `benchmarks/DOCX-HASHES.json` manifest (244 entries, stamped
2026-12-30T09:47:01). 0 mismatches, 0 missing. `_record_current()` decides on exactly that equality
(`gverify.py` 447-510: `if was: now = _docxml_sha(name); if now == was: return True`).

What IS mixed is the `engine` stamp: 39 records say `dc5072e4a11656a6`, 3 say `a4814b5246bc0114`,
6 say `6766bc0114fdab3b`, and 2 say the tree's `617f6a1e08ffe11c`. Dates: 42 on 27 Dec, 5 on 29 Dec,
3 on 30 Dec. So `gverify.py --report`'s "4 of 244 carry the engine stamp itself" and the "carried from
older engines" split are describing stamps, not bytes — the bytes are the tree's build.

**Nothing to re-measure here.** The 50 are not stale evidence; they are a mixed-engine *label* over
one build. (If a later run wants the label clean, `grestamp.py --stamp` is the tool that carries a
verdict onto the tree engine on a byte proof.)

## B — the spacer before the first table, across the 50

Built `.docx` for all 50 were recovered and hash-checked against the record's `docxml`: 32 from the
repo (`tools/engine-verify/--help/` etc.), 18 from the attempt releases that produced them.

| outcome immediately before the first `<w:tbl>` | documents |
|---|---:|
| **empty spacer paragraph** (no `<w:r>` at all) | **43** |
| a paragraph with text | 4 |
| no `<w:tbl>` in the document at all | 3 |

The 3 with no table: `334_patent_document`, `417_rotate180_and_mirrored`,
`53_single_space_body_15_headings`. The 4 with a text paragraph: `27_two_column_left_short_txtpos`,
`annual-review-2col-uneven-columns`, `legal-pleading-us-01`, `61_two_col_abstract_spanning`.

All 43 spacers are one shape — `w:after="0"`, `w:lineRule="exact"`, `w:rPr/w:sz w:val="2"`,
`w:beforeAutospacing="0"`, `w:afterAutospacing="0"`, and `w:before` ≈ 2.30 × `w:line` (ratio
2.182-2.332, median 2.30; `w:before` 2.40-52.35 pt, `w:line` 1.10-22.45 pt). That is the engine's
table spacer at `DocxWriter.java` ~10290 with `SPACER_SPEND_FRAC = 0.7`.

`w:before` does NOT track the displacement: `374_org_chart` has `w:before` 52.35 pt and `worst_dy`
52.2, while `price-list-right-aligned-amounts` has 3.75 pt and `worst_dy` 565.9. So the spacer's size
is not the class's magnitude — which is what attempt 76 then measured directly on 303.
