# 1531 IS NOT THE BOUNDARY: THESE PAGES NEED 4000, AND THE DEEPER SHAVE COSTS NO INK

**14 Dec 2026, fixer slot, engine `5ac247dca2dbd267`. A probe, not a landing. The finding is the
number, and the number is that the constant the pipeline has been shaving to since 10 Dec is wrong
for most of the pages it is applied to.**

---

## 0. What was asked

The `autoSlack` arm landed this run clears `newsletter-3col-header-footer` by shaving an
auto-rewritten page from its slack down to `GOOGLE_UNDERCOUNT_TW` (1531) out of one body gap. Six
other pages the same rewrite writes were shaved to 1531 and Google still spilled them. The question
this probe answers is: **how much slack would those pages actually need?**

## 1. THE PROBE

Two engine properties, both inert by default so the landed arm is unchanged byte for byte
(verified: no props set, `word/document.xml` changes on 1 of 244, the same document):

```
-Dp2w.autoSlackAll=1        drop the `googleExtraTwSeen > pageBudgetTw` scope
-Dp2w.autoSlackTw=N         shave to N twips of slack instead of 1531
```

At `N = 4000`, on the seven refusals whose page the rewrite writes, three pages fired - the shave
walk-back found a gap that could hold the whole debt on those and only those:

```
AUTOSLACK slack=172  want=3828  gave=3828    300_prescription_rx
AUTOSLACK slack=523  want=3477  gave=3477    59_landscape_mixed_portrait  page 1
AUTOSLACK slack=594  want=3406  gave=3406    59_landscape_mixed_portrait  page 2
```

`330_cad_drawing_sheet`, `363_warranty_card`, `newspaper-2col-fullwidth-headline` and
`price-list-right-aligned-amounts` did not fire: no single top-level gap could hold 3.4-3.8k twips,
and `shaveGapThatCanPay` refuses a partial payment by design.

## 2. THE RESULT, THROUGH DRIVE

`gpage.py --tag arm-probe4000-14dec-fixer --suffix p4k`:

```
300_prescription_rx            2 -> 1     CLEARED   (source 1 page)
59_landscape_mixed_portrait    3 -> 2     CLEARED   (source 2 pages)
```

At 1531 both stayed refused. **So 1531 is not the boundary for these two pages, and 4000 is.**

## 3. THE COST, MEASURED ON THE LIBREOFFICE LEG

`p2w.measure_doc`, same pod, three builds of the same two documents:

| document | build | share@5 | invent5 | max_pt | recall | LO pages |
|---|---|---:|---:|---:|---:|---:|
| 300_prescription_rx | HEAD | 4.76 | 4.78 | 28.8 | 100.0 | 1 |
| 300_prescription_rx | landed (1531) | 4.76 | 4.78 | 28.8 | 100.0 | 1 |
| 300_prescription_rx | probe (4000) | 4.76 | 4.78 | 28.8 | 100.0 | 1 |
| 59_landscape | HEAD | 14.67 | 16.23 | 4.8 | 100.0 | 2 |
| 59_landscape | landed (1531) | 14.67 | 16.23 | 4.8 | 100.0 | 2 |
| 59_landscape | probe (4000) | 14.67 | 16.23 | 4.8 | 100.0 | 2 |

**Identical to three significant figures on both documents, at both depths.** The gap being shaved
is the one BELOW the last content line, so removing 3.8k twips of it shortens the page without
moving a single mark of ink. That is why the arm is cheap here and why the earlier broad arm's
damage (300 0.35 -> 4.76, 59 0.01 -> 14.67) was the *rewrite*, not the shave.

## 4. WHY IT IS NOT LANDED

The same probe over the full corpus, `word/document.xml` hashed against a clean HEAD build:

```
-Dp2w.autoSlackAll=1 -Dp2w.autoSlackTw=4000   ->  50 of 244 documents change
```

Forty-eight of those fifty are not Google-refused, so changing them buys nothing that has been
measured - and "no document gets worse" is checked on the full corpus, not on the two that were.
Landing it would be the same trade the broad 1531 arm was refused for, at four times the size.

**The next run has the two numbers it needs to scope it honestly:** the arm should fire only on a
page whose *source* page count is already known to be violated, which is a fact about the Google
render and not about the model - so the scope has to come from the refusal list, not from a
threshold in `DocxWriter`. Until something can scope it that way, 4000 stays a probe.

## 5. WHAT THIS REFUTES

* `GOOGLE_UNDERCOUNT_TW = 1531` is not one boundary. It was measured on one document
  (`76_devanagari_table`, 931 twips of slack still spilling, 1531 clear) and it is right there and
  on `newsletter-3col-header-footer`. On `300_prescription_rx` and `59_landscape_mixed_portrait`
  the same judged height that clears one page does not clear the other. Two documents landing at
  15305 twips after a full 1531 shave, one clearing and one not, is the proof.
* It refutes the 13 Dec body-gap lead on `eq-matrix-05` a second way: that document's largest
  `w:before` is 1469 twips, so neither 1531 nor 4000 can be paid there by any gap. The lead is a
  measured zero on the document it was written for.
