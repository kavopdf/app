# The cell line box clears 5 of 13 sampled Google refusals — and every form of it tried today costs the LibreOffice corpus

**11 Dec 2026 · fixer slot 18:00 IST · STAGE A · `[page-count]`**

## The numbers this run started and ended on

Read from the tools, not from memory:

```
gverify.py --report : 244 verified | 13 pass every check | 205 fail | 26 refused (page count)
                      every record on engine 318146e030145fdf, the tree
gverify.py --matrix : LibreOffice 64 of 218 pass | Google 13 of 218
pending.py          : PENDING (253) - 206 closeable by a patch, 44 blocked on a Google measurement
classpick.py        : PENDING FIRST: 56 item(s)
LibreOffice refusals: 8  (benchmarks/gverify-lo/*.json, status page_count_refused)
```

So STAGE A is the only work, and the only row is `[page-count]`.

## What was already known, and what was missing

`FINDINGS/CELL-LINE-IS-THE-GOOGLE-OVERCHARGE-11DEC-fixer.md` had already measured the mechanism
and named the transform:

    Google Docs does not implement lineRule="exact" inside a cell. It lays the run's own line
    box - 1.30 em on DejaVuSans - whatever w:line says.  before' = before + line - natural,
    line' = natural.

It cleared `370_offer_letter` in a live Google render and was never landed. This run built it and
measured both legs on the full corpus. It is refuted, and the reason is a term the finding did not
have.

## Arm 1 — the transform as written. REFUTED on the LibreOffice leg.

Applied `PATCHES/CELL-NAT-LINE-BOX-11DEC-unlanded.patch` unmodified. Engine `932ff8e1c888addc`,
244 converted, 243 scored.

```
rank.py: REGRESSION: 24 document(s) worse than baseline
  electricity-bill                 28.83 -> 46.47
  mutual-fund-statement            19.50 -> 36.49
  mobile-bill                      29.56 -> 45.52
  price-list-right-aligned-amounts  2.08 -> 17.47
  417_rotate180_and_mirrored        5.50 -> 20.40
  invoice-line-items-qty-rate-amount 11.52 -> 25.28
  purchase-order                   18.44 -> 31.50
  370_offer_letter                  8.58 -> 21.04
  property-tax-receipt             32.49 -> 44.88
  insurance-policy-schedule         3.65 -> 15.92
```

"LibreOffice-identical by construction" is false, and the arithmetic says why: an exact line box of
height `h` puts the baseline at `h - descent`, and the engine's hairline box (0.069 em) is SHORTER
than a descent. The exact reader clamps, puts the baseline at `before`, and the transform — which
moves the box to the natural height and leaves `before` alone — lifts every paragraph by
`descent - hairline`. On an 8 pt run that is 1.3 pt; over 40 lines it is 53 pt.

## The Google side of arm 1, measured live through Drive — 5 of 13 refusals cleared

This is the number that did not exist anywhere in the record, and it is why the arm is worth
narrowing rather than discarding. Thirteen of the 26 refused documents were pushed through Drive on
engine `932ff8e1c888addc`: upload the `.docx`, copy it with `mimeType=application/vnd.google-apps.document`
(which is what converts it), export the PDF, count the pages.

| document | source pages | at HEAD | with the arm | outcome |
|:--|--:|--:|--:|:--|
| `370_offer_letter` | 1 | 2 refused | **1** | CLEARED |
| `price-list-right-aligned-amounts` | 1 | 2 refused | **1** | CLEARED |
| `script-devanagari-heavy-08` | 1 | 2 refused | **1** | CLEARED |
| `52_one_cm_margin_wide_body` | 1 | 2 refused | **1** | CLEARED |
| `payslip-label-left-amount-right` | 1 | 2 refused | **1** | CLEARED |
| `041122-Account_Opening_Form` | 9 | 13 refused | **12** | better, still refused |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 15 refused | **12** | better, still refused |
| `320_balance_sheet_statutory` | 1 | 2 refused | 2 | unchanged |
| `itr-computation-with-slab-table` | 1 | 2 refused | 2 | unchanged |
| `360_restaurant_menu` | 1 | 2 refused | 2 | unchanged |
| `401_trifold_brochure` | 1 | 2 refused | 2 | unchanged |
| `newsletter-3col-header-footer` | 1 | 2 refused | 2 | unchanged |
| `300_prescription_rx` | 1 | 2 refused | not measured | export failed (tool error) |

