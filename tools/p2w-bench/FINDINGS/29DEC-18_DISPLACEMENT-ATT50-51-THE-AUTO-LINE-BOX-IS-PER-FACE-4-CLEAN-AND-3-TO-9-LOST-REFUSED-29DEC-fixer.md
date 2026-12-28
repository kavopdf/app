# 18_displacement attempts 50 and 51 — the auto line box is PER-FACE. 4 documents CLEAN, but 3–9 documents lost a check and one became page-count REFUSED. REVERTED.

**29 Dec 2026 · fixer slot `:50` · Stage C** (Google refused 0 of 244, LibreOffice refused 0 of 244 at the
start; `snapshot.py` CLEAR; Google clean 30 of 244, LibreOffice clean 77 of 244) · engine in the tree
`d18f7d0f42813e8d` · **both arms REVERTED**

## The gate this run opened

`classpick.py` read the ceiling at **38 of 244** while `18_displacement` was skipped at 49 attempts:
206 of 244 documents fail a check that class owns, and no class classpick could hand out reached 243.
The run reopened it (`skip.py --reset 18_displacement`) — ceiling **244 of 244, 0 documents held back**
— and attempted the class.

## What the change was

`DocxWriter.java`: `AUTO_LINE_EM` (a constant 1.15 em) is the reader's single line box that the auto
construct subtracts from `w:before` (`before' = before + line - AUTO_LINE_EM*size`). Google lays the box
of the face it SUBSTITUTES, and that is a different number per face. Measured in Google (17 Dec and
20 Dec probes, baseline pitch from the exported PDF):

| face | Google em | face | Google em |
|---|---:|---|---:|
| DejaVuSerif | 1.2002 | NotoSans | 1.362 |
| DejaVuSans | 1.215 | NotoSansDevanagari | 1.304 |
| Liberation Serif / Sans | 1.200 | NotoSerifDevanagari | 1.555 |
| Courier New | 1.1328 | NotoSerifTamil | 1.561 |
| CMR10 | 1.236 | NotoSansTelugu 1.352, NotoSansTamil 1.240 | |
| Arial / Times New Roman | 1.150 (unchanged) | | |

`autoLineEm(face)` replaced `AUTO_LINE_EM` in `spacing()`, keyed on the paragraph's largest run
(`boxFace(runs)` → `faceName(...)`), passed at all four `spacing()` sites (flowRow, flowFromBox, the
string cell, `cellParaXml`). `-Dp2w.autoEmFace=0` reproduces the constant byte for byte.

## Attempt 50 — the whole table. 13 gained, 4 CLEAN, 9 LOST, 1 REFUSED.

Engine `04d809184c649a5f`, corpus 244/244 reconverted, **60 of 244** `word/document.xml` moved (against
a HEAD corpus built in this session and hash-checked 244/244 against `benchmarks/gverify`), all 60
measured in Google (release `p2w-faceem-29dec`, `gcheck.py --suffix faceem29`, 3 chunks of 20).

| | HEAD | attempt 50 |
|---|---:|---:|
| Google clean, whole corpus | 30 of 244 | **33 of 244** |
| documents gaining a check | - | 13 |
| documents becoming CLEAN | - | 4 (`310_court_judgment`, `313_power_of_attorney`, `321_auditors_report`, `legal-pleading-us-01`) |
| documents losing a check | - | **9** |
| page-count refused | 0 | **1** (`370_offer_letter` renders 2, source 1) |
| LibreOffice clean | 77 | **69** |

## Attempt 51 — narrowed to DejaVuSerif only. 7 gained, 4 CLEAN, 3 LOST, 1 REFUSED.

The rule is "if it refuses, drop the one change responsible and land the rest": DejaVuSerif is the face
with the cleanest measurement (1.2002, and 310/313/321 are DejaVuSerif-only and all three became clean
with no other face in the table). Engine `fbfbcf72c2d278ca`, **31 of 244** docxml moved, 30 measured +
1 refused (release `p2w-faceem2-29dec`, suffix `faceem2-29`).

