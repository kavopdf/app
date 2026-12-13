# 401's EMPTY SURPLUS SHEET IS A DRAWING, PROVEN BY TWO ARMS — AND THE PINNED ROW IS INNOCENT

**13 Dec 2026, relay slot · STAGE A · engine `a8562a56bb5e7cb3`**

The 13 Dec 05:00 finding (`401-SURPLUS-SHEET-IS-EMPTY-AND-NOT-THE-TAIL-PARAGRAPH-13DEC-fixer.md`)
measured that removing 21 of the trailing paragraph's anchored drawings did not clear the surplus
sheet, and named its hypothesis 1 as the untested next step: *"remove all 26 in one arm and the empty
sheet should disappear."* This run did that, and one more arm beside it.

## The two arms

Both are byte-level edits on the same `.docx`, everything else identical, rendered through Google by
`gpage.py` with a unique name per arm (the only instrument that can tell two builds apart).

| arm | change | LibreOffice | **Google** |
|:--|:--|--:|--:|
| HEAD | — | 1 | **2** |
| A | the one `<w:trHeight w:val="4932" w:hRule="exact"/>` removed | 1 | **2** |
| B | all 26 `<wp:anchor>` drawings stripped | 1 | **1** |

Releases `p2w-probe401-a-13dec`, `p2w-probe401-b-13dec`. LibreOffice cannot see this defect at all —
it renders all three at one page — which is the third time this week the secondary renderer has called
a refused document fine.

## What that settles, and what it leaves

* **The pinned row is not the cause.** Arm A removes the only `hRule="exact"` row height in the
  document and Google still answers two pages, so the `trHeight` mechanism — the one the 12 Dec
  findings spent a whole night on — does not own this document.
* **A drawing does.** Arm B takes it to one page.
* **The earlier probe's negative result is explained.** It removed 21 of the 26 anchors; the
  offending one is among the **5 it left in place** (the ones in earlier paragraphs).
* **Nothing is off-page.** All 26 anchors sit at x 0–11.4 pt, y 0–8.3 pt, all `relativeFrom="page"`,
  all with `posOffset + extent` far inside the 842 × 596 pt sheet. So the 0.5 pt mark the earlier
  finding read on sheet 2 at x 0.0, y 0.5–1.1 pt is **the trailing paragraph itself**, landing on
  sheet 2 and carrying page-relative anchors with it — not a shape laid against the wrong page.

## The next step, and why it was not taken in this run

Two further probes ran and both are negative, which narrows the target:

* **Merging the trailing anchor-only paragraph into the paragraph above** (engine
  `mergeTrailingAnchorParagraph`, built and rendered): **still 2 pages.** The paragraph's line box
  is not the cause.
* **Bisecting the 26 anchors.** Dropping indices 0–6 clears it to 1 page; dropping 0–2, 3–4, 5–6,
  5 alone or 6 alone each leaves it at 2. **No tested subset smaller than seven clears it**, so this
  is not one bad shape — it is the cluster's aggregate.

That last result is the useful one: the source is a **trifold brochure with fold marks**, and the
engine emits **26 hairline shapes at x 0–11.4 pt, y 0–8.3 pt** where the source drew a handful of
rules. Twenty-six fragment shapes out of a few drawn lines is an **emission** defect, not a
placement one, and the next run should count the source's drawn paths against the shapes emitted
before touching any page geometry. The engine change was built, measured, did not clear the
document, and was reverted — no engine change from this run is in the tree.

## The same run's larger result

`FINDINGS/THE-BOX-CHARGE-IS-REFUTED-IN-GOOGLE-16-REFUSALS-BECOME-28-OF-30-13DEC-relay.md` — the
box-dependent line charge, which three attempts nearly landed on the LibreOffice leg, measured in
Google for the first time: **16 refusals become 28 of 30**. Refuted. Do not re-open the line charge.
