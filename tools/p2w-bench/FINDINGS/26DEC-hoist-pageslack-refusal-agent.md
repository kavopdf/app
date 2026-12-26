# 26 DEC — the page-slack guard on the text-box hoist: why `330_cad_drawing_sheet` and `magazine-2col-pullquote-spanning` are said to refuse

Read-only agent finding. Repo `kavopdf/app`, clone at HEAD `e3acccf` (engine source `86cd59adce42ed88`),
cloned to `/scratch/work/CS`, corpus fetched (`corpus-fetch.sh`: 244 PDFs, 0 missing), engine built with
`tools/p2w-bench/build-engine.sh` (JDK 17 fetched to `/scratch/work/.p2w-jdk`). Nothing was committed,
pushed or uploaded; no Google Docs measurement was made.

## Verdict

**The refusal does not reproduce from the arm as described, because the page-slack guard withholds
none of either document's hoists.**

Built exactly as the brief states — `FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch` (6 hunks,
`git apply` clean) plus the six prose edits (`Ctx.inStamp` + `&& !ctx.inStamp` on the hoist gate,
`flushHoist` in the `pageBody` block loop before `emitBlock` under
`blockTop(block) >= 0f && hoistTopY(ctx) < blockTop(block) && hoistTopY(ctx) >= flowTopPt(ctx)`,
`hoistTopY(b.y - LINE_BASE*b.size)`, `&& !ctx.inHoist` on both `ZERO_GAP_ANCHOR` conditions,
`hoistRuns(inner,size,b)`), and then the guard verbatim in `hoistTxbx()` after the box's own
`beforeTw`/`lineTw` are read:

    if (ctx.budgetTw > 0 && ctx.flowTw + beforeTw + lineTw > ctx.budgetTw) return false;

the guard returns false **0 times out of 10 offers** on `330_cad_drawing_sheet` and **0 times out of
74 offers** on `magazine-2col-pullquote-spanning`, and the two documents come out **byte-identical to
the all-hoist arm** (`word/document.xml` sha256 prefix `f7ef3e44c2a4` and `0b76b7c6d3fd` on both
builds). There is no partially-hoisted page to be refused.

