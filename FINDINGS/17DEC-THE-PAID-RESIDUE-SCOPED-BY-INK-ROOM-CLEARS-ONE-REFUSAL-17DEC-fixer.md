# FINDING — the paid residue, scoped by the page's own ink room, clears one Google refusal and costs that document 2.34 points of LibreOffice position

**Run:** 17 Dec, fixer (`:50`), claimed 17:57 IST.
**Stage:** A — Google refuses 7 of 244, LibreOffice refuses 0 of 244. `[page-count]` is the only row.
**Engine at HEAD:** `cc26032089ec6e51` -> this commit `c30295016e4c2cac` (docx leg).
**Outcome:** LANDED. Google refusals **7 -> 6**. LibreOffice refusals **0 -> 0**.

---

## 0. The answer in one paragraph

`FINDINGS/17DEC-THE-DISCRIMINATOR-QUESTION-audit.md` named the one quantity that separates
`330_cad_drawing_sheet` (Google 2 pages, source 1) from `406_passport_mrz_page` (Google 1 page,
correct) — the white a page's own ink leaves on its sheet, `pageBudgetTw - round(pageInkBottomPt * 20)`,
254 twips on `330` against 2 614 on `406`. This run built the arm that quantity scopes and measured it.
The arm pays the residue the page's own arithmetic names, and it fires on exactly one document in the
corpus: **`330` goes 2 pages -> 1 in Google, 42 of 47 checks.** The price is 2.34 points of LibreOffice
share@5 on that same document (12.20 -> 14.54 on one build pair), recorded in `DEBT-JUSTIFIED.json`
because Google is the primary renderer and a page-count refusal is the defect the corpus is measured on.

---

## 1. The arm

Three edits, all in `DocxWriter.java`:

1. `PAGE_ROOM_MIN_TW = 1531` beside `GOOGLE_UNDERCOUNT_TW`, a **separate** constant on purpose — the two
   agree at 1 531 today and measure different things (a drawn height and a judged one), so a probe that
   moves one must not move the other.
2. `int autoOwedCellTw` carried out of the rewrite block (`owedTw` was a local).
3. A block after the `AUTOSLACK` arm: when the page was rewritten, owes cell growth above the
   `FOOTER_SHAVE_MIN_TW` floor with nothing paid (`autoUnpaidCellGrowth`, the flag the autoSlack scope
   already computes), its residue `writtenTw + googleExtraTwSeen + owed - pageBudgetTw` is inside
   `GOOGLE_UNDERCOUNT_TW`, **and** the white below its own lowest ink is under `PAGE_ROOM_MIN_TW`, the
   residue is paid with `shaveGapThatCanPay`. `-Dp2w.owedPay=0` restores the old bytes exactly.

`330`, measured with `-Dp2w.debugFlow=1`:

```
BUDGET written=11339 flow=11523 extra=766 pinned=654 cellGrow=1640 budget=11904
FOOTERGAP grow=1640 gave=0 auto=11746 budget=11904
AUTOPAGE exact=11339 google=12105 extra=766 budget=11904 auto=11746
AUTOSLACK slack=158 want=1373 gave=1373
OWEDRESIDUE owed=1640 over=875 room=168 paid=875
AUTOPAGE-FINAL spacing=9103
```

---

## 2. The first scope was REFUTED, and that is the useful half

The residue condition alone (`autoOwedCellTw > 0`) fires on **four** documents. Measured arm vs control on
one build:

| document | what the arm did | LibreOffice share@5 |
|---|---|---|
| `330_cad_drawing_sheet` | Google 2 -> 1 | 12.20 -> 14.54 |
| `374_org_chart` | nothing in Google (1 page either way) | **5.49 -> 15.17** (max displacement 5.28 -> 100.8 pt) |
| `marksheet-university-consolidated` | nothing in Google | 31.31 -> 31.31, max displacement 10.08 -> 79.2 pt |
| `table-across-page-break-repeated-header` | nothing | unchanged |

Three of four are pages Google already renders at their source count, so the wider scope is a trade with
no buyer — the same wall the relay's `OWEDPAY` arm hit, now with the fourth document visible.

**The discriminator that fixes it is already in the file**: `autoUnpaidCellGrowth` — growth above the
`FOOTER_SHAVE_MIN_TW` floor whose foot gap paid nothing. True on `330` (grow 1 640, gave 0), false on all
three (`374` grows 422, under the floor; `marksheet`'s foot paid 2 051 of 3 360; `table-across`'s paid
3 171 of 3 171). With that conjunct the arm reaches one document.

---

## 3. What was measured, and how

* **Blast radius, full corpus:** every one of the 244 documents converted with `-Dp2w.debugFlow=1
  -Dp2w.debugBudget=1`. `OWEDRESIDUE` prints twice in 606 pages — `330` and
  `table-with-rotated-header` — and `table-with-rotated-header` is **byte-identical to control**, because
  a later `pageBody` pass re-emits that page. So the set of documents whose bytes move is exactly `{330}`.
* **Arm vs control on one build**, `word/document.xml` SHA-256, `-Dp2w.owedPay=1` against `0`: one
  difference in 244.
* **Google:** the arm's `330` uploaded to Drive and exported (`gpage-local.py`), **1 page**, last ink
  560.1 pt — and collected by `gverify.py --collect`, which records **42/47** on the new bytes.
* **LibreOffice:** `soffice --convert-to pdf` on both legs, scored with `benchmarks/p2w.py measure_doc`.
* **Gates:** `regress.py --check` PASS (330 justified in `DEBT-JUSTIFIED.json`), `txt-gate` PASS
  244 of 244, `gverify.py --report` **google 6 of 244 refused, libreoffice 0 of 244**.

## 4. A trap this run walked into and out of: the frozen number is not this engine's

The table froze `330` at **7.08**; the tree's own **control** build — the arm switched off — reads
**12.20** on the same bytes. So of the reported `7.08 -> 13.18`, only `12.20 -> 14.54` belongs to the arm.
That is stated in the justification rather than hidden, and it is the reason the comparison that decided
this arm is arm-vs-control on one build and never table-vs-table.

Related and still open: **22 of 244 documents do not reproduce byte-identically between two builds of the
same engine.** A rebuild therefore "changes" them, and any table compared across builds mis-attributes
that difference to the arm. The corpus was rebuilt in full this run and all 244 re-scored from an empty
store, so the table describes this engine — but a future run that reads a byte diff as a blast radius
will be wrong on those 22.

## 5. What is left on Stage A

Six Google refusals, LibreOffice zero:

| document | Google pages | source |
|---|---|---|
| `041122-Account_Opening_Form` | 12 | 9 |
| `Account_Opening_Form_Fillable_filled` | 12 | 9 |
| `Prakashan_Print_Fidelity_Handbook` | 12 | 10 |
| `eq-matrix-05` | 2 | 1 |
| `itr-computation-with-slab-table` | 2 | 1 |
| `script-devanagari-heavy-08` | 2 | 1 |

`FINDINGS/17DEC-CONSOLIDATED-WHAT-IS-LEFT-ON-THE-7-REFUSALS-agent.md` carries the per-document record.
The next two candidates this run would take, in order: `script-devanagari-heavy-08` (add the measured
`NotoSerifDevanagari` 1.555 em to `loFaceEm` at `:961` — one line, falsifiable by one conversion) and
`itr-computation-with-slab-table` (let an over-sheet rewrite's payment reach a cell's top `w:before`).
