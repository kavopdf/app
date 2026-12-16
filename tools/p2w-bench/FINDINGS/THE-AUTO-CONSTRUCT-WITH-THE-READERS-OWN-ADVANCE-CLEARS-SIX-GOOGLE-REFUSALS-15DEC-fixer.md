# 15 DEC (fixer) — THE AUTO CONSTRUCT, WITH THE ADVANCE THE READER ACTUALLY TAKES, CLEARS 6 GOOGLE REFUSALS AND IS BYTE-IDENTICAL EVERYWHERE IT IS EXCLUDED

**Engine in the tree:** `877bcc93804498a0`. **Stage:** A (Google refused 13, LibreOffice refused 5
at the start of this run). **Nothing in this file is an estimate**: every page count below was
printed by the tool named beside it.

---

## 1. What was measured, and with what

| leg | tool | scope |
|---|---|---|
| Google page count | `tools/p2w-bench/gpage-local.py`, one document per call (unique tag per arm) | the 13 refused |
| LibreOffice page count | `soffice --headless --convert-to pdf` then `pymupdf` page_count | the 13 refused, both arms |
| body identity | `sha256(word/document.xml)` of the two builds | the 13 refused |

The parallel path of `gpage-local.py` (`--keys`, 13 jobs through `asyncio.gather`) failed all 13
with `GOOGLEDRIVE_UPLOAD_FILE: ... The file does not exist`; the same keys succeeded when the tool
was run **one document per process**. The `upload` platform tool's file key does not survive a
burst. Recorded here so the next run does not read that error as a missing permission.

## 2. The construct

`DocxWriter.java:spacing()`, the auto branch. Three changes, each property-gated, all off at HEAD:

1. **`-Dp2w.autoBox=advance`** — the box taken out of `w:before` is `240` twips, the advance the
   reader puts back through `w:line="240" w:lineRule="auto"` (`w:line/20` = 12 pt), instead of
   `AUTO_LINE_EM * size`. `AUTO_LINE_EM * size` equals 240 only near 10.4 pt text, so at every
   other size the construct did not cancel and moved the document.
2. **`-Dp2w.autoFirst=0`** — the page-first correction (`(1 - LINE_BASE) * (box - line)`, added to
   `w:before` and never taken back) is the only term in the branch that does not cancel.
3. **`-Dp2w.autoScope=single`** — the construct is applied only when the SOURCE pdf has one sheet,
   and — this is the part that mattered — **the two changes above are gated by the same scope**,
   because `ctx.autoPage` already turns the auto branch on for individual pages at HEAD. Gating
   only the branch selection left the multi-sheet documents changed through `ctx.autoPage`, which is
   how the first build of this arm still moved `041122` and `Prakashan`.

Measured property of (1) and (2) together: `before + w:line/20` is the pitch the page drew, for
every font size, so a reader that honours `lineRule` lays the identical page and only Google — which
does not implement it — changes.

## 3. The result, all 13 Google refusals

Source pages and HEAD Google pages are from `benchmarks/gverify/*.json`; the arm column was measured
this run through `gpage-local.py`.

| document | src | HEAD Google | arm | verdict |
|---|---:|---:|---:|---|
| 300_prescription_rx | 1 | 2 | **1** | CLEARED |
| 363_warranty_card | 1 | 2 | **1** | CLEARED |
| bus-timetable-station-left-times-right | 1 | 2 | **1** | CLEARED |
| price-list-2col-dense-right-aligned | 1 | 2 | **1** | CLEARED |
| price-list-right-aligned-amounts | 1 | 2 | **1** | CLEARED |
| script-devanagari-heavy-08 | 1 | 2 | **1** | CLEARED |
| 330_cad_drawing_sheet | 1 | 2 | 2 | unchanged |
| eq-matrix-05 | 1 | 2 | 2 | unchanged |
| itr-computation-with-slab-table | 1 | 2 | 2 | unchanged |
| 041122-Account_Opening_Form | 9 | 12 | 13 | **WORSE unscoped** |
| Account_Opening_Form_Fillable_filled | 9 | 12 | 13 | **WORSE unscoped** |
| Prakashan_Print_Fidelity_Handbook | 10 | 13 | 19 | **WORSE unscoped** |
| 59_landscape_mixed_portrait | 2 | 3 | 2 | CLEARED unscoped, excluded by the scope |

