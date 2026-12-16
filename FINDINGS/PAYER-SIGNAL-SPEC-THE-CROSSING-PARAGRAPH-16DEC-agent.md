# PAYER-SIGNAL-SPEC — the crossing paragraph

**16 Dec 2026. Read-only.** No build, no conversion and no Drive render was run (brief). Every claim
about the engine carries a `DocxWriter.java` line; every measurement carries the file it came from.

## The answer in one line

The signal that separates the page Google breaks from the page it lays correctly is **the first
paragraph or row on the emitted page whose Google top passes the sheet bottom — the crossing
paragraph**. Its own `w:before` is the payer: the only gap whose removal moves exactly the ink that
crossed, and nothing above it.

## Where it is computed today: nowhere, as a verdict

The writer holds only **page scalars**: `googleExtraTw` (`:1869`), the Google line charge, accrued per
line at `:5927` and `:6891` and read as `googleExtraTwSeen` at `:2397`; `cellGrowTw` / `cellGrowPinnedTw`
(`:1881`, `:1893`), accrued per row at `:10209` and `:10213`; and `writtenTw = spacingTw(pg)` (`:2373`),
one number for the whole page. Each is a total. None is attached to a position, so none can say *which*
gap crossed. That is what GOOGLE-FIT-RESERVE §3 means by "a charge, not a verdict".

Its ingredients do exist:

- the page walk in document order, skipping cells and text boxes: `spacingTw` `:694-729` — it keeps only
  the sum;
- the per-paragraph construct-aware walk: `autoBoxDeficitTw` `:781` calling `autoBoxDeficitOfParagraph`
  `:811` — a per-paragraph Google term, discarded into a scalar at `:2634`;
- Google's per-line box: `googleLineExcessTw` `:6235` (`GOOGLE_LINE_EM = 1.18f`, `:192`);
- the budget: `ctx.budgetTw` `:2306` = sheet − `PAGE_ROUNDING_TW` (`:564`), with every margin zero
  (`:4532-4534`).

What the writer pairs instead is a **page verdict** with a **positional payer**: `shaveLastGap` `:1323`
(the last top-level `w:before`; refuses outright when the page ends in a table, `:1338`),
`shaveLastBodyGap` `:1359`, `shaveBandGap` `:1292` (first paragraph after the last `</w:tbl>`, `:1294`),
`shaveFootRow` `:1223`, `shaveGapThatCanPay` `:1480`. The reverted arm exists in the tree in exactly
that shape: `:2750-2758` pays `GOOGLE_UNDERCOUNT_TW` (`:1514`, 1531) minus the page's judged slack out
of `shaveLastBodyGap`, scoped by `googleExtraTwSeen > 0`.

## Why the page-level form cannot separate, and this one can

The writer's own test — `writtenTw + googleExtraTwSeen + cellUnpaidTw > pageBudgetTw` (`:2472-2473`) —
fires on **93 of 244** documents while Google refuses **9** (GOOGLE-FIT-RESERVE §3). And no page-level
height orders the outcomes: 305 at 0.931 of its sheet fits, 300 at 0.953 breaks, 361 at 0.954 fits,
price-list at 0.955 breaks, 62 at 0.959 fits — every threshold scores 9/12, the degenerate answer
(LASTINK-PREDICTOR, "Discrimination test"). The separation must be construct-level, which is that
finding's own §4. A crossing test over construct-aware charges is the smallest change that gets there:
it keeps the writer's measured per-line and per-cell prices and asks where they put each paragraph,
rather than how much they add to a total.

## What it would select on the nine

On the six single-sheet refusals the writer's model says the page **fits**: model slack +172
(300_prescription_rx), +158 (330_cad), +400 (itr-computation-with-slab-table), +649
(price-list-right-aligned-amounts), +1328 (script-devanagari-heavy-08), +3829 (eq-matrix-05)
(PER-PAGE-AUDIT table, engine `81739de0`; the tree is `7cef7b3b4a2da27c`). **So today's signal selects
none of the nine** — the crossing does not exist until each paragraph is charged at Google's box.

Charged, it appears, and it lands in a **row**: on all nine the hairline lines are inside cells
(THREE-CANDIDATE §2 — script-devanagari-heavy-08: 11 body lines, 21 in one 7×3 table), and the pinned
cell growth is `:10213`. The crossing must also absorb the one-twip shape carrier (157 of them on
041122 p3, 35 on Prakashan p1 — PER-PAGE-AUDIT M1) and the flat-240 auto carrier (M2). The three
multi-sheet refusals are outside any gap's reach: 041122 reads 13,795 tw of excess against 13,768 tw of
gaps (`:1566-1567`), which `:1570` already assigns to "an arm that removes the cause".

For the 235 I cannot give a count from this slot: the nine's current `.docx` are not in the repo (each
committed copy's `word/document.xml` sha256 differs from the store's `docxml`), and the brief forbids a
build. The prediction is that the phantom height M2/M4 measure (−100.20 pt and −167.20 pt on 041122
p5/p6, −165.90 on Prakashan p9, −37.95 on 363_warranty_card) collapses the crossing on the 93 and
leaves the nine. That is a prediction, not a measurement.

## The single measurement that refutes it, in one build

Build once with the ledger behind a flag, convert all 244, and diff `word/document.xml` sha256 per
document against the tree build. **Refuted if any document Google does not refuse has its bytes
changed** — if the changed set is not a subset of the nine. The instrument is the reserve arm's own
count: 97 of 244, 92 of them not refused. The payer is the crossing row's own gap and nothing else;
when that gap cannot hold the whole debt the arm returns 0 rather than a partial shave. If the nine
need more than the crossing gap holds, the signal is not a payer and the debt belongs to a construct
(M1/M2), not to a gap.

No new constant is introduced. 1.18 em (`:192`), the 1500-twip pin floor (`:1593`) and the sheet budget
(`:2306`) are already in the tree, and no rule above names a document.

## Limits

Google's page counts are the store's (15 Dec), not re-measured here. The per-page audit's numbers are
from engine `81739de0`; the reserve arm's from `19282927258e6ed6`; the tree is `7cef7b3b4a2da27c`. The
nine's side of "what it would select" is therefore derived from recorded measurements, not from bytes
on this pod.
