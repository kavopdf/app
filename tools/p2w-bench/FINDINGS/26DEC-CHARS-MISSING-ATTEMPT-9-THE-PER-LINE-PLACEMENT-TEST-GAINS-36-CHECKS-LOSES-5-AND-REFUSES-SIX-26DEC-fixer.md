# 26 DEC — `defect-group-big:chars-missing` attempt 9/10: the per-line placement test in the hoist flush gains 36 Google checks, loses 5, and takes Google page-count refusals 0 → 6 — REVERTED

**Run:** fixer, 26 Dec 15:26 UTC slot · **Row:** `defect-group-big:chars-missing` (8 → 9 attempts) ·
**Outcome: REVERTED**, engine back at `658d89848a3cca19`, corpus 244/244, `regress.py --check` PASS.

## The arm

Base: `FINDINGS/26DEC-HOIST-ARM-ATTEMPT7-RECONSTRUCTED.patch` (394 lines, applies clean at HEAD) —
the arm attempts 7 and 8 measured.

The change (the untried lever named in
`FINDINGS/26DEC-CHARS-MISSING-ATTEMPT-7-…-26DEC-fixer.md` §"What is left": "a per-line placement
test inside the flush (`flowFromBox`'s `ZERO_GAP_ANCHOR` branch, next to the
`thisBoxBottom <= prevBoxTop` test) — a construct, not a dose"):

* in `DocxWriter.flushHoist0()`, before `flowFromBox`/`flowRow` for a group:
  `hTop = min over group of (b.y - LINE_BASE * hairlinePt(b.size))`, `hPlace = flowTopPt(ctx)`;
  where `ctx.flowY >= 0f && !ctx.newPage && (hPlace - hTop) >= ZERO_GAP_FLOOR_PT` the group is
  **withheld** and written with `anchorBox(sb, p, hb, ctx)` — the wps:txbx box HEAD writes — instead
  of a flowed line;
* one new counter `Ctx.hoistWithheld` and one `-Dp2w.hoistDbg` print.

Rationale (read-only agent `defeA-02`, `FINDINGS/26DEC-defeA-02-HOIST-PERLINE-PLACEMENT-PREDICATE-26DEC-agent.md`):
the arm turns `ZERO_GAP_ANCHOR` off for hoisted lines (`!ctx.inHoist` at both sites) because the
anchor that rule writes is the box the hoist exists to remove — and that escape is the **only** one
for a **negative** gap, so a hoisted line whose own top is above the flow has its gap written as 0
and lands low by the whole overshoot. The positive gap-cap branch is NOT gated, so only the
negative-gap case lost its escape.

Arm patch saved: `FINDINGS/26DEC-HOIST-ARM-ATTEMPT9-WITHHOLD.patch` (429 lines).

## Measured

Built engine `118f257dd2e6ab53` (8 s), corpus converted 244/244 (4.0 min),
`corpus-changed.py --record`: **32 of 244** `word/document.xml` moved (the same 32 as attempt 8).

Google, all 32 measured (`gh release p2w-hoist-withhold-26dec`, `gcheck.py --suffix hw26a/hw26b/hw26c/hw26d --jobs 4`;
**26 scored, 6 REFUSED**):

* **36 checks GAINED on 13 documents** — `323_credit_card_statement` 36 → 42/47, `69_two_col_legal_numbered_clauses`
  31 → 35, `policy-2col-spanning-section-heading` 32 → 36, `gst-invoice-horizontal-rules-only` 32 → 36,
  `65_two_col_full_width_figure_caption` 34 → 37, `311_fir_police_form` 42 → 44,
  `041122-Account_Opening_Form` 26 → 28, `Account_Opening_Form_Fillable_filled` 24 → 26,
  `80_gstin_pan_cin_ifsc_table` 35 → 37, `331_pid_diagram` 33 → 35, `66_two_col_footnotes_bottom` 35 → 36.
* **5 checks LOST on 5 documents** — `66_two_col_footnotes_bottom` −23_line_pitch,
  `69_two_col_legal_numbered_clauses` −23_line_pitch, `eq-matrix-05` −26_text_overlap,
  `gst-invoice-horizontal-rules-only` −26_text_overlap, `policy-2col-spanning-section-heading` −47_margins.
* **SIX PAGE-COUNT REFUSALS (was 0)**: `322_mutual_fund_factsheet` 2 pages for 1,
  `330_cad_drawing_sheet` 2 for 1, `Prakashan_Print_Fidelity_Handbook` 11 for 10,
  `academic-paper-ieee-2col-abstract` 3 for 2, `legal-lineno-table-04` 2 for 1,
  `magazine-2col-pullquote-spanning` 2 for 1.
* LibreOffice, same 26: 11 documents move, **8 lose** (05_round −18 −59, 305 −18 −59, 311 −18,
  318 −18, 331 −04, 352 −18, 371 −18 −59, 400 −04, 60_page_border −18 −59, policy-2col −26 −43 −47 −59)
  and 3 gain.
* `gverify.py --report`: google clean 28 → 29, refused 0 → 6; libreoffice 75 → 72.
* `regress.py --check`: **REFUSED** — "5 document(s) whose bytes this change moved newly fail Google
  check(s) the committed verdict passed".

**REVERTED.** `DocxWriter.java` and `benchmarks/` back to HEAD, engine `658d89848a3cca19`, corpus
reconverted 244/244 (1.8 min), `gverify.py --report` google 28 / libreoffice 75 / refused 0 of 244
both gates, `regress.py --check` PASS.

## What it proved

1. **The withhold makes the page count WORSE, not better**: 6 refusals against attempt 8's 3 and
   attempt 6's 1. So the negative-gap lines are not the refusal mechanism, and a withheld box
   (a wps:txbx at its own y) costs the page MORE than the hoisted flowed line it replaces.
   The refusal family is closed to every narrowing tried so far: page-slack guard (attempt 7),
   single-line scope (attempt 8), per-line placement (attempt 9).
2. The loss set only shrinks from 8 documents to 5 — the predicate withholds some of the losers
   (60_page_border and legal-lineno-table-04 drop out of the loss list, but both are refused here)
   and does not separate the rest.
3. Attempt 10 is the row's last. Nothing in this attempt names a new mechanism: the refusal is a
   property of the hoisted page that no predicate over the box has separated.

## State left in the tree

`DocxWriter.java` at HEAD, engine `658d89848a3cca19` rebuilt, corpus 244/244 reconverted,
`benchmarks/gverify` and `benchmarks/gverify-lo` restored from git, `regress.py --check` PASS,
`snapshot.py` 68 frozen / **8 still open**.

## Subagents (2 this run)

* `defeA-02` — `FINDINGS/26DEC-defeA-02-HOIST-PERLINE-PLACEMENT-PREDICATE-26DEC-agent.md`:
  the per-line predicate used by this attempt, and the reading that the negative-gap case is the
  only escape the arm removes. Measured: the "line box taller than the pitch" story is NOT supported
  (a hairline box caps `err` at 0.6485 pt, below both lost checks' thresholds).
* `defeB-03` — `FINDINGS/26DEC-defeB-03-WHICH-FROZEN-ROW-CAN-MAKE-A-DOCUMENT-CLEAN-26DEC-agent.md`:
  computed from `benchmarks/gverify/*.json`: **no** one of the 8 open frozen rows, fixed alone,
  makes any document clean (0 for every row). `18_displacement` alone would take Google clean
  28 → 73 (208 docs fail it; 45 fail it and nothing else), and it is PARKED at 43 attempts since
  06 Dec.
