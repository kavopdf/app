# defect-group:audit — is any landable change left?

## 1. What the group is

A keyword bucket, not a defect class. `audit` is one of the `TOPICS` entries in
`tools/p2w-bench/findings-group.py:110` — words `audit, review, sweep, inventory`, `infra: True`.
The 15 files it collects (`0 patches`) span at least six unrelated subjects: the 23 Nov 15-attempt
deep audit and its index, two 23 Nov deep-audit passes, the dead-gate census, a height audit of the
15 Google page-count refusals, three page-count audits (16/17/18 Dec), an audit of a refuted
line-box re-parameterisation, two manual `.txt` audits, an audit of a `.txt` hoist patch, and a
pending-queue audit. No single document behaviour is named twice. The `landable=True` flag is the
script's string match, not a verdict: `00-READ-FIRST` says of itself *"Almost all of this audit
repeats work that already exists here"*.

## 2. One concrete, still-unlanded candidate

`FINDINGS/17DEC-PRINTED-NUMBERS-THAT-DO-NOT-DESCRIBE-THE-BYTES-audit.md` F1/F2/F3/F6/F7/F4. Read
against HEAD, every site it names is unchanged:

- `DocxWriter.java:2669` — `BUDGET written=` prints `writtenTw` from `spacingTw(pg)` at `:2643`,
  the pre-arm measuring pass (off by 3 592 twips on Prakashan p9).
- `DocxWriter.java:3540` — `FLOW overTw=` is `ctx.flowTw − ctx.budgetTw`, contradicting the
  `writtenTw` printed beside it (sign flipped on 041122 p6, 4 050 tw apart); `overheadTw` still
  computed once at `:2647`.
- `DocxWriter.java:2912-2917` — `AUTOSCOPE total=` still the `boxTw > 0 ? … : 0` ternary, printing
  `total=0` beside `cellGrow=3297`.
- `DocxWriter.java:2929` — `AUTOPAGE auto=` printed before the abandon test at `:2941-2953`.
- F4: only `p2w.autoSlack` (`:3014`) and `p2w.noshave` (`:3397,:3414`) exist; `CELLGAP`, `FOOTERGAP`,
  `OWEDGAP`, `BODYGAP`, `EVENSHAVE` have no switch.

Only F5's remedy landed (`AUTOPAGE-FINAL`, `:3571`). Nobody has tried the rest — debug lines only,
no byte change, zero regression risk. Verified by reading HEAD; not by building (no corpus in repo).

## 3. Why the group still cannot be closed by one change

The other 14 files are refuted or already landed. Quotes: "Two corrections — do not repeat these";
"U4 (the `spacerSplitTw` cumulative ledger) is refuted by measurement, not untried"; "U8
(`BREAK_WHEN_UNFITTABLE`) is refuted on the byte diff … 0 of 244 `document.xml` changed";
"AUDIT-LINE-BOX-REPARAMETERISATION": "Call sites — REFUTED"; "18DEC": "the engine's ledger describes
bytes that are never shipped". The two recommendations that remain (`MULTI-SHEET-CELL-BOX` scoped to
`docSourcePages > 1`; the `w:before` clamp at `fitPage:1900-1915`) were refused narrowly — LO 7
documents worse, "blast radius … never measured". The discriminator they point at is landed
(`PAGE_ROOM_MIN_TW`, `DocxWriter.java:1735`).