**The deciding number** is the guard's own operand, read at the moment each box is offered, before the
held window is flushed (`ctx.flowTw` is then the flow charged *so far*, not the page's flow):

| document | max `flowTw + beforeTw + lineTw` over all offers | `budgetTw` | slack |
|---|---|---|---|
| `330_cad_drawing_sheet` | 11523 + 0 + 127 = **11650** | 11904 | **254 tw (12.7 pt)** |
| `magazine-2col-pullquote-spanning` | 15612 + 0 + 184 = **15796** | 16836 | **1040 tw (52.0 pt)** |

(`GUARD` lines from `-Dp2w.guardDbg=1`, a print added only to read the decision; it does not change
behaviour. Budgets seen: 11904 for 330; 16802 and 16836 for magazine — the second pass of the budget
guard subtracts `overheadTw`.)

**And the engine's own page model never moves to two pages in any state I could build.** Across HEAD,
the arm, the guard build and a forced partial-hoist sweep of 0…37 hoisted boxes on magazine and 0/1/2
on 330, every `FLOWDOC` line reads `fitted=0 broke=0`, every emitted `word/document.xml` carries one
`<w:sectPr>` and zero `<w:br w:type="page"/>`, and the model's final `needTw`/`writtenTw` is at or under
`budgetTw` in all of them. So the refusal, if it happened in the attempt-7 run, is a Google-side cost
that the engine's flow model does not charge — not a flow-height event and not the budget guard.

On the three named candidates:

1. **Not the hoisted text occupying flow height.** The page with *all* hoists carries the *most* flow
   (330: 11661 tw of a 11904 tw budget; magazine: 16274 tw of 16836 tw) and is the 1-page state.
   Withholding a hoist can only lower `flowTw`, and the engine already charges Google's line box on
   every flowed line through `ctx.googleExtraTw += googleLineExcessTw(size)` (DocxWriter.java:6455).
2. **Not the budget guard's rewrite.** Its test is `writtenTw + googleExtraTwSeen > pageBudgetTw` at
   `fitPage` (DocxWriter.java:2776). It fires on 330 in every state (12289–12364 tw against 11904) and
   on magazine only once 34 or more of the 37 boxes are hoisted; where it fires the page ends under
   budget (`f=1.0` on magazine, `f=0.9916` on 330). Withholding hoists can only make it fire *less*.
3. **The residual, and the only thing that differs between "all hoisted" and "some withheld", is the
   withheld box staying an anchored `wps:txbx`.** `hoistTxbx()` returning false falls through to the
   anchored-shape path at `DocxWriter.java:8858-8862` (`anchorShape`), which writes
   `wp:positionH/V relativeFrom="page"` with `wp:wrapNone`. The engine charges that construct nothing
   to the page flow (the comment at `anchorShape` says so, and the measurements there record that its
   Google cost is a function of its *container*, measured only for table cells). I could not measure
   the Google-side cost of the anchored box on these two documents, so this is the standing hypothesis
   and not a measurement.

**Is there a hoist scope that is page-count-safe on both?** Yes, and it is the unscoped one: the arm
with every hoist applied, which is 1 page on both (given by the brief: 330 43→45, magazine 33→38, both
1 page). No page-slack predicate is a *scope* on these two documents at all, because it withholds
nothing — "guard on" and "guard off" emit the same bytes. Any scope that withholds *all* of a
document's hoists is also safe (it is HEAD, 1 page). For 330 there is in fact no intermediate state to
make unsafe: it has exactly 2 hoistable boxes, and hoisting only the first leaves `needTw` 11523, the
same as HEAD. I found no predicate, at `hoistTxbx` or anywhere else the flow is readable, that both
withholds on these documents and is measurable as page-count-safe — the guard's `ctx.flowTw` is read
before the held window is flushed, so on these two pages it is never near the budget.

## Per-build table

`head` = HEAD. `arm` = HEAD + the 07DEC patch + the six prose edits. `guard` = arm + the page-slack
guard. All numbers from `ConvertOne` with `-Dp2w.debugFlow=1 -Dp2w.debugBudget=1`
(`BUDGET` / `AUTOPAGE` / `FLOW` / `FLOWDOC` lines).

| document | build | `needTw` (flow) | `googleExtraTw` | `writtenTw` | `budgetTw` | rewrite fires | model end state | `word/document.xml` sha | txbx left |
|---|---|---|---|---|---|---|---|---|---|
| 330_cad_drawing_sheet | head | 11523 | 766 | 11339 → 9498 | 11904 | yes | 1 page, `f=1.0`, fitted=0 broke=0 | `00913b19d3a3` | 2 |
| 330_cad_drawing_sheet | arm | 11661 | 888 | 11476 → 10704 | 11904 | yes | 1 page, `f=0.99157524`, fitted=0 broke=0 | `f7ef3e44c2a4` | 1 |
| 330_cad_drawing_sheet | guard | 11661 | 888 | 11476 → 10704 | 11904 | yes | 1 page, `f=0.99157524`, fitted=0 broke=0 | `f7ef3e44c2a4` (identical to arm) | 1 |
| magazine-2col-pullquote-spanning | head | 2630 | 1881 | 2668 | 16836 | **no** | 1 page, `f=1.0`, fitted=0 broke=0 | `451c5b7e0504` | 37 |
| magazine-2col-pullquote-spanning | arm | 16274 | 2459 | 16308 → 16341 | 16836 | yes | 1 page, `f=1.0`, fitted=0 broke=0 | `0b76b7c6d3fd` | 33 |
| magazine-2col-pullquote-spanning | guard | 16274 | 2459 | 16308 → 16341 | 16836 | yes | 1 page, `f=1.0`, fitted=0 broke=0 | `0b76b7c6d3fd` (identical to arm) | 33 |

How much flow each page carries, and how much of it is the hoist:

* 330: 11523 → 11661 tw, so the two hoists add **138 tw (6.9 pt)** of flow — one line. The two hoistable
  boxes are `38000` (sz 6.0, box `w:line="138"`) and `ALL DIMENSIONS IN MILLIMETRES UNLESS NOTED. DO NOT
  SCALE THIS DRAWING.` (sz 5.5, `w:line="127"`).
* magazine: 2630 → 16274 tw, so the 37 hoists add **13644 tw (682.2 pt)** of flow on an 841.8 pt sheet.
  Most of it is charged for lines that are then re-anchored by `flowFromBox`'s gap-cap branch
  (`extra * TWIPS_PER_PT > gapCapTw`, `ctx.positioned = true`, DocxWriter.java:7304-7308); only the
  tail lines actually stay in the flow (flow text grows from 6 paragraphs / 205 chars at HEAD to 9
  paragraphs / 343 chars in the arm).

## The forced partial-hoist sweep (what the guard would have to produce)

Because the guard cannot withhold, I forced withholding with a throw-away property
`-Dp2w.hoistKeep=N` (accept the first N hoists of each page, leave the rest as anchored boxes) to
build the "some hoists withheld" state and read the model there. Model numbers, per N:

| doc | N (hoists kept) | needTw | extra | total vs budget | rewrite | writtenTw | model |
|---|---|---|---|---|---|---|---|
| 330 | 0 | 11523 | 766 | 12289 > 11904 | yes | 9498 | 1 page |
| 330 | 1 | 11523 | 766 | 12289 > 11904 | yes | 9498 | 1 page |
| 330 | 2 (= arm) | 11661 | 888 | 12549 > 11904 | yes | 10704 (`f=0.9916`) | 1 page |
| magazine | 0 … 33 | 2630 | 1881 | 4511 ≤ 16836 | no | 2668 | 1 page |
| magazine | 34 | 15354 | 2081 | 17435 > 16836 | yes | 15335 | 1 page |
| magazine | 35 | 15612 | 2281 | 17893 > 16836 | yes | 15625 | 1 page |
| magazine | 36 / 37 (= arm) | 16274 | 2459 | 18733 > 16836 | yes | 16342 / 16341 | 1 page |

magazine is flat from N=0 to N=33 (hoisting up to 33 boxes changes `word/document.xml` but not the
model: the hoisted lines are re-anchored at their own y, and the flow charge they would have made is
never taken), then jumps at N=34 when the consecutive lines are close enough to stay in the flow. In
no state does the model's own page count leave 1.

## Exact code sites

* hoist gate / guard site: `DocxWriter.anchorShape` → `hoistTxbx` (patched `DocxWriter.java:8858`
  gate; the guard sits in `hoistTxbx` after `beforeTw`/`lineTw` are read).
* the anchored-box path a withheld hoist falls through to: `DocxWriter.java:8862` onwards (`shapeSeq`,
  `anchorShape` body at `:8804`).
* the budget guard's rewrite test: `fitPage`, `DocxWriter.java:2776`
  (`!autoFlowLines() && !ctx.autoPage && googleExtraTwSeen > 0 && writtenTw + googleExtraTwSeen + cellUnpaidTw > pageBudgetTw`).
* Google's line-box charge: `DocxWriter.java:6455` (`ctx.googleExtraTw += googleLineExcessTw(size)`),
  `googleLineExcessTw` at `:6792`.
* the gap-cap re-anchor that keeps magazine's hoisted lines as text boxes: `flowFromBox`,
  `DocxWriter.java:7304-7308`.

## What I could not measure

* **Any Google Docs page count.** No Drive upload was made, as the constraints require. So I cannot
  say that the guard build renders 1 page in Google for either document, nor confirm the brief's
  background numbers (HEAD 1 page 43/47 and 33/42; arm 1 page 43→45 and 33→38). Those are taken from
  the brief, not re-measured.
* **Whether attempt 7's guard fired on these two documents by another route.** My reconstruction is
  the one the brief specifies. I tried three variants of the in-loop `flushHoist` placement (the
  stated condition; unconditional before `emitBlock`; unconditional at the top of the block loop,
  before the `Shape` branch) and in all three the guard withholds 0 of the offers on both documents.
  A different guard site (one that reads the flow *after* the held window is flushed, or that reads
  the page's final `writtenTw`) could withhold — I did not find or test one, and I cannot tell from
  the repository what attempt 7 actually ran, because its engine was reverted and no patch file was
  saved for it.
* **The Google-side cost of a withheld box.** Whether an anchored `wps:txbx` whose text is dropped
  still costs Google height on a page whose flow now runs past it is not modelled by the engine and I
  could not measure it without a Google render. That is the standing hypothesis for a refusal, not a
  measurement.
* **The other 242 documents.** I did not run the corpus on the guard build, so I cannot say how many
  documents the guard does withhold on (attempt 7 reports 12) or whether Prakashan's 11-for-10 is
  reproduced. The question was bounded to these two documents.
* **A safe scope predicate.** None found on these two: the page-slack predicate never trips, and any
  other predicate I could name would be a guess, not a measurement.

## Commands run (for provenance)

    git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
    bash tools/p2w-bench/corpus-fetch.sh                     # 244 PDFs, 0 missing
    bash tools/p2w-bench/build-engine.sh                     # HEAD, then arm, then guard
    git apply FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch   # 6 hunks, clean
    java -Dp2w.debugFlow=1 -Dp2w.debugBudget=1 -cp out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar ConvertOne <pdf> <outdir>
    java -Dp2w.guardDbg=1 ... ConvertOne <pdf> <outdir>      # reads the guard's own operands
    java -Dp2w.debugAnchorSite=1 ... ConvertOne <pdf> <outdir>   # which anchorBox call site fired
    java -Dp2w.hoistDbg=1 ... ConvertOne <pdf> <outdir>      # 2 hoistable lines on 330, 37 on magazine
    java -Dp2w.hoistKeep=N ... ConvertOne <pdf> <outdir>     # forced partial hoist sweep, N = 0..37

Instrumentation added for reading only, in `/scratch/work/CS` (not committed): `GUARD` print, `FLUSH`
print, `hoistN` counter with `p2w.hoistKeep`. The repository itself was not modified beyond the
working tree of the clone; no commit, no push, nothing deleted.
