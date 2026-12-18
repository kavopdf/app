# The body-scoped line charge is refuted; one 0.75 pt bucket off every ruled row buys ONE page on two of the three refusals and nothing on the third

**Run:** fixer, 18 Dec 2026, stage A (Google refused 3 of 244, LibreOffice refused 0 of 244).
**Engine:** `4c4ab5349244b4f2`, tree and store agree; the store's `docxml` for all three refused
documents reproduces byte for byte from this tree through `corpus-slice.py --only` (checked, see §0).
**Measurement:** every Google page count below is a Drive round trip on a released build
(`gpage.py`), never a model. Every LibreOffice page count is `soffice --headless` on the same bytes.

---

## 0. The artifact the store measured is reproducible — and a bare `ConvertAll` is not it

`corpus-slice.py --only 041122-Account_Opening_Form` writes `word/document.xml` sha256
`eb49bacc387c0f0b…`, character for character the `docxml` in `benchmarks/gverify/041122-…json`.
A bare `ConvertAll <dir> <out>` on the same PDF writes `15b405aa11771585…` — a different document,
because the corpus path runs two POST-WRITE passes that `ConvertAll` does not:
`_merge_carriers` and `_merge_baselines` (`corpus-convert.py:471`, `:812`). The bare output is
4 026 209 bytes of `document.xml` against 3 989 019, and the difference starts where the engine
emits one carrier paragraph per anchored drawing instead of folding them.

**Anyone who builds an arm with `ConvertAll` by hand is measuring a document the store has never
seen.** Both arms below were built from the corpus path's own output, so the control reproduces the
store exactly (12 / 12 / 11 — measured, §2).

---

## 1. Arm A — the body-scoped line charge. REFUTED, and it closes the remainder the 18 Dec charge run left.

`tools/p2w-bench/bodycharge.py`. pgcharge.py's measured law is that Google advances a paragraph by
`w:before + 1.2207 * max(2.25, size)` and ignores `w:line`. The arm writes that charge into `w:line`
and takes the difference out of `w:before`, so

    LibreOffice advance = before + line   UNCHANGED by construction
    Google advance      = before + charge = before + line

It is the one construct in this family that cannot move the LibreOffice baseline. Attempt 4 of
18 Dec (chargeinline) applied it everywhere and the three documents got worse INSIDE tables
(page bottoms 7–10: 686.6 → 839.3, 434.4 → 696.0); the body scope was the untested remainder.

    document                                  HEAD   body charge    paragraphs rewritten
    041122-Account_Opening_Form                 12        12        14
    Account_Opening_Form_Fillable_filled        12        12        15
    Prakashan_Print_Fidelity_Handbook           11        11        30

LibreOffice, same bytes: 9 / 9 / 10, identical to HEAD — the invariance holds.

**Refuted, and the reason is structural, not a dosing error.** The paragraphs that cost Google the
page are the ones with `w:before = 0`: a carrier paragraph declares `before=0, line=1` and Google
lays 2.7466 pt on it. There is nothing in `w:before` to pay the charge out of, so the guard (never
make `w:before` negative) skips every one of them, and only 14–30 paragraphs per document have
anything to pay with. A construct that must move height out of `w:before` cannot reach a page whose
height is entirely in `w:line`.

---

## 2. Arm B — one bucket under every ruled row. One page on two documents, none on the third.

