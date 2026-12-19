# The last sheet's table spacer is a floor, not a fraction — measured, and not landed

19 Dec 2026, relay run (claim 06:16). Row: `page-count:041122-Account_Opening_Form`
(STAGE A: Google refused 3 of 244, LibreOffice refused 0 of 244). Attempts 28 and 8.

This is the arm the 05:19 run's finding named as next, written as a general rule and measured on
both renderers. **It is not landed, and the reason is stated in §5: the docx table cannot be
re-measured in this slot.** The patch is kept at `PATCHES/spacer-last-sheet-floor-19DEC.patch`.

## 1. The rule

> A page must leave one line box of paper below its own lowest ink. When it does not, the page's
> last table spacer gives up exactly the shortfall, and nothing else. The arm runs only on the
> document's LAST sheet.

Three parts, each with a reason rather than a preference:

* **The measure is the page's own ink, not the writer's sum.** Every existing arm in the family is
  gated on `writtenTw > pageBudgetTw` or on `googleExtraTwSeen` crossing the budget. The refused
  page passes both: `BUDGET written=12392 flow=12433 extra=79 pinned=16 budget=16841` — 4408 twips
  (220 pt) of slack by the writer's own model, while Google answers with a 12th sheet. The writer's
  sum charges a table by its `w:trHeight`; the renderer lays the row at its content.
* **The dose is a floor of 240 tw (12 pt).** 240 tw is one line box at the 10 pt body size most of
  this corpus is set in, at the 1.18 em `GOOGLE_LINE_EM` Google actually lays. The arm pays
  `240 − room`, so a page with 8 pt left pays 4 pt and a page with 12 pt left is not touched at all.
* **The scope is the last sheet.** A spacer on an interior page that pushes its block over costs
  nothing the reader sees — the next page absorbs the block and the sheet count is unchanged. On
  the last sheet there is no next page, so the push invents one, and because the block under the
  spacer is a table followed by an inkless carrier the invented sheet carries no ink at all: the
  blank page. Measured on this document, page 3 of 9 has 84 tw of room by the same ink test and its
  spacer is NOT touched — which is why the scope is not simply "a tight page".

## 2. What it does to the bytes

On both Account Opening Forms the only bytes that move are the last sheet's spacer:

    w:before="1819" w:line="781"   ->   w:before="1668" w:line="781"      (151 tw = 7.55 pt)

**3 bytes per document**, verified against the baseline `.docx` built by the same corpus path: every
other byte of `word/document.xml` is identical, and every other zip entry is identical.

## 3. Both renderers, before and after

| document | Google before | Google after | LibreOffice before | after |
|:--|--:|--:|--:|--:|
| 041122-Account_Opening_Form | 12 | **11** | 9 | 9 |
| Account_Opening_Form_Fillable_filled | 12 | **11** | 9 | 9 |

Google numbers are Google's own export, one render per build, through `gpage.py` on release
`arm-sb240-correct-0625` (unique suffix per upload, so the render is attributable to those bytes).
LibreOffice numbers are `soffice --convert-to pdf` on the same two `.docx` plus `gverify.py --lo`.

**Both documents are still REFUSED: 11 pages for a 9-page source.** This arm is worth one page on
two documents; it does not clear a refusal and it does not move the STAGE A count off 3.

## 4. Blast radius over the whole corpus

Full 244-document conversion with the patch, then every `word/document.xml` hashed and compared
against the 244-row baseline stamp taken on `4c4ab5349244b4f2` before the change:

    baseline docs 244   changed 2   missing 0
      CHANGED: 041122-Account_Opening_Form
      CHANGED: Account_Opening_Form_Fillable_filled

2 of 244. The last-sheet scope is what buys that: without it the same arm fired on interior pages
too (page 3 of this document paid 156 tw for no sheet) and the radius was a page-count question, not
a two-document fact.

`grestamp.py --prove` carries the other 242 verdicts forward on that byte proof and refused exactly
these two ("the .docx CHANGED between the two builds - needs a real render"), which is the tool
agreeing with the hash census.

## 5. Why it is not landed

`regress.py --check` refuses, correctly:

    ENGINE CHANGED (docx): table measured on 4c4ab5349244b4f2, the tree is 76ea28c21e01ef34
    An unmeasured change is not a pass. Re-measure, then --stamp.

`benchmarks/RANKING.csv` is measured on the old engine and a full re-score is `p2w.py`'s ~43
minutes: `p2w.py --status` read `measured 0/243, remaining 243` when this run checked it, and
`score-slice.py` needs about nine 250 s calls. The Google leg DID catch up — after `grestamp.py
--prove/--stamp`, `regress.py --check` read **"google-leg : all 244 results carry the engine in the
tree"**, with the two forms re-collected from their real 11-page exports. The LibreOffice leg is
231 rows stale because `gverify.py --lo-stale N` re-measures the first N stale rows alphabetically,
not the N the run cares about, and `grestamp.py --stamp` writes the Google store only.

So the next run's first job, if it wants this arm: rebuild the corpus, run `score-slice.py` until it
prints DONE, `regress.py --stamp`, then apply the patch and land it. Expect no change in the
refusal count from it.

## 6. Two instrument facts this run measured, which cost it time

1. **`ConvertAll` run by hand is NOT the corpus path.** A raw `java ConvertAll shard out` on the same
   PDF produced a `document.xml` 38 KB larger than `corpus-slice.py`'s for the same document, because
   the shard carried no `<name>.ocr.json` sidecar. Measuring that build through Drive reported 14
   Google pages for an arm whose corpus-path build renders 11. Every page count in this finding is
   from `corpus-slice.py` builds. A run that measures a hand-built shard is measuring a different
   document.
2. **`grestamp.py` is not in the fixer's loop and must be driven explicitly**, in this order:
   `--prove <old-dir> <new-dir> --from <old-engine>` then `--stamp --from <old-engine> --write`.
   Without the proof it refuses ("the proof describes … - re-prove, do not guess"). This is the
   carry-forward OWNERSHIP §4b prescribes and it works; it is simply not called by anything.
