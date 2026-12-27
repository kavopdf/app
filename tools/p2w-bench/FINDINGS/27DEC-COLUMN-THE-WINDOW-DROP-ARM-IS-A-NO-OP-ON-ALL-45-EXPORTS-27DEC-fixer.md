# 27 DEC — `defect-group-big:column`: the ±10 pt y-window drop (the arm coluB-01 named) is a
# NO-OP on the corpus — measured on all 45 Google exports, 0 gained, 0 lost

**Run:** fixer, 27 Dec 10:xx IST slot · read-only probe, nothing landed, no attempt spent ·
engine dc5072e4a11656a6, check code as committed in d31695677.

`FINDINGS/27DEC-coluA-01-coluB-01-COLUMN-NEXT-LEVER-AND-FONT-NO-LEVER-27DEC-fixer.md` (sub-agent
coluB-01) named the next column arm: drop the ±10 pt y window in the substitution guard's pairing,
`verify_google.py:3138`

    cand = [sb for sb in smap.get(k, []) if abs(sb[1] - b[1]) <= 10]

and pair each render line with the nearest source line of the same exact text key at any baseline
distance.

**Measured on all 45 Google exports of the tree's .docx (the only population the guard can move),
with the same `verify_google.py` the store is stamped with:**

| arm | gained | lost |
|---|---:|---:|
| window drop on HEAD (before attempt 7) | 3 (301, 326, 373) | 0 |
| window drop on top of attempt 7 (as landed) | **0** | **0** |

The 3 gains the window drop produces are the same three attempt 7 already clears (the unique-key
pair fallback and the two-pair floor reach them first); on top of the landed check it changes no
verdict in 45 documents. So the arm is refuted as a next step: it is not a lever, it is a
duplicate of the reach attempts 5-7 already have.

Remaining `60_text_column_right_edge` refusals (39 of the 45 measured) are not pairing failures:
they are `gcol < 3` (04_stamp_180deg_upside_down), `hit-fallback: 0 / kg_n = 0` (the widest source
line's text key occurs nowhere in the render column: 318, 322, magazine-2col, policy-2col,
script-gujarati-04, 14_stamp, 311's second column), `med >= SUBST_RATIO` (383, script-gujarati-04,
14_stamp — the render is not narrower), and the documents where the guard never runs because the
shortfall is in the over leg or the column has fewer than three lines.
