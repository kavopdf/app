# 18 Dec — the "text-box content costs the flow" rule is refuted on a document that passes, and eq-matrix's surplus sheet is 0.8 pt from the paper in that model

**Fixer run, slot claimed 02:53 IST.** Stage A (Google refusals zero, LO zero). This run landed the
hairline reserve tier (`c3e1ff785`, Google refusals 5 → 4, `itr-computation-with-slab-table` cleared).
Four refusals remain. This file is what the next run should not have to rediscover.

## 1. eq-matrix-05's ledger, read this run

    java -Dp2w.debugBudget=1 ConvertOne corpus/eq-matrix-05.pdf
    BUDGET written=8447 flow=8425 extra=4560 pinned=3904 cellGrow=3904 budget=16836
    AUTOPAGE exact=8447 google=13007 extra=4560 budget=16836 auto=8324
    AUTOPAGE ABANDONED - the rewrite paid nothing
    FLOW page=1 flowTw=8425 budgetTw=16836 overTw=-8411 needTw=8425

The model calls page 1 **8411 twips (420 pt) UNDER** the sheet, and even with Google's own extra
(4560 tw) it reads 13007 of 16836. So `eq-matrix-05` is **not a flow overrun and not a reserve
problem**: no dose of shave on this page can be justified by the model, which is why every shave arm
since 15 Dec plateaus on it. Its surplus sheet comes from what the 36 anchored `wps:txbx` shapes cost
Google.

## 2. The rule that looked right, and the document that kills it

`eq-matrix-05` carries 36 anchors, **35 of them text-bearing**, and their own heights are the page:

    flow 421.2 pt + text-box extents 419.9 pt = 841.2 pt of 842.0   (0.8 pt to spare, and Google
                                                                     renders 2 pages)

The census supports the shape of the idea: of the four refusals, all four carry text-bearing boxes
(041122 189, Fillable 192, Prakashan 349, eq-matrix 35), and 192 of the 240 non-refused documents carry
**none**. But 48 non-refused documents DO carry text-bearing boxes, and the rule fails outright on the
largest of them:

| document | flow pt | text boxes | sum of extents pt | flow + boxes | page 842 pt | Google |
|:--|--:|--:|--:|--:|:--|:--|
| `05_round_company_seal_curved_text` | 806.0 | 63 | 514.1 | **1320.0** | 842.0 | **1 page — passes** |
| `academic-paper-ieee-2col-abstract` | 283.6 | 51 | 521.4 | 805.0 | 842.0 | 2 pages — passes |
| `69_two_col_legal_numbered_clauses` | 178.2 | 36 | 348.4 | 526.7 | 842.0 | 1 page — passes |
| `eq-matrix-05` | 421.2 | 35 | 419.9 | 841.2 | 842.0 | **2 pages — refused** |
| `394_map_with_legend` | 812.0 | 0 | 0.0 | 812.0 | 842.0 | 1 page — passes |
| `382_architecture_diagram` | 547.5 | 0 | 0.0 | 547.5 | 842.0 | 1 page — passes |

`05_round_company_seal_curved_text` is 478 pt over the paper under this rule and renders one page.
**So Google does not stack anchored text-box heights in flow.** Any arm built on that arithmetic is
built on a false premise, and this table is the measurement that says so.

What survives is weaker and still useful: a page can carry 0 text-bearing boxes and be perfectly
modelled (`394` at 812 of 842 pt), and every document this pipeline still refuses carries many. The
discriminator is not the sum of the boxes; it is something about how the renderer treats a box whose
content duplicates a flowed line — `eq-matrix`'s 35 boxes hold 239 characters in 35 separate 12.5 pt
boxes, i.e. roughly one character each, while `05_round_company_seal`'s 63 boxes hold curved seal text.

## 3. What the next run has

* `eq-matrix-05` is a construct problem with the model 420 pt short of even noticing it. The honest
  next arm is a probe, not a patch: put ONE of `eq-matrix`'s 35 text-bearing boxes on a page of a
  document that passes and see whether the page count moves. Nothing in this repo has isolated a
  single box yet.
* The three forms and Prakashan are the same family (189 / 192 / 349 text-bearing boxes) and their
  surplus pages end with **no words at all** (`gverify --collect`'s census, 18 Dec 00:56 run).
* Do not re-run a shave or a reserve arm on any of the four. Measured here and in
  `18DEC-THE-THREE-UNGATED-CHARGES-ARE-EACH-MEASURED-AND-NONE-CLEARS-A-REFUSAL-18DEC-relay.md`.

## 4. The landed change, for context

`c3e1ff785` scopes the rewritten-page reserve to a page whose overrun is no more than the reserve
already in use (`p2w.autoreserve` 400) and pays `p2w.hairreserve` (1200) there. `word/document.xml`
moved on 5 of 244 (ungated: 47; overrun ≤ 1200: 10). `itr-computation-with-slab-table` Google 2 → 1
page, 44/47 checks; the other four at their page count and their exact check count; LO 1/1/1/4/1 at
source; `regress.py --check` PASS on the full corpus, `RANKING.csv` rescored 243/243 and stamped.

Reproduce the numbers above:

    python3 tools/p2w-bench/corpus-convert.py --ensure -j 6
    cd tools/engine-verify && java -Dp2w.debugBudget=1 -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" ConvertOne /scratch/work/p2w/corpus/eq-matrix-05.pdf /tmp/x.docx
    # text boxes: count <wp:anchor> elements containing <w:t>, and read <wp:extent cy=...> in EMU
