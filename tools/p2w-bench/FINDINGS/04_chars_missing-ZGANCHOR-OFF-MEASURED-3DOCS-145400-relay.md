# `04_chars_missing` — the zero-gap anchor rule costs characters; measured in Google on three documents

**Measured 29 Nov 2026, 14:50 IST, from this pod's own engine build.** Every number below is a Google
Docs export measured by `probe.py` on a locally built `.docx` (no LibreOffice number anywhere). The
engine was not edited: the experiment is the engine's own switch, `-Dp2w.zganchor=false`, which turns
off the `ZERO_GAP_ANCHOR` branch at `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:4643`.

## What was measured

Same source PDF, same classpath, one JVM per conversion. "before" = `out/` as HEAD builds it;
"after" = the same tree with `-Dp2w.zganchor=false`.

| document | txbx before | txbx after | Google before | Google after | recall before -> after | share@5px before -> after |
|:--|--:|--:|:--|:--|:--|:--|
| `policy-2col-spanning-section-heading` | 124 | **0** | 34/42 FAIL | **41/42 FAIL** (only `18_displacement`) | 8.52% -> **100.00%** | 57.25% -> 51.03% |
| `academic-paper-ieee-2col-abstract` | 102 | **0** | 39/47 FAIL | **43/47 FAIL** | 29.87% -> **100.00%** | 59.61% -> 59.61% |
| `69_two_col_legal_numbered_clauses` | 72 | **0** | 34/42 FAIL | 34/42 FAIL | 32.46% -> 88.13% | 24.66% -> **43.31%** |

`policy-2col` before: `04_chars_missing` render=2586 characters missing, `45_char_accuracy`
render=9, `17_matched_runs` 62 -> 7, `59_shape_anchor` source=1 render=0, `60_text_column_right_edge`
and `10_font_sizes` also failing. After: none of those eight fail; `18_displacement` (which passed
before) is the only failure.

## What this says

1. **The anchor rule is the character carrier, confirmed causally in Google on three documents, not
   correlated.** With the rule off, every `wps:txbx` disappears from the package (124/102/72 -> 0)
   and the text layer recovers 100% of the source on two of three documents.
2. **The rule is a trade, not a free win.** On `69_two_col_legal_numbered_clauses` the same switch
   recovers 56 points of recall and costs 19 points of share@5px: the box was holding that page's
   lines at their own y, and a line in flow lands where flow is. This is the same trade the 24 Nov
   note describes from the other side, now with both sides measured on one engine.
3. **Blast radius, counted not guessed:** 48 of the 206 `.docx` in this pod's corpus output carry at
   least one `wps:txbx` (census run today over `out/`, `unzip -p ... | grep -c wps:txbx`). The ten
   largest carriers are 704, 378, 378, 126, 124, 102, 96, 94, 74, 72 boxes. Those 48 are the only
   documents a change to this branch can move; the other 158 cannot be touched by it.
4. A **global** flip is not the fix: `18_displacement` is worth 53.2 clean documents by
   `classpick.py --leverage` and the rule exists to serve it. What this measurement establishes is
   the size of the prize on the other side of the trade: 8 failing checks on one document and 4 on
   another, with the characters fully recovered.

## Next step (with the exact test)

The rule should anchor only where the box buys more position than it costs characters. The cheap
discriminator is the size of the placement error the box is correcting: `err` at
`DocxWriter.java:4647` is already computed and `ZERO_GAP_FLOOR_PT` is already the threshold.
Sweep it (e.g. 8 / 24 / 48 pt) over the 48 carriers only, converting with `-Dp2w.zganchor=false`
versus a raised floor, and probe the three documents above plus the four next-largest carriers
(`Prakashan_Print_Fidelity_Handbook`, `041122-Account_Opening_Form`, `60_page_border`,
`magazine-2col-pullquote-spanning`). Prediction, stated before the run: raising the floor keeps
`69_two_col`'s share where it is and still clears the boxes on the two column documents, because
their anchored errors are 108-139 pt, not 8-24 pt. If that prediction fails, the trade is real and
the ruling is an exemption, not an engine change.

## What would prove this wrong

A document that gains checks with the rule off and loses none, but whose `18_displacement` was
already failing before the switch — that would make the "position cost" claim empty and the flip a
plain win. None of the three measured here is that document: `policy-2col` and
`academic-paper-ieee` both passed `18` before and fail it after.
