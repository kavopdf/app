# Hoist v6 - the same-before merge clause: 5 Google gains, 0 lost, 0 page-count refused - LANDED

**28 Dec 2026 · fixer slot 19:16 IST · 04_chars_missing attempt 8 · KEPT**

## What was built

Hoist v5 (`FINDINGS/TXBX-HOIST-V3-28DEC.patch` + the v4/v5 fixes its two findings describe:
`anchorBox` width clamp under `ctx.inHoist`, `flowFromBox` zero-gap anchor restoring
`flowY`/`lastBaseline`/`lastLinePt` under `ctx.inHoist`, and `merge-baseline-paragraphs.py`
`_continues` at `0.75 * natural`) was re-applied to HEAD, then one change on top:

`merge-baseline-paragraphs.py` `_continues(p, head)`: a collapsed-line fragment ALSO merges when
`before + line < natural` **and** its `w:before` equals the group head's `w:before`.

Why: v5 was one document and one check from landing - `65_two_col_full_width_figure_caption`
34/42 -> 33/42, lost `23_line_pitch`, because its 0.944 continuation was dropped by the 0.75 gate.
Measured on the v5 build, across all 244 converted .docx, 15 fragments sit in [0.75, 1.0) and only
four of them carry the head's own `before`: `65_two_col` i=9 (192 == 192) and `66_two_col_footnotes_bottom`
i=8/10/13 (189/189, 201/201, 189/189). `eq-inline-01`'s three fragments (0.778, 0.778, 0.829) carry
before 183 against heads of 245/258/437 and stay out. The clause is scoped to `before + line < natural`
- without that scope it also merges ordinary consecutive body lines (101 fragments in 22 documents).

## Measured - Google, release `p2w-hoistv6-28dec`, suffix `hoistv6` / `hoistv6b`, 13 of 13 moved docs

| document | HEAD | v6 | delta |
|---|---:|---:|---|
| 323_credit_card_statement | 36/47 | **42/47** | +6 checks |
| 322_mutual_fund_factsheet | 35/47 | **37/47** | +2 |
| academic-paper-ieee-2col-abstract | 38/47 | **39/47** | +1 |
| eq-inline-01 | 33/42 | **34/42** | +1 |
| policy-2col-spanning-section-heading | 32/42 | **33/42** | +1 |
| 65_two_col_full_width_figure_caption | 34/42 | 34/42 | restored (v5 lost 23_line_pitch) |
| 66_two_col_footnotes_bottom | 35/42 | 35/42 | - |
| 041122, Account_Opening_Form_Fillable_filled, 400_comic, 69_two_col, Prakashan, gst-invoice | - | - | unchanged |

0 lost, 0 page-count refused (google refused 0 of 244, libreoffice 0 of 244).

**The clean count does not move: Google 30 of 244, LibreOffice 75 of 244.** No document became clean
(each still fails other checks); 11 check-instances were gained and none lost.

## Gates

* engine `d18f7d0f42813e8d`; corpus 244/244 reconverted (`corpus-slice.py`), 13 of 244 docxml moved
* full p2w measurement re-run on this engine (`gate.py --budget 240` x9, 243/243 scored): **OK: no regressions against baseline**
* `gverify.py --lo-stale 244`: all 244 LibreOffice verdicts re-measured on the tree engine
* `regress.py --stamp` then `regress.py --check`: **PASS - nothing got worse in both formats, and the table matches this engine**
* `txt-gate/regress-txt-gate.sh`: GATE PASSED (txt engine unchanged; .txt 242 of 244)
* selfcheck: 0 broken tools

## What the next run knows

* The hoist arm now lands with no Google loss. Its gain is 11 check-instances across 5 documents, no
  clean document - the 04_chars_missing class still fails 61 documents.
* The merge gate is still a heuristic pair: `0.75 * natural` OR (ratio < 1.0 AND `before == head.before`).
  A fragment at 0.75-1.0 that does NOT share the head's before is still not merged (e.g. 322, 69, Prakashan,
  academic, policy fragments), and those documents still gained from the hoist.
