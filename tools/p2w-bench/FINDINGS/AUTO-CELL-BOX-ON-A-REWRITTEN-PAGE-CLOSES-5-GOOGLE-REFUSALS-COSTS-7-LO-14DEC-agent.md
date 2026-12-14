# The cell box on a rewritten page closes 5 Google refusals and costs 7 LibreOffice documents — measured, saved, not landed

14 Dec 2026 · fixer slot 18:59 IST · engine in tree `ee5a5b45773ee07f`
**Stage A.** Google refused **15** of 244, 13 pass every check. LibreOffice 66 of 229 pairs pass.
Pending 234. Patch: `PATCHES/14DEC-AUTO-CELL-ON-REWRITE-CLOSES-5-REFUSALS-COSTS-7-LO.patch`.

## The mechanism, and why it is the right one

`DocxWriter` re-lays a page in the auto construct when the exact model says Google overruns it
(`ctx.autoPage`, `DocxWriter.java:2217`). The re-lay covers the page's FLOW paragraphs only:
`autoCellBoxes()` is `LINE_MODE == 2`, and the default `LINE_MODE` is `exact`, so every TABLE CELL
on that page is written with `lineRule="exact"` — which Google does not implement, and answers with
its own line box on top of `w:before`.

On a page whose content is a table, that is the whole page. Measured on
`bus-timetable-station-left-times-right` with `-Dp2w.debugFlow=1`: the rewrite fires (exact 16159,
google 17458, budget 16836) and the emitted `word/document.xml` carries **7 auto paragraphs against
166 exact ones** — 166 of the page's 173 paragraphs are cells. The rewrite pays 2224 twips of its own
model height and Google's render does not move at all.

The arm: on a page the rewrite already chose, lay the cells in the auto construct too. Scoped by
`ctx.autoPage`, so no page that fits today is touched; `-Dp2w.autoCellOnRewrite=0` restores HEAD's
bytes.

## Measured in Google, through Drive, one document at a time

`.docx` → Drive (Google Doc) → export PDF → the 42-check instrument. Before is the committed
verdict on HEAD; after is the arm.

| document | HEAD | arm | page count |
|:--|:--|:--|:--|
| `bus-timetable-station-left-times-right` | 35/42, refused 1→2 | **41/42** | **PASS** |
| `price-list-2col-dense-right-aligned` | refused 1→2 | **40/42** | **PASS** |
| `363_warranty_card` | refused 1→2 | **39/42** | **PASS** |
| `59_landscape_mixed_portrait` | refused 3→2 | **40/42** | **PASS** |
| `price-list-right-aligned-amounts` | refused 1→2 | **39/42** | **PASS** |
| `itr-computation-with-slab-table` | refused 1→2 | 40/47 | still 1→2 |
| `330_cad_drawing_sheet` | refused 1→2 | 38/47 | still 1→2 |
| `Prakashan_Print_Fidelity_Handbook` | refused 10→13 | 27/47 | 10→11 (two sheets back, still refused) |
| `Account_Opening_Form_Fillable_filled` | refused 9→12 | 22/47 | 9→11 (one sheet back, still refused) |

**5 of the 15 refusals close**, and two more lose a surplus sheet without clearing. `041122-Account_Opening_Form`
was probed and its export is on disk but the run did not collect a verdict for it, so nothing is
claimed for it.

## Measured in LibreOffice, whole corpus, and this is what stops it

`score-slice.py` over all 243 scored documents on the arm's engine, then `rank.py`:

    rank.py: 243 rows, 243 scored
             electricity-bill 28.83 -> 44.26
             mobile-bill 29.56 -> 44.44
             mutual-fund-statement 19.50 -> 34.17
             price-list-right-aligned-amounts 2.08 -> 15.46
             invoice-line-items-qty-rate-amount 11.52 -> 23.44
             property-tax-receipt 32.49 -> 44.40
             64_newspaper_uneven_columns_ad_boxes 5.67 -> 17.57
    rank.py: do not commit - the table got worse and the gate will refuse it.

The tool printed more above those seven; these are the seven it ended on, quoted as printed.
`price-list-right-aligned-amounts` is the sharpest: it is one of the FIVE the arm clears in Google
(2.08 → 15.46 on the LibreOffice leg), so the arm buys a page count with ink.