Five refusals from thirteen sampled. The construct is the right lever and the defect is real.

## Arm 2 — the descent put back, so the exact reader's baseline cannot move. ALSO REFUTED.

    before' = before + max(0, line - descent) - natural + descent,   line' = natural

which is the baseline of the exact reader, unchanged, in both branches of the clamp. Engine
`6acb035943ed34f3`, 244 converted, 243 scored.

```
rank.py: REGRESSION: 38 document(s) worse than baseline
  script-bengali-02               2.84 -> 83.10
  script-devanagari-heavy-08      1.69 -> 73.91
  script-telugu-03                3.67 -> 74.67
  script-malayalam-06             5.29 -> 72.99
  script-mixed-indian-07          6.39 -> 67.25
  76_devanagari_table            12.47 -> 69.99
  script-kannada-05               8.47 -> 65.63
```

Worse than arm 1, and the shape of it is the answer: **every one of the worst rows is a non-Latin
face.** The descent is a property of the FACE, not a constant of the document, and DejaVuSans's
483/2048 is not Devanagari's or Bengali's. This is the same defect that made `9f299c3cd` ("the auto
line box is scoped to the faces its constant describes") unlandable and it was reverted at
`d54dcf12b` — **a single constant for a per-face quantity does not work, in either construct.**

Do not retry arm 2 with a different constant. A different constant moves which faces are destroyed,
it does not stop them being destroyed.

## What is now true

* The Google refusal on a one-page table document is made by the CELL LINE BOX: Google lays
  `before + 1.30 em` per line where the engine wrote `before + 0.069 em`, and charges it again on
  every line. On `payslip-label-left-amount-right` the rows run 17.8 pt apart in Google against
  11.4 pt in the source, the table's foot lands at y=841.3 on an 842 pt sheet, and the 17 words of
  the footer go to page 2.
* Closing it needs the box Google lays. **Every form tried today pays for it in LibreOffice**, and
  the payment is the baseline, not the height.
* The per-face descent is the missing term, and it is not a constant.

## What would prove this wrong, and the next measurement

* A per-face descent (read from the embedded font's own `hhea`/`OS/2` metrics, not a constant) makes
  the exact reader's baseline provably identical for every face. **That is the next arm, and it is
  the only one of these three worth building**: `before' = before + max(0, line - descent(face)) -
  natural + descent(face)`, with `descent(face)` from the font program the writer already has.
* If that arm still moves a non-Latin document, the construct is not the lever and the refusal has
  to be paid by `w:trHeight` or by the pitch itself.
* A document that is refused today scores nothing, so a refusal cleared is strictly better than any
  share@5. Arm 1 is the first measurement in this repository of **five** refusals cleared in one
  build; that is the leverage figure the per-face arm should be judged against.

## The gate, which is why neither arm could land

Both arms were refused by `regress.py --check`, and on arm 1 the refusal is at least partly a false
positive: `scan-tilted-08`, `scan-form-shadow-06`, `scan-form-clean-05` and `hand-note-ruled-01`
appeared in the "worse" list while their `.docx` content hashes were unchanged. That gate defect is
fixed this run — see `11DEC-THE-GATE-CAN-TELL-UNCHANGED-BYTES-agent.md` — but it does not rescue
these arms: their 24 and 38 rows are real `.docx` movement, and both are reverted.
