# 26 DEC — agent: the text boxes the hoist does NOT move on the three page-count refusers, and whether one box/line predicate separates them from the gainers' hoistable boxes

Read-only on `main`. Work on branch `fixer-agent-hoist10` (cut from `main` at `289d0b5aa`); the only
change committed there is this file. Nothing was written to `main`, `ATTEMPTS.json`, `ROUND.json`,
`HANDOFF.json` or any state file; `round.py` was not run.

Engine built and run, not read:

* `bash tools/p2w-bench/corpus-fetch.sh` — 244 PDFs, 0 missing.
* `bash tools/p2w-bench/jdk-fetch.sh`, `bash tools/p2w-bench/build-engine.sh` — engine at HEAD, then
  `git apply tools/p2w-bench/FINDINGS/26DEC-HOIST-ARM-ATTEMPT7-RECONSTRUCTED.patch` (clean), rebuilt.
* Five PDFs converted with `ConvertAll` directly (one JVM, 6.7 s): the three refusers
  (`Prakashan_Print_Fidelity_Handbook`, `330_cad_drawing_sheet`,
  `magazine-2col-pullquote-spanning`) and two gainers
  (`20_numbered_list_separate_column_txtpos`, `322_mutual_fund_factsheet`).
* A second build of the **attempt-6 arm** (the same patch with the three page-slack-guard lines
  removed, nothing else) in a copy of the tree, to compare documents.
* Instrumentation added **locally only, not committed**: one `BOXD` line per text-box anchor
  (`anchorShape`, DocxWriter.java:8932-8935) carrying the anchor's own geometry and the hoist
  decision and its reason; `GAPCHK` / `GAPANCHOR` lines in the two gap branches of `flowFromBox`
  (DocxWriter.java:7263, :7300); the page number added to the existing `BUDGET` print
  (`-Dp2w.debugBudget`). Engine source on the branch is HEAD + the patch, untouched.
* No Google measurement was made (none is available in the sandbox). Every Google verdict quoted
  below is the one the repository's own attempt findings record.

---

## Verdict, stated once

**No such predicate exists**, and the reason is measured rather than inferred:

1. The two refusals on `330_cad_drawing_sheet` and `magazine-2col-pullquote-spanning` are **not a
   property of the document**. The attempt-7 arm writes those two documents **byte-identical** to
   the attempt-6 arm, and attempt 6 measured both Google-clean (`330` 43 → 45,
   `magazine` 33 → 38). No function of their box geometry can separate a "box that causes the extra
   page" from a hoistable box when the same geometry was scored clean one arm earlier.
2. On `Prakashan_Print_Fidelity_Handbook` the refusal is **not caused by the boxes the arm leaves
   anchored** either: the same refusal (11 pages for 10) is recorded at attempt 6 with **0** boxes
   withheld (all 349 hoisted) and at attempt 5. What moves there is **page-level**: page 10's flow
   sum goes 15252 tw at HEAD → 17446 (attempt-6 arm) → 17371 (attempt-7 arm) against a budget of
   16836; the guard gives back 75 tw of the +2194 it creates and does not clear the sheet.
3. No scalar, or conjunction of two scalars, over the box geometry separates the 202 boxes the arm
   leaves anchored on the three refusers from the 13 boxes it hoists on the two gainers (best
   threshold 0.967 accuracy, 7 of 13 gainers misclassified).
4. The only predicate that *does* fire is the flow's own gap rule — but it describes the re-anchored
   boxes only, and it is silent on the 54 boxes the slack guard withholds and the 26 single-glyph
   boxes. There is no ONE predicate over the leftovers.

---

## 1. Which text boxes are NOT hoisted on the three refusers

Counted in the emitted `word/document.xml` (`<wps:txbx>` occurrences) and cross-checked against the
per-box log: every anchored box in the output is accounted for by a `BOXD` line, 0 unexplained.