**Why the cells are the damage and the flow lines are not.** The auto construct is pitch-preserving
only when `before + line >= AUTO_LINE_EM * size`: then `before' = before + line - 1.15 em` and
LibreOffice lays `before' + 1.15 em = before + line`, exactly the pitch the page drew. When the
pitch is TIGHTER than the box, `spacing()` floors it (`if (b < 0) { lineOut = before + line; b = 0; }`)
and LibreOffice then lays the face's own box, which is taller than the pitch — the page grows. Cell
paragraphs are where the tight pitches live (a 15 pt headline in a 13 pt row), which is why the flow
re-lay has never shown this and the cell re-lay does.

**That suggests the narrowing, and it is a mechanism, not a threshold:** apply the cell box only when
`before + line >= AUTO_LINE_EM * size`, i.e. never on a paragraph whose box the auto construct cannot
hold. That case is exactly the one where LibreOffice is guaranteed to move. It is not measured yet,
and a run that tries it should score the corpus before spending Drive trips.

## What is NOT claimed

* The arm is **not landed**. Google refusals on the tree are **15 → 15**, LibreOffice unchanged, no
  document became clean. The tree is back on HEAD, the corpus reconverted on `ee5a5b45773ee07f`, the
  `benchmarks/gverify/` records the arm produced were reverted so the store still describes the tree,
  and `regress.py --check` PASSes.
* The 9 Google verdicts above are real measurements and are kept as exports under
  `/scratch/work/p2w/gverify/gd/` and `/scratch/work/p2w/probe-docx/`; they are not in the store
  because the store must describe the tree, not an arm.
* No claim is made about the other 113 documents whose `word/document.xml` the arm changes. 5 of 15
  refusals is measured; the LO cost is measured on the full corpus; the Google cost on the other 113
  is NOT, and that is the second reason it cannot land this run.

## The narrowing this run proposed, tried and refuted in the same slot

The finding above proposed: apply the cell box only when `before + line >= AUTO_LINE_EM * size`,
the one case where the auto construct provably leaves LibreOffice's pitch alone. Implemented as
`PATCHES/14DEC-AUTO-CELL-PITCH-NARROWED-121-OF-244-NO-SEPARATION.patch`, built, converted over 244.

    documents whose word/document.xml changes:   122 without the test  ->  121 with it

**One document.** The floor case is not where the damage lives, so the pitch test does not narrow it.

The second candidate discriminator — how wrong the model is about the page — does not separate the
two populations either. `-Dp2w.debugFlow=1`, one conversion each, on the HEAD engine:

| document | exact | google | extra | budget | Google's verdict |
|:--|--:|--:|--:|--:|:--|
| `electricity-bill` | 16249 | 17528 | **1279** | 16836 | correct page count |
| `mobile-bill` | 16219 | 17557 | **1338** | 16836 | correct page count |
| `mutual-fund-statement` | 16249 | 18484 | 2235 | 16836 | correct page count |
| `property-tax-receipt` | 16283 | 17922 | 1639 | 16836 | correct page count |
| `64_newspaper_uneven_columns_ad_boxes` | 16120 | 16971 | 851 | 16836 | correct page count |
| `bus-timetable-station-left-times-right` | 16159 | 17458 | **1299** | 16836 | **refused 1 -> 2** |
| `price-list-2col-dense-right-aligned` | 16215 | 17148 | 933 | 16836 | **refused 1 -> 2** |

`electricity-bill` at 1279 and `bus-timetable` at 1299 are the same page as far as the engine can
tell, and one of them is refused by Google and the other is not. **No engine-side number in this
file separates a page the cell box helps from a page it costs**, so the arm cannot be scoped by the
writer: the only signal that does separate them is a Google render, and a writer cannot have one.

That is the honest end of this arm. It is a trade of 5 refusals against 7+ documents, and the
scoping that would make it a patch does not exist inside the engine. The one scope that does exist
is the catastrophic-model-error scope the landed `c3cb849af` already uses
(`googleExtraTwSeen > pageBudgetTw`), and it cleared exactly one document.

The next run should not re-measure this arm. It should look at the two documents that print no
`AUTOPAGE` line at all — `401_trifold_brochure` (judged 6233 tw of a 11904 tw sheet, Google calls
the sheet full) and `script-devanagari-heavy-08` — because those are not the rewrite's problem and
the rewrite cannot reach them.
