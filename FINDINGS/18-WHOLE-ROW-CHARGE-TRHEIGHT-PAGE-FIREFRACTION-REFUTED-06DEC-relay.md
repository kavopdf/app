# 18_displacement: the trHeight, page-foot and fire-fraction discriminators are all refuted - the patch stays unlandable

**06 Dec 2026 · relay fixer slot 17:17 IST · engine in tree (unpatched, `ebbffd9f8191d9ca`) · 14 documents
censused · NOT LANDED**

## Why this run existed

`18-WHOLE-ROW-CHARGE-FIRE-CONDITION-HAS-NO-DISCRIMINATOR-06DEC-fixer.md` closed the fire-condition
inputs and left three downstream candidates, naming #1 (`w:trHeight` hRule) "the cheapest thing to run
next - one conversion and no measurement". This run ran that, and the two cheap candidates beside it.
All three are refuted. Nothing is landable; the tree is unchanged on `app/`.

## The blocker this sits inside

`18_displacement` is the single biggest gate on the clean count: 25 documents fail *only* it and 14
more fail it plus `59_shape_anchor` (`classpick.py --leverage`, shapes table). The 05 Dec patch fixes
42 documents and regresses 6, with no discriminator between the two populations - so rule 3 forbids
landing it. On this tree the regression is visible directly: `price-list-2col-dense-right-aligned`
scores **share5 27.89** on the engine in the tree (measured this run, `p2w.measure_doc`, 11.6 s) against
**2.69 in `RANKING-BASELINE.csv`** - the baseline was captured with the patch in and the tree no longer
carries it. The tree therefore cannot satisfy rule 3 against its own baseline until either the patch
(or a narrower one) is landed.

## Candidate #1 - `w:trHeight` hRule - REFUTED

Hypothesis: `exact` rows clip and push (the six), `atLeast` rows absorb (the fixed). Census of
`<w:trHeight w:hRule=...>` over `word/document.xml` in `/scratch/work/p2w/out` (the engine in the tree):

| population | documents | hRule census |
|:--|:--|:--|
| the 6 that break | 6 / 6 | **100% `atLeast`** (89 rows, 0 `exact`) |
| the 8 that are fixed | 7 `atLeast`, 1 mixed | 146 rows: 144 `atLeast`, 2 `exact` (both in `363_warranty_card`) |

The broken population is *entirely* `atLeast` - the very rule the hypothesis says absorbs the paragraph
and does not move the row. The hypothesis predicts the opposite of what the data shows. **Refuted.**

## Candidate #1b - absolute row height (the "tall rows vs short rows" hint) - REFUTED

The prior run's prose said the fixed docs are "long tables of short rows" and the broken ones "rows are
tall". Absolute `w:trHeight w:val` (twips):

| population | rows | min | median | max |
|:--|--:|--:|--:|--:|
| the 6 that break | 89 | 70 | **320** | 570 |
| the 8 that are fixed | 146 | 168 | **328** | 8143 |

Medians differ by 8 twips (0.4 pt). There is no threshold on absolute row height that separates +25.20
from +7.22. **Refuted.**

## Candidate #2 - the row is the last row of a PAGE - REFUTED

Hypothesis: a fired row at a page foot forces a page break that moves everything after it. Page count of
all 14 documents (PyMuPDF, `/scratch/work/p2w/corpus`):

    the 6 that break : 1, 1, 1, 1, 1, 1 pages
    the 8 that are fixed : 1, 1, 1, 1, 1, 1, 1, 1 pages

Every document is a single page (pageH 842 pt). A single-page document has no page-foot row that forces
a break; the only "last row of the page" is the table's own last row, already covered by the last-row
census the fire-condition run printed (a small minority on both sides). **Refuted.**

## Candidate #3 (new) - per-row fire fraction - REFUTED

Hypothesis: the patch helps when a row is uniformly affected (most cells fire) and breaks when only a
few cells in a row fire (inconsistent tail placement misaligns the row). Using the fire counts the
fire-condition run already printed, divided by the row counts above:

| document | verdict | fires | rows | fires/row |
|:--|:--|--:|--:|--:|
| `price-list-2col-dense-right-aligned` | fixed | 245 | 41 | 5.98 |
| `bus-timetable-station-left-times-right` | fixed | 165 | 33 | 5.00 |
| `68_journal_wide_table_spanning` | **breaks** | 49 | 7 | **7.00** |
| `marksheet-subject-left-marks-right` | breaks | 12 | 20 | 0.60 |
| `salary-slip-corporate` | breaks | 36 | 22 | 1.64 |
| `326_itr_computation` | breaks | 28 | 16 | 1.75 |
| `600_reviewed_invoice_with_annotations` | breaks | 14 | 11 | 1.27 |
| `purchase-order` | breaks | 2 | 13 | 0.15 |