| document | `wps:txbx` at HEAD | under the arm | offered to `hoistTxbx` | hoisted | withheld: page-slack guard | withheld: single glyph | hoisted then re-anchored by the flow |
|---|---|---|---|---|---|---|---|
| `330_cad_drawing_sheet` | 2 | **1** | 2 | 2 | 0 | 0 | 1 |
| `magazine-2col-pullquote-spanning` | 37 | **33** | 37 | 37 | 0 | 0 | 33 |
| `Prakashan_Print_Fidelity_Handbook` | 349 | **173** | 351 | 271 | 54 | 26 | 92 |
| *(gainer)* `20_numbered_list_separate_column_txtpos` | 5 | 0 | 5 | 5 | 0 | 0 | 0 |
| *(gainer)* `322_mutual_fund_factsheet` | 8 | 0 | 9 | 8 | 1 | 0 | 0 |

(The Prakashan columns do not sum exactly: 92 + 54 + 26 = 172 distinct boxes, 173 written — one box
carries a repeated text. The 351 offers against HEAD's 349 are two boxes offered at two different
positions across the budget guard's passes.)

### The boxes themselves

**`330_cad_drawing_sheet` — one box, `"38000"`** (the dimension label, page 1, y = 420.8, box
6.9 pt high). It *is* offered to `hoistTxbx` and *is* accepted (`HOIST` line) — and then the flow
refuses to place it: `flowFromBox`'s pitch branch finds a gap of **164.6 pt** against
`gapCapTw(ctx) / 20 = 2400 / 20 = 120 pt` (`GAP_CAP_TW`, DocxWriter.java:529; `gapCapTw`, :677) and
re-anchors it with `anchorBox` (:7300-7303). The other box, `"ALL DIMENSIONS IN MILLIMETRES UNLESS
NOTED…"` at y = 576.2, stays in the flow (its gap is 6.5 pt, and it is inside the foot band,
y > 0.90 × 595.3).

**`magazine-2col-pullquote-spanning` — 33 boxes: the whole body text of the page.** Every one of
the 37 boxes is accepted by the hoist, and 33 are handed straight back to `anchorBox` by the same
gap rule. It is a cascade, and the numbers show it: the first hoisted line
("The last stretch before Losar…", y = 329.8) sees a gap of **197.9 pt > 120 pt** and anchors;
`anchorBox` does not advance `ctx.flowY`, which stays at **131.4** through the whole flush (only two
`flowY` values appear in the page's gap checks: 131.4 and 767.58), so every later line sees a gap of
342–636 pt and anchors too. The 4 lines that stay text are the group flushed at flowY 767.58.

**`Prakashan_Print_Fidelity_Handbook` — 173 boxes, three different reasons.**
* 54 withheld by the page-slack guard (`DocxWriter.java:9089`:
  `ctx.budgetTw > 0 && ctx.flowTw + beforeTw + lineTw > ctx.budgetTw`). On page 10 they are the
  bottom block: 17 boxes from `"COLOPHON"`'s body text at y = 683.7 down to the folio `"10 / 10"` at
  y = 819.2, plus `"27 November 2026 ·11:42 IST"`; page 9 withholds 2 (its folio and datestamp).
* 26 withheld as single glyphs (`DocxWriter.java:9071`, `text.trim().length() < 2`) — the `"."` and
  digit marks of the page-2 key, all between y = 131 and y = 400.
* 92 re-anchored by the same gap rule (41 of the 140 distinct hoisted lines exceed the cap outside
  the foot band).

---

## 2. Is there one structural predicate over the box/line geometry that separates them?

### 2a. The refusals on 330 and magazine cannot be a property of the document — measured

Whole-file and `word/document.xml` sha256, attempt-7 arm vs attempt-6 arm (same tree, the guard
removed):

| document | `word/document.xml` attempt 7 | `word/document.xml` attempt 6 | |
|---|---|---|---|
| `330_cad_drawing_sheet` | `00179ac93ec6de26` | `00179ac93ec6de26` | identical |
| `magazine-2col-pullquote-spanning` | `2d56363851acd1af` | `2d56363851acd1af` | identical |
| `Prakashan_Print_Fidelity_Handbook` | `d530e1acff881f96` | `d0b3226deaa61152` | differs (the guard fires) |
| `20_numbered_list_separate_column_txtpos` | `8dcd21ea49674df3` | `8dcd21ea49674df3` | identical |
| `322_mutual_fund_factsheet` | `7e527e86b309ba96` | `7e527e86b309ba96` | identical |

(whole `.docx` files: `f7ef3e44c2a41038` and `0b76b7c6d3fd90d4` for 330 and magazine in **both**
builds. These are the same two prefixes the earlier read
`FINDINGS/26DEC-hoist-pageslack-refusal-agent.md` reported.)

Attempt 6, on those exact bytes, recorded `330_cad_drawing_sheet 43 → 45` and
`magazine-2col-pullquote-spanning 33 → 38` — clean, no refusal. Attempt 7 records both as
page-count refusals. So the refusal set on those two documents is not reproducible from the arm's
output at all, and **no predicate over their box geometry can separate a refusing box from a
hoistable one**: the same geometry is the clean document.

### 2b. On Prakashan the leftover boxes are not the cause either — measured

The engine's own page sum (`-Dp2w.debugBudget`, per page):

| | page 2 | page 5 | page 9 | page 10 |
|---|---|---|---|---|
| HEAD (`-Dp2w.hoistTxbx=0`) | 4395 | 14814 | **20028** | 15252 |
| attempt-6 arm (all hoisted) | 16898 | 16320 | **20036** | **17446** |
| attempt-7 arm (guard on) | 16820 | 16313 | **20036** | **17371** |
| budget | 16836 | 16836 | 16836 | 16836 |

* Page 9 is over its sheet at **HEAD**, where the document is scored 29/47 and **not** refused, and
  the hoist moves it by 8 tw. It is not the page the hoist breaks.
* Page 10 is the last page. HEAD leaves it 1584 tw under; the hoist spends **+2194 tw** on it and
  puts it over; the page-slack guard withholds 54 boxes and gives back **75 tw**, which is why
  attempt 7 still refused it. This is a page-level residual, exactly the shape
  `FINDINGS/26DEC-hoist-inplace-refusal-discriminator-agent.md` measured for the in-place arm
  (+975 tw on page 10, next worst of 31 documents +6 tw).
* And the refusal is recorded at attempt 6 with **no** box withheld on that document, so the boxes
  the guard leaves anchored are not the differentiator.

### 2c. No scalar (or pair of scalars) over the box geometry separates them — measured

A = the 202 distinct boxes the arm leaves anchored on the three refusers. B = the 13 boxes it
hoists on the two gainers. Ranges:

| feature | A (leftover, 202) | B (hoisted, 13) |
|---|---|---|
| font size `w:sz`/2 | 6.5 – 7.5 (median 7.5) | 5.5 – 9.5 (median 6.5) |
| `w:line` | 150 – 179 tw | 127 – 219 tw |
| `w:before` | 0 on all 55 boxes that reach the hoist | 0 on all 13 |
| anchor height | 6.9 – 33.3 pt | 6.3 – 10.9 pt |
| anchor width | 15.3 – 586.7 pt | 20.5 – 572.4 pt |
| y on the page | 131.3 – 819.5 | 393.9 – 798.5 |
| room to the paper's bottom | 14.2 – 700.0 pt | 34.2 – 441.7 pt |
| room / page height | 0.02 – 0.83 | 0.04 – 0.52 |
| characters | 1 – 156 | 3 – 153 |
| width per character | 3.43 – 68.0 pt | 3.13 – 6.83 pt |

A brute-force sweep of every threshold on those ten features, both signs, and every conjunction of
two of them: **the best is 0.967 accuracy** (`h > 6.3 pt`, which is true of all 202 leftovers but
also of 7 of the 13 gainer boxes) and no predicate reaches 1.0. The refuser set's own scalar
ranges contain the gainers' on every axis.

### 2d. The two predicates that do exist, and why neither is the one asked for

* **The flow's gap rule** (`DocxWriter.java:7300`, and its row twin at `:6275`):
  `extra * TWIPS_PER_PT > gapCapTw(ctx) && !inFootBand(ctx, b.y)`, i.e. gap > 120 pt **and**
  y ≤ 0.90 × pageHeightPt (`FOOT_BAND_FRACTION`, :703). Fires on 41 of Prakashan's 140 distinct
  hoisted lines, 21 of magazine's 23, 1 of 330's 2, and **0** on the gainers (322's one over-cap
  line, 276.5 pt at y = 771.9, is inside the foot band — 0.90 × 841.9 = 757.7 — and flows). It
  separates the *re-anchored* boxes from the gainers' hoisted boxes, but it says nothing about the
  54 slack-withheld or the 26 single-glyph boxes on Prakashan.
* **The page-slack predicate** (`DocxWriter.java:9089`): `ctx.flowTw + beforeTw + lineTw >
  ctx.budgetTw`. It fires on 54 Prakashan boxes **and on 1 box of
  `322_mutual_fund_factsheet`** ("Benchmark: Nifty 100 TRI…", y = 777.9), a document that gained
  35 → 45 under the same guard. It does not separate.

---

## 3. Where a predicate would go, if one existed

It does not exist, so there is nothing to place. If the finding is accepted, the two places a
page-level rule would live are the two the repository already uses:

* the hoist gate in `anchorShape`, `DocxWriter.java:8932-8935`
  (`rotDeg == 0f && vert == null && hoistOn() && !ctx.inHoist && !ctx.inStamp && hoistTxbx(...)`) —
  where the attempt-7 guard already sits, inside `hoistTxbx` at `:9089`;
* or the flush point in `pageBody` (the patched in-place `flushHoist` before `emitBlock`), where the
  page's own sum is finally known — which is the one thing the guard at `:9089` cannot see, because
  `ctx.flowTw` at hoist time is the flow charged *so far*.

---

## 4. What this leaves for the next arm

1. **The three-refusal measurement at attempt 7 is not reproducible from the arm's documents** for
   two of the three. Any next attempt should re-measure `330` and `magazine` before a fourth guard
   is designed around them: the guard withholds 0 boxes on either (`SLACK skip` count 0 on both),
   and both documents are byte-identical to the attempt-6 build that scored 45 and 38.
2. **The one reproducible refusal is page 10 of Prakashan**, and it is a page-level residual: HEAD
   writes 15252 tw (1584 tw under the 16836 tw budget), the attempt-6 arm 17446 (610 tw over), the
   attempt-7 arm 17371 (535 tw over). A rule keyed on the box cannot see it; a rule keyed on the
   page's final sum could, but the attempt-7 guard tested the sum at the wrong moment and moved it
   by 75 tw of the 2194 it creates.
3. **The hoist's own re-anchor rule is the thing that keeps text in `wps:txbx`** on two of the three
   refusers (33 of 33 on magazine, 1 of 1 on 330), and it fires because `anchorBox` does not
   advance `ctx.flowY`: one anchored line freezes the flow and every later hoisted line on that
   page is anchored in turn. That cascade is a defect of the flush, not a geometry predicate on the
   boxes, and it is the cheapest thing here to measure next.

---

## Reproduction

```
git clone -b main https://github.com/kavopdf/app
cd app && git checkout -b fixer-agent-hoist10
bash tools/p2w-bench/corpus-fetch.sh      # 244 PDFs, 0 missing
bash tools/p2w-bench/jdk-fetch.sh
bash tools/p2w-bench/build-engine.sh      # engine at HEAD
git apply tools/p2w-bench/FINDINGS/26DEC-HOIST-ARM-ATTEMPT7-RECONSTRUCTED.patch
bash tools/p2w-bench/build-engine.sh      # the attempt-7 arm
cd tools/engine-verify
mkdir -p /scratch/work/sel && ln -s /scratch/work/p2w/corpus/<name>.pdf /scratch/work/sel/
java -Dp2w.hoistDbg=1 -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
     ConvertAll /scratch/work/sel /scratch/work/arm_out
unzip -p /scratch/work/arm_out/<name>.docx word/document.xml | grep -o '<wps:txbx>' | wc -l
```

The attempt-6 arm is the same patch with these three lines removed from `hoistTxbx`
(`DocxWriter.java:9089-9092`):

    if (ctx.budgetTw > 0 && ctx.flowTw + beforeTw + lineTw > ctx.budgetTw) {
        if (System.getProperty("p2w.hoistDbg") != null) System.err.println("SLACK skip");
        return false;
    }
