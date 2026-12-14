# The next arms on the 15 Google refusals, ranked — and the wall that is no longer the Google leg

**15 Dec 2026 · fixer slot · STAGE A · recorded from a research pass over the FINDINGS corpus**

This run measured one arm to the end and refuted it
(`FINDINGS/15DEC-FLOORED-EXACT-COSTS-17-GOOGLE-REFUSALS-MEASURED-ALL-244-fixer.md`). What follows is
the ranked shortlist a research pass produced from the existing findings, so the next run does not
have to re-read 1384 files to choose. **None of it is this run's own measurement** — every claim
carries the file that made it, and a claim with no file is marked *not established*.

## The wall has moved, and this is the important part

The full-corpus Google page-count leg was quoted at ~3.4 hours and was the mechanical reason six runs
ended "measured, not landed". **It is ~13 minutes** at `--jobs 12` when the leg counts pages only:
244 of 244 in four calls of ≤285 s, measured this run. The four Drive calls are latency, not work.

**The wall is now `score-slice.py`.** `regress.py --check` refuses an engine change until
`benchmarks/RANKING.csv` is re-measured on the engine in the tree, and a full score is ~43 minutes on
a multi-core pod — and this pod has **one CPU** (`nproc` = 1), so a conversion slice costs ~100 s per
50 documents and the score is the long pole by an order of magnitude. Every remaining arm needs that
leg to land, whatever its Google result. Until it is cheaper or parallel, no engine change can land
in a slot, and the Google leg being cheap does not change that.

## Ranked arms