| | HEAD | attempt 51 |
|---|---:|---:|
| Google clean | 30 of 244 | **33 of 244** |
| gained a check | - | 7 (310, 313, 321, 352, 370, 371, 405) |
| became CLEAN | - | 4 (310, 313, 321, 370) |
| lost a check | - | **3** |
| page-count refused | 0 | **1** (`370_offer_letter` 1 -> 2) |
| LibreOffice clean | 77 | **70** |

The three losses: `303_discharge_summary` +25_invisible_text, `312_affidavit_stamp_paper`
+59_shape_anchor, `315_gazette_notification` +18_displacement (it was CLEAN at HEAD: `n_out` 0,
`med_dy` 1.1 -> **-1.2, n_out 11** — the 1.2002 box over-shoots a document the 1.15 box already placed).

## What this settles

1. The per-face direction is REAL: three DejaVuSerif-only documents (`310`, `313`, `321`) go from
   42/42-minus-18_displacement to **42/42** on one table entry, with no other construct touched.
   That is 4 clean documents from 60 moved — attempt 49's constant 1.20 lost 38 documents for its 4.
2. It is NOT landable: at DejaVuSerif 1.2002 three documents get worse and one document (a one-page
   offer letter) spills to two pages. `regress.py --check` refuses on the five-document rule, hard
   rule 4d refuses first.
3. The em is not constant even within one face: `315_gazette_notification` is DejaVuSerif **6.5 pt**
   and is placed by 1.15 but over-shot by 1.2002, while `313` (10 pt) and `321` (9.5 pt) need 1.2002.
   A size-keyed table (not just a face-keyed one) is the next shape, and it must be measured at each
   size before it is written — the 1.2002 figure was measured at 10 pt only.
4. The flow path is NOT inert here (24 Dec recorded 0 of 244 moved for a flow-only face table): the 60
   moved documents include flow paragraphs, because `ctx.autoPage` sends flow lines down the auto
   branch. The face must be taken from `faceName(run.font)` — reading `run.font` raw returns the PDF's
   own name and moved **0 of 244** (measured this run: the first build of attempt 50 changed nothing
   at all, which is the second time that lookup has silently done nothing).

## Restored

`DocxWriter.java` at HEAD, engine rebuilt to `d18f7d0f42813e8d`, corpus reconverted 244/244 and
hash-checked 0 documents away from the HEAD build, `benchmarks/gverify/` and `benchmarks/gverify-lo/`
restored from git. `gverify.py --report`: **Google clean 30 of 244, LibreOffice clean 77 of 244,
refused 0 of 244 both**. Attempts 50 and 51 recorded `reverted`; the class is skipped again at 51 of 10.

## Sub-agents: 2 deployed, both landed

* `7Z4NNX946N834RXYPW0Z74KMAM` — every Google-measured per-face line-box ratio in the record. Found the
  17 Dec per-face table (Times New Roman 1.150, Liberation Serif/Sans 1.200, DejaVuSans 1.215,
  NotoSans 1.362, NotoSansDevanagari 1.304, NotoSerifDevanagari 1.555, NotoSerifTamil 1.561) and the
  20 Dec per-line step (DejaVuSerif 1.2002 in Google against 1.1641 in LibreOffice), and flagged the
  conflicts (Arial 1.150 vs 1.200; Liberation Serif 1.200 vs 1.277). That table IS attempt 50.
* `3W78Z7JEH69MRVYB9TNQZ00TJA` — for each of the 53 solo-18 documents: dominant face, size, auto/exact
  count, and whether the per-face correction has the right sign and magnitude. 35 of 53 are Times New
  Roman or Arial, whose em is 1.150, so the table is a no-op on them; it predicted 5 clears (310, 313,
  321, 342, 370) and 1 made worse (320). Measured: 310, 313, 321, 370 cleared; 342 lost 26_text_overlap
  and 59_shape_anchor. Its prediction that the drift is mostly NOT a line box (table-row growth, 6–38x
  the predicted slope on 341, 381, 374, 325, 320) is the reason 51 of the 60 moved documents did not
  become clean.
