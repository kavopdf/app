# THE CELL-GROWTH ARM IS 70 PT BETTER ON ONE DOCUMENT AND WORSE ON FIVE, AND THE GATE COULD NOT SEE EITHER

**21 Dec 2026, relay slot (fixer `:10`) · engine `bd92cc904b0c3beb` (HEAD) · arm engine `2649b59322e4ffe8`**
**Row:** `regression:351_omr_answer_sheet`, attempt 5 of 5 — recorded `reverted`, row closed.
**Release measured:** `fix21dec-cellgrowth-armb`, suffix `armb21dec`, six documents, Google through Drive.

---

## 1. What was built

`PATCHES/19DEC-CELL-GROWTH-OVER-THE-DECLARED-LINE-8-CLEAN-2-REGRESSED.patch`, applied unchanged to HEAD.
It adds `googleLineGrowthTw(size, declaredTw)`: the per-row cell line-excess charge
`googleLineExcessTw(size)` is charged only where the cell declares **less** than Google's own line box,
and returns 0 where the cell already declares a full box (`declaredTw >= 1.18 em`).

For `351_omr_answer_sheet` the cell is 15 rows of 5.5 pt digits in a 12 pt (`w:line="240"`) box, so the
old code charged `googleLineExcessTw(5.5) = 6.11 pt` a row — **1830 twips** of invented growth — into a
page whose table both renderers lay at the declared pitch.

## 2. What it measures, before and after

Google, both sides measured through Drive on the same instrument; "before" is HEAD's committed record
(measured 12:17–12:36 today, `docxml` current on this build), "after" is the arm.

| document | Google | runs out of tolerance | worst pt |
|---|---|---|---|
| `351_omr_answer_sheet` | 40/42 → 40/42 | 65 → 65 | **85.4 → 15.1** |
| `314_tender_rfp_boq` | 44/47 → 44/47 | **69 → 70** | 44.6 → 44.6 |
| `325_demat_holdings_statement` | 46/47 → 46/47 | **80 → 81** | 56.7 → 56.7 |
| `326_itr_computation` | 44/47 → 44/47 | **72 → 73** | 78.9 → 78.9 |
| `333_datasheet_spec_tables` | 45/47 → 45/47 | **112 → 113** | 56.8 → 56.8 |
| `381_incident_report_timeline` | 45/47 → 45/47 | **63 → 64** | 96.6 → 96.6 |

LibreOffice: `351_omr_answer_sheet` **41/42 → 42/42** — `18_displacement` gained, the document becomes
clean on the second renderer. The other five are unchanged in LibreOffice.

On `326_itr_computation` the movement is not one run: `ANANYA RAO` and `Place: Bengaluru    Date:
18-03-2024` move **25.62 → 38.07 pt** and `e-Filed under the Digital Signature of t` joins the
out-of-tolerance set at 39.87 pt.

## 3. Why the five get worse — the mechanism, measured in the bytes

Each of the five gains exactly **one** `w:before` the invented charge had been shaving off:

| document | the gap the arm restores |
|---|---|
| `314_tender_rfp_boq` | 5922 tw (296 pt), the address block at the foot of the page |
| `325_demat_holdings_statement` | 8691 tw |
| `326_itr_computation` | 5969 tw |
| `333_datasheet_spec_tables` | 5711 tw |
| `381_incident_report_timeline` | 7301 tw |

None of them is a page top: `w:before-after-pagebreak` and `w:before-first-para` are **0 in all five
before and after**, and the added paragraph is body text, not inside a `w:tc`. The gap is real — the
source PDF has the block there — and Google lays it about 12 pt away from where the page drew it.

So the arm is geometrically right and still not landable: **no document gets worse** is the rule, and
five documents do, by a measured amount, while nothing becomes clean in Google.

## 4. What the previous run could not see, and what now can

The 21 Dec fixer report says of these same five documents: *"NOT ONE CHECK LOST OR GAINED on any of
the five"* (44/47 → 44/47, five times). That was true and blind.

`18_displacement` is **one** check that passes only when **every** matched run is inside the 4-run
budget. A document already failing it keeps its count however much fidelity it loses — and the same
blindness applies in the other direction, so the arm's 70 pt gain on `351` was invisible too.

`regress.py` now reads the two numbers the records already carry. New clause `displacement_worse()`:
a document whose Google `n_out` **rose** is refused, unless its failing-check count **fell** in the
same change (a measured fidelity cost that buys a check is the trade every coupled fix here makes;
one that buys nothing is not). Tested both ways this run:

* on the arm: **REFUSED**, naming all five with `runs out 69 -> 70, worst 44.60 -> 44.60 pt`;
* at HEAD: **PASS**, no false refusal.

**And it must not be gated on `HEAD_STALE`.** `HEAD_STALE` holds the committed rows whose
`word/document.xml` this build does not emit — which is *exactly* the set of documents the change
altered. Gated on it, the guard approved all 33 changed documents and found nothing. Displacement can
only move when the bytes move, so the changed set is the one case a before/after comparison is for.
The first version of this clause had that gate and returned `[]` on an arm that had just cost five
documents; it was caught by running it, not by reading it.

## 5. What is left on this row, and what it costs to try it

The remaining 9.56 pt on the digit rows is **Google's own line growth over 5.5 pt runs**, not the cell
charge: attempt 4 (`p2w.pitchinline=1`) refuted the cell-pitch route (digits 0.5 pt out → 1.7 pt out).
Any further arm on this document has to remove the invented charge **and** leave the five documents'
shaved gaps shaved, or give Google a construct it lays at the declared pitch. Both are new arms, not a
sixth dose of this one. The row is closed at 5 of 5 and `skip.py --reset regression:351_omr_answer_sheet`
is how a later run reopens it.

## 6. The state this run leaves

* engine reverted to `bd92cc904`, corpus reconverted on it (244/244, 4.1 min, 6 workers);
* the six records restored to their HEAD measurements — `_verdict_on_this_build` true for all six,
  `google-leg: all 244 results carry the engine in the tree`;
* `regress.py --check` **PASS**;
* `351_omr_answer_sheet` back at Google 40/42 (`18_displacement`, `59_shape_anchor`), LibreOffice 41/42.
