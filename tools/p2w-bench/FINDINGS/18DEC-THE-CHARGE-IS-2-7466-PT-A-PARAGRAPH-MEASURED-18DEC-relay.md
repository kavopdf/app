# THE CHARGE IS 2.7466 pt A PARAGRAPH, AND IT IS NOT WHAT THE ENGINE ASSUMES — MEASURED, FOUR ARMS

18 Dec 2026, :10 relay. Stage A. Google refused **3 of 244**, LibreOffice refused **0 of 244**
(`gverify.py --report`). `[page-count]` is the only legal row and this run took it four times.
Nothing landed. Every number below is a Drive page count or a coordinate read off Google's own
export, not an impression.

## The number this repository has been missing

`pgfloor.py`'s docstring says it plainly: *"The per-paragraph charge Google actually applies is the
single unknown behind every page-count arm in this repo, and nothing has measured it directly."*
`tools/p2w-bench/pgcharge.py` (written this run) measures it. A probe is N identical paragraphs and
then one 10 pt `MARK` paragraph on a zero-margin A4 sheet; the MARK's own y is N × the charge.

    probe                                          N=0      N=100      N=300    charge
    empty paragraph, hairline w:line, nothing in it 9.71    284.37     833.68    2.7466 pt
    the engine's own carrier (one anchored drawing) 9.71    284.37     833.68    2.7466 pt
    1 pt text run, hairline w:line                  9.71    284.37     833.68    2.7466 pt

Identical to four decimal places. By run size, N=60, page 1 read:

    run      1 pt     4 pt     6 pt     10 pt     20 pt
    advance  2.7466   4.8828   7.3242   12.2070   24.4141
             1 pt run with w:before=100 tw (5 pt) -> 7.7466 = 5 + 2.7466, so w:before ADDS.

**The law.** Google advances `w:before + 1.2207 × size`, floored at a run of 2.25 pt, and ignores
`w:line` completely. 1.2207 is Calibri's own ascender + descender + line gap (1221/1000). LibreOffice
and Word advance `w:before + w:line`.

**What that means for the engine.** It writes `before = pitch − hairline` and `line = 1 tw`, so the
two readers advance `pitch` and `pitch + 2.7466`. On `041122-Account_Opening_Form` 552 paragraphs
carry `w:line="1"` with the whole pitch in `w:before`: 1 516 pt of growth on a 842 pt sheet. And the
model is wrong in both directions — `googleLineExcessTw`'s `Math.max(4f, 1.18 × size)` is **1.25 pt
too high at a 1 pt run** and **0.04 em too low above 6 pt**.

## Arm 1 — the paragraph mark's own size. NO EFFECT. Reverted.

172 empty hairline paragraphs on `041122` carry no `<w:rPr>` in their `pPr`, so the mark inherits
TableText's 10 pt (or the document's 11 pt) while the paragraph declares 0.05 pt. Writing
`<w:rPr><w:sz w:val="2"/></w:rPr>` into all 172 (tag `armB-18dec-relay`, suffix `relayB1`):

| document | HEAD | arm 1 |
|:--|--:|--:|
| 041122-Account_Opening_Form | 12 | 12 |
| Account_Opening_Form_Fillable_filled | 12 | 12 |
| Prakashan_Print_Fidelity_Handbook | 11 | 11 |

Google's laid height did not move either: 9262.0 pt both sides, page bottoms identical to 0.3 pt.
**Refuted by the measurement above**: Google bills the paragraph, not the mark, and it bills it
2.7466 pt whether or not the mark states a size.

## Arm 2 — `-Dp2w.lineRule=auto`. NO EFFECT on this set. Reverted.

Documented 08 Dec as "8 of 10 refused documents two pages to one". On `041122` (tag
`armE-18dec-relay`, suffix `relayE1`): **12 -> 12**, against a control converted from the same tree
with no flags (tag `armD-18dec-relay`, suffix `relayD1`) at **12**. The 08 Dec set is not this set.