`68_journal_wide_table_spanning` breaks at **7.00 fires/row**, the highest fraction in the set - a
uniformly-affected row that still regresses. The hypothesis predicts it should be the safest document;
it is one of the worst. **Refuted.**

## What remains

Only candidate #3 from the prior finding is untested: `lastRowContentTw` in the diff
(`cellBeforeTw + lines * cellBoxTw + cellTailTw`). But that line only runs for `r == keepRows - 1`, and
the breakers fire mostly on non-last rows (last-row fires 2/12, 7/49, 4/36, 4/28, 0/2, 2/14). Removing
`+ cellTailTw` can touch at most those few last-row fires, so its ceiling on the +7.22 breaker
(`marksheet`, 2 of 12 last-row fires) is small. It is cheap to test (one line, one rebuild, 14
reconversions) but low-probability.

The productive conclusion: the whole-row-charge patch is not salvageable by any threshold on what the
branch can see - fire-condition inputs (prior run), row-height rule, absolute height, page position, and
fire fraction (this run) are all flat between the two populations. The next attempt on `18_displacement`
should stop tuning this patch and either (a) land it together with a *targeted* fix for the six breakers
in the same engine change, so rule 3 holds at the commit, or (b) take `18_displacement` on a different
mechanism entirely. The six breakers are forms/statements with a small number of fires per row; the
eight winners are wide dense tables with many - but `68_journal` breaks that shape, so any new rule must
explain it too.

## State left behind

* Corpus built and stamped this run: `244 documents converted, stamp written for engine
  ebbffd9f8191d9ca` (`corpus-slice.py --budget 250 -j 4`, 169 s, 75 converted). Before this run the pod
  had 169/244 and no stamp; `regress.py --check` now finishes in **10 s** and prints **PASS** (txt
  scope), where at run start it spent its full 240 s corpus budget and was killed.
* `app/` is untouched: `git diff --stat` on the engine is empty. The engine is the tree's own.
* No corpus pass was run against the patch, because a corpus pass on a change measured to break six
  documents is 43 minutes spent confirming a refusal.
* All measurements above are structural censuses of the tree's own output; the one share5 number
  (`price-list` 27.89) was measured directly with `p2w.measure_doc`.

## Cost

~1 min of censuses (unzip + regex over 14 `.docx`), one `measure_doc` (11.6 s), plus the 169 s corpus
build that unblocked the gate for this run.

---

## Addendum (same slot) - the slack-side guard built and measured: REFUTED

The discriminator agent proposed, as the one candidate the prior run left, a *slack-side* guard: fire
the tail only when the page left more room below the cell's baseline than the shortfall being paid
(`rowEdge[r+1] - cellBaseY`, in twips, `> deficitTw`), so the tail fires only where the row's slack is
below the ink. The theory: `price-list`'s ink is at the top (slack below, fire - fix), `68_journal`'s
single-line cells sit at the row's foot (slack above, decline - no regression).

It was implemented in `DocxWriter.java` (the guard computed at the patched hunk, `cellPlaced &&
slackBelow && parasAt < 2`), compiled (`build-engine.sh`, 37 s), and the six breakers re-converted
(`corpus-slice.py --only --force`) and re-scored with `p2w.measure_doc`:

| document | HEAD | unguarded patch | **with slack-side guard** |
|:--|--:|--:|--:|
| `marksheet-subject-left-marks-right` | 10.71 | 17.93 | **17.93** |
| `68_journal_wide_table_spanning` | 5.29 | 9.60 | **9.60** |
| `salary-slip-corporate` | 2.45 | 4.04 | **4.04** |
| `326_itr_computation` | 2.38 | 3.81 | **3.81** |
| `purchase-order` | 14.34 | 15.14 | **15.14** |
| `600_reviewed_invoice_with_annotations` | 51.25 | 51.95 | **51.95** |

Every breaker is byte-for-byte the unguarded result. The guard declined **none** of them: on all six,
`rowEdge[r+1] - cellBaseY` exceeds `deficitTw` at every fired cell, exactly the failure the agent's own
"what would falsify it" paragraph named. This confirms the deeper cause the agent flagged: on these
non-ruled tables `cellBaseY` is the writer's *constructed* baseline (`wantPt = LINE_BASE * pitch`), not
the page's, so `belowPt` is large by construction and carries no information about where the ink sits.

So the slack-side guard is refuted by direct measurement, and it is the **fifth** discriminator axis
(fire-condition inputs, trHeight hRule, absolute height, page-foot, per-row fire fraction) that is flat
between the six breakers and the fixers. The engine was reverted to HEAD (`git diff app/` empty) and
`out/` restored; nothing was committed to `app/`.