`tools/p2w-bench/rowbucket.py`. Google lays a declared `w:trHeight` at
`(round(pt/0.75)+1)*0.75` — always the bucket ABOVE the declaration (04 Dec, four tables, exact to
0.00 pt; the engine's own `laidTw()`). Declaring one bucket (15 tw = 0.75 pt) under makes Google lay
the declaration. The guard: only where the declaration still COVERS the cell's own content
(`max` over cells of `Σ(before + line)`), so LibreOffice cannot clip and cannot lose a line.

    document                                  atLeast rows   lowered   Google HEAD   Google arm
    041122-Account_Opening_Form                     88          79         12           11
    Account_Opening_Form_Fillable_filled            93          77         12           11
    Prakashan_Print_Fidelity_Handbook               79          66         11           11

Control and arm were released together (`bodycharge-18dec-relay`, `rowbucket-18dec-relay`) and
measured in one pass, so the renderer is the only variable. LibreOffice page counts: 9 / 9 / 10,
unchanged.

**So the deficit on the two forms is 2 pages, not 3, and one of them is a table row that the
bucket alone recovers.** What is left on 041122 / Fillable is the sheet that carries declared page
9's anchored shape layer: Google puts its text and 665 of the 680 `wp:anchor` drawings on one sheet
and the last carrier's 15 on the next. That split is not a table row and the bucket does not touch
it.

Prakashan does not move: its extra sheet is on declared page 9, which the model already reads as
mostly body flow (58 paragraphs, 11 anchors), not rows.

---

## 3. What the next run should do with Arm B, and why it is NOT landed

Applied to the whole corpus the arm lowers 66–79 rows per document on documents that are already
clean, and every lowered row moves LibreOffice ink 0.75 pt up — which passes the 5 pt tolerance on
row 1 and fails it from about row 8 down. That is the measured cost the engine's `ROW_RUNG_MAX_ROWS`
= 10 cap exists for (`very-long-single-column-table`: share5 2.36 → 38.84 with the rung on 99 rows).

So the landing form is **scoped to the page that overflows**, not to the corpus: take the bucket out
of a page's row declarations only when Google's laid height for that page exceeds the sheet, and
only up to the excess. The engine already computes both numbers — `ctx.googleExtraTw` against
`pageBudgetTw` (`DocxWriter` :2593, :2626, :2914) — so the arm is a scoped version of the rung at
`ROW_RUNG_UNDER_TW = 15`, not a new construct. That is the change this run measured the need for and
did not build.

## 4. What would prove this wrong

1. A Google render of Arm B on a page that does NOT overflow, where a page is lost — that would
   mean the bucket is not the page's excess but a general re-pitch, and the scope is mandatory for
   a different reason.
2. A Drive render of 041122 where the shape-layer sheet is whole at 11 pages — that would mean the
   split is caused by the flow above it, not by the anchors.

---

## 5. Arm C — the same bucket, scoped by a page-overflow model. REFUTED as a scope.

`tools/p2w-bench/rowbucket-page.py`. The scope is the right idea (Arm B cannot land corpus-wide),
so the question is whether a post-write pass can compute the scope itself: split the body at
`w:br type="page"`, lay each declared page with the measured law, and lower atLeast rows only on a
page whose laid height exceeds the sheet, only up to the computed excess.

    dry run over the corpus      6 documents touched, 53 rows lowered
    measured (rowbucketpage-18dec-relay, suffix sp1)
      041122-Account_Opening_Form            12 -> 12
      Account_Opening_Form_Fillable_filled   12 -> 12
      59_landscape_mixed_portrait             2 ->  2
      landscape-page-inside-portrait-document 3 ->  3
      newsletter-3col-header-footer           1 ->  1
      script-tamil-01                         1 ->  1

The blast radius is what it should be and the page is not recovered: the model reads the 041122
page as ~11 pt over, so it lowers 15 rows, and the page needs the ~59 pt the blanket arm spends on
79 rows. **A re-derivation of the overflow under-reads it; the scope has to be the engine's own
page-fit numbers** (`ctx.googleExtraTw` against `pageBudgetTw`, `DocxWriter` :2593, :2626, :2914),
which is where this belongs and where it was not built.

## 6. Where the three refusals stand after this run

    document                                  source  HEAD  best measured   construct
    041122-Account_Opening_Form                  9     12   11               bucket, blanket
    Account_Opening_Form_Fillable_filled         9     12   11               bucket, blanket
    Prakashan_Print_Fidelity_Handbook           10     11   11               -

Two of the three are one page from a construct that is measured and one scoping decision away from
landing. The third has no measured lever at all.

---

## 7. And the scope cannot be widened into a landing form either — measured

Arm C was re-run at FULL dose on the flagged page (`--full`: every eligible row on a page the
model flags, not only up to the modelled excess). The output is **byte-identical** to Arm C's on
all six documents, because the flagged page of `041122` carries only **15** eligible rows out of
the 88 in the document.

That is the answer to the whole family, and it is arithmetic rather than another render: **the
bucket does not work by repairing the page that overflows, it works by taking 0.75 pt off every
row of every table in the document, cumulatively.** The blanket arm lowers 79 of 88 rows and buys
a page; the page-scoped arm lowers 15 and buys nothing. A scope that only touches overflowing
pages therefore cannot buy the page, and a scope that touches every page is the blanket arm, which
moves LibreOffice ink 0.75 pt a row.

So the bucket is a construct whose Google gain and whose LibreOffice cost are the same 0.75 pt a
row, and there is no scope that separates them. **Do not rebuild it.** What it does prove is the
size of the deficit: the two forms are 2 pages over, not 3, and one of those two is 59 pt of
accumulated row bucket.