## Arm 3 — delete the paragraphs that declare no height and draw nothing. NEUTRAL ON TWO, ONE WORSE.

173 / 195 / 10 paragraphs deleted from the three documents (`fold-zeroparas.py`, tag
`armF-18dec-relay`, suffix `relayF1`) — 475 pt of measured pure charge on `041122`:

| document | HEAD | arm 3 |
|:--|--:|--:|
| 041122-Account_Opening_Form | 12 | 12 |
| Account_Opening_Form_Fillable_filled | 12 | 12 |
| Prakashan_Print_Fidelity_Handbook | 11 | **12** |

`Prakashan`'s last page ends at 818.9 of 842.0 pt: 23 pt of headroom. Taking 27 pt off the pages
above it moved a `cantSplit` row across a boundary and bought a sheet. That is the same
non-monotonicity arms 1-3 of the 18 Dec :50 run hit, and it is the reason a "shorter is safer"
argument cannot be made here without a Drive count.

## Arm 4 — write the measured charge into `w:line`. HELPS IN THE FLOW, HURTS IN A CELL. Reverted.

`w:line` is what LibreOffice advances by and Google ignores. Setting `w:line` to the charge itself
(`round(1.2207 × max(2.25, size) × 20)` tw) and `before = pitch − that` makes BOTH readers advance
the pitch, and leaves LibreOffice's own output identical by construction. Flagged
`-Dp2w.chargeinline=1` and measured on the three (tag `armG-18dec-relay`, suffix `relayG1`):

| document | HEAD | arm 4 |
|:--|--:|--:|
| 041122-Account_Opening_Form | 12 | 12 |
| Account_Opening_Form_Fillable_filled | 12 | 12 |
| Prakashan_Print_Fidelity_Handbook | 11 | 11 |

No page moved, and the page bottoms say why — pages 7-10 got **taller**, not shorter:

    HEAD       [646.6, 653.3, 383.1, 644.9, 266.0, 218.1, 686.6, 434.4, 733.1, 119.4, 791.6, 0.0]
    arm 4      [646.9, 653.3, 385.1, 645.4, 266.0, 218.1, 839.3, 696.0, 737.4, 134.9, 788.9, 0.0]

**The rule is right in the body and wrong in a cell.** Inside a `w:tc` the row's own `w:trHeight`
governs and a cell paragraph's charge shows up only as row growth; writing 55 tw of `w:line` there
replaced a 1 tw line with a 55 tw one and every `hRule="atLeast"` row grew by it. Any arm built on
this number must be scoped to body-level flow lines, and that scope is the next run's first job.

## What this run establishes, and what it does not

1. **The charge is measured**: 2.7466 pt a paragraph, `1.2207 em` by run size, floor 2.25 pt, and
   `w:before` adds on top. Three separate constants in the engine can now be replaced with a number
   instead of a guess.
2. **The 041122 pair cannot be cleared by moving line boxes.** 552 of its paragraphs are already
   written at `w:line="1"` with the pitch in `w:before`; the growth is 1 516 pt and no arm above
   moved the count. The lever that is left is the one arm 4 named: body-only scoping.
3. **`Prakashan` is 23 pt from fitting** (last page bottom 818.9 of 842.0). It is the cheapest of
   the three and it was not the one this run tried to fix first.

## What this run did to the tree

`DocxWriter.java` is at HEAD — arm 4's patch was reverted rather than landed, because its cell
behaviour is measured worse and the engine must not carry an unmeasured change. Landed:
`tools/p2w-bench/pgcharge.py` (the measurement, reproducible in one Drive round trip),
`tools/p2w-bench/fold-zeroparas.py` (the post-processor, NOT wired into `corpus-convert.py`,
because arm 3 cost a document a sheet), and this file. `regress.py --check` PASS,
`regress-txt-gate.sh` PASS.