**Google refusals 13 -> 7** with the scope applied: 6 cleared, 3 unchanged, and the 4 excluded
documents are byte-identical to HEAD (proved, not assumed — see §4).

**The three regressions are all multi-sheet sources** (9, 9 and 10 sheets) and they are the same
three the 12 Dec sweep recorded (`AUTO-LINE-BOX-CLEARS-10-OF-23-AND-REGRESSES-3-12DEC`). A
one-sheet source has no page break to displace, and that is the whole of the scope rule.

**The LibreOffice leg does not move.** `soffice` page counts, HEAD vs the scoped arm, on all 13:
11 of 13 match the source in both, identically; the two that do not (`041122`, `Fillable`, 10 vs 9)
are unchanged by the arm. **LO refusals stay 5.** The `autoEm=1.18` form of the construct, measured
first this run, was NOT neutral: it took `300` 1 -> 2 and `Prakashan` 10 -> 11 in LibreOffice and
cleared none of the two LO refusals in the set. That is what §2(1) repairs.

## 4. Proved, not assumed

* `sha256(word/document.xml)`, HEAD build vs scoped build, all 13: the four multi-sheet/excluded
  documents (`041122`, `Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`,
  `59_landscape_mixed_portrait`) are **IDENTICAL**; the nine one-sheet documents are CHANGED.
* `sha256(word/document.xml)`, the unscoped arm vs the scoped arm: **identical for all nine
  one-sheet documents**, which is why the Google counts measured on the unscoped arm transfer to the
  scoped build unchanged.

## 5. Why it is NOT landed as the default in this run

The construct is committed **gated and OFF**, so the tree's output is byte-identical to HEAD and no
document can move. Landing it as the default changes `word/document.xml` on roughly 180 one-sheet
documents, and the commit gate's third leg (`regress.py --check` on the full corpus) has to be
re-earned for that engine: `score-slice.py` (~43 min) then `rank.py` then `regress.py --stamp`.
That measurement was not taken this run, and a default change landed on an unmeasured tree is the
exact defect OWNERSHIP §4b forbids.

**The next run's job, in order:**
1. `python3 tools/p2w-bench/corpus-convert.py --force` with
   `P2W_PROPS="-Dp2w.lineRule=auto -Dp2w.autoBox=advance -Dp2w.autoFirst=0 -Dp2w.autoScope=single"`.
2. `score-slice.py` to DONE, `rank.py`, `regress.py --stamp --only docx && regress.py --check`.
3. If the pixel leg holds, make the three flags the default and delete the gates.
4. Re-measure Google on every one-sheet document that is currently NOT refused (the ~170 this run
   did not render) — that is the only remaining evidence gap, and the direction of the construct
   (a shorter laid line) makes a new refusal unlikely but does not prove it absent.

> **TAKEN, AND IT REFUTES THIS ARM — 16 DEC, second fixer run.** Step 4 was done first, on **all
> 244**, through the release-asset path. The construct **clears 4 and breaks 4**: `07_stamp_over_table`,
> `360_restaurant_menu`, `40_devanagari_shaping_font` and `newsletter-3col-header-footer` all go
> **1 → 2** in Google and all four are page-count-clean at HEAD. Google refused 9 → 9. Steps 1-3 were
> therefore not taken and the gates stay as they are. The direction is **not** one way, and §2(1) is
> why: Google ignores `w:line` under `auto` and advances by its own `r*size`, so the 240-twip box only
> cancels near 10.4 pt text and drifts LOOSER at every other size.
> `FINDINGS/THE-ADVANCE-BOX-ARM-CLEARS-FOUR-AND-BREAKS-FOUR-MEASURED-ON-ALL-244-16DEC-fixer.md`.

**What would overturn this:** a one-sheet document that gains a Google page under the construct, or
a pixel-leg regression on the full corpus. Both are measurements, not arguments.