**1. `newspaper-2col-fullwidth-headline` — stop charging the anchored band twice.**
Refused on **both** gates (Google 2 for 1, LibreOffice 2 for 1), so it is the only document in the 15
where one fix can move both counts. The band row is declared 11667 tw (583.35 pt) for a band the
page drew at 353.60 pt; the excess 4595 tw is matched to 0.05 pt by the cell's first paragraph
`w:before="3821"`, which reproduces the anchored picture's own band. The picture is drawn absolutely
**and** its band is written again as paragraph spacing.
`tools/p2w-bench/FINDINGS/13DEC-COLUMN-BAND-CLAMP-FIXES-ONE-SPREADS-ONE-REFUSED-relay.md` (clamp built
and measured: LibreOffice 2 → 1, but it moved a `w:before-after-pagebreak` count on Prakashan 8 → 9;
the finding's instruction is to fix the charge, not the row). Code: `columnPage()` at
`DocxWriter.java:3459`, `rowTw = max(cellTw)` `:3938`, `w:trHeight … hRule="exact"` `:3952`.
**Caveat: the clamp's Google half was never rendered.** One cheap Google leg settles it.

**2. `autoSlack` — fix the dead gate, then deepen the shave to 4000. Clears two, measured.**
`300_prescription_rx` 2 → 1 and `59_landscape_mixed_portrait` 3 → 2, both through Drive, with ink
identical to three significant figures on both documents
(`tools/p2w-bench/FINDINGS/1531-IS-NOT-THE-BOUNDARY-THESE-PAGES-NEED-4000-14DEC-fixer.md`). Two things
must be known before it is taken:
* the gate at `DocxWriter.java:2451` compares `googleExtraTwSeen` (hundreds–thousands of twips)
  against `pageBudgetTw` (8,000–17,000), so **the arm has never run** at HEAD
  (`tools/p2w-bench/FINDINGS/TWO-DEAD-GATES-IN-THE-PAGE-MODEL-ONE-CLEARS-A-REFUSAL-ONE-MOVES-NOTHING-14DEC-relay.md` §1);
* the 4000 probe used `-Dp2w.autoSlackAll` / `-Dp2w.autoSlackTw`, and **neither property exists in
  the tree** — verified this run by grep. They must be re-added or the constant changed.
Blast radius measured: 28 of 244 for the gate fix, 50 of 244 for 4000. Blocked on **scope**, not on
measurement: the arm should fire only on a page whose source page count is already known to be
violated, and no engine-side threshold expresses that
(`FINDINGS/REFUSAL-MAP-OF-THE-15-GOOGLE-REFUSALS-15DEC-agent.md` §3 U3).

**3. `401_trifold_brochure` — a full-sheet background as cell shading or a paragraph border, not an
anchored rectangle.** Every anchor construct is refuted (13 axes). The two unrun constructs are named
in `tools/p2w-bench/FINDINGS/401-SHAPES-CAUSE-THE-BLANK-SHEET-…-14DEC-fixer.md` §9.

**4. Per-face line height from the font descriptor.** The engine charges `GOOGLE_LINE_EM = 1.18`
(`DocxWriter.java:192`) while `LEADDBG face=NotoSerifDevanagari natEm=1.555` — ~0.375 em per line is
never charged. **No corpus-wide Google leg with a per-face prediction has ever been rendered.** It is
a modelling change, so it must be measured on the 229 documents that are clean today, not on the 15.

**5. One shape per drawn path instead of one per fragment.** Named as the next job on the multi-sheet
forms (`tools/p2w-bench/FINDINGS/THE-MULTI-SHEET-FORMS-ARE-EMITTED-OVER-BUDGET-13DEC-relay.md`).
Honest ceiling: stripping **all** drawings takes `041122` only 12 → 11, so coalescing alone cannot
close those three — it is a prerequisite.

**6. `eq-matrix-05` is a prerequisite, not an arm.** Its rewrite is abandoned and the ~650 pt
shortfall is not located (`FINDINGS/EQ-MATRIX-SHORTFALL-IS-NOT-IN-ITS-ROWS-14DEC-relay.md`). Every
shave arm on it measures the wrong quantity until that is measured.

**No open arm at all:** `330_cad_drawing_sheet`, `363_warranty_card`,
`itr-computation-with-slab-table`, `price-list-2col-dense-right-aligned`,
`price-list-right-aligned-amounts` (its declaration is already the source's exact 16.40 pt pitch —
the defect is downstream of the engine), `Prakashan_Print_Fidelity_Handbook`.

## Proven inert — do not retry

`pinShortParas()` before `pageFits()` (2 of 244 bodies, no page count moves) · `cellWrapLines()`
(declared, **no call site**) · the `anchorLine` term (248 tw against 5671 tw of slack) · a 20 pt
reserve on every rewritten page (clears zero) · `footPart` / foot band as a section footer ·
`w:cantSplit` stripping on 330 · correcting the 1 pt `w:sz=2` carry on the 041122 family · row-height
levers generally (`w:trHeight`, cell `w:line` — Google and LibreOffice charge the same cell row
height) · `atLeast` → `exact` as a byte patch (position-for-position identical) · even shave, ungated
and last-page-scoped · `autoSlack` at 1531 with the gate unfixed.

## Refuted — measured to work somewhere, and still must not be re-proposed

floored box as `exact` (LO 6 → 2, **Google 15 → 31**) · `autoEm` 1.45 and its guard-pinned form (73
documents worse, clean 13 → 0 on the 42-check Google leg) · `trHeight hRule="exact"` (LibreOffice
hard-clips) · pinned/unpaid cell growth (17 rose, 12 not refused in Google) · the corpus-wide
one-sheet auto box (costs `300` its LO page; `script-devanagari-heavy-08` share@5 1.69 → 93.21) · the
per-family `atLeast` lead (the reader-face form costs 81 documents) · flow `lineRule=auto` as a
default (costs 41 documents on the LO leg) · `AUTO-CELL-ON-REWRITE` and both narrowings (closes 5
Google refusals, costs 7 LO documents, buys a page count with ink — the finding's own line: *"The
next run should not re-measure this arm."*).

## Not established

The Google page count of the three multi-sheet forms: two 14 Dec runs on byte-identical
`word/document.xml` read 12/12/13 and 14/14/19, and the repository does not choose between them. The
hash-attribution fix in `gpage.py` removes the cause going forward but does not settle the past.
Also: whether the column-band clamp's Google side is real; where `eq-matrix-05`'s shortfall sits;
which construct clears 401; whether Google's `exact` → percentage floor is absolute or proportional
to font size; and a per-face line-height prediction, never rendered.
