# The guard was the blocker after all: pinning its box clears 2 Google refusals and 1 LibreOffice refusal with nothing worse

13 Dec 2026 · relay slot, claim 02:19 IST (a slot whose holder had pushed its final report and exited
without releasing) · engine in the tree at claim `30b5fab92ee3657c` · **Stage A**: Google refused
**20** of 244, LibreOffice refused **7** of 244.

Row taken: `[page-count]`, the arm named in `BLOCKERS.md`'s 12 Dec 21:25 hand-off - **the guard, not
the box**. Measured on the full corpus on both renderers. **It works. It is not landed, and why is
below.**

## The claim this refutes

`FINDINGS/AUTO-BOX-RAISE-TRADES-2-FOR-11-12DEC-relay.md` ends:

> no value of `AUTO_LINE_EM` can be landed - raising it fixes the pages where the rewrite survives
> and reverts the rewrite on the pages where it does not.

That was true of the guard as it stood. The abandon guard's discriminator was
`spacingTw(auto) - spacingTw(exact)`, which for any paragraph the box does not floor is exactly

    (before + line - box + 240) - (before + line) = 240 - 20 * EM * size

so the guard is reading `p2w.autoEm`, not the page. At EM = 1.45 that number is negative for every
size above 8.28 pt, i.e. for the whole Latin body - so every rewrite reads as "paid nothing" and is
thrown away, which is the one page more the 11 documents gained.

## The change

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, saved whole at
`PATCHES/auto-box-1.45-guard-pinned.patch`:

1. `GUARD_BOX_EM` (`p2w.guardEm`, default **1.15**) - the abandon guard's discriminator is now
   evaluated at its own constant, whatever box the page is written with. `guardLineDeltaTw(...)`
   replaces the two `spacingTw` reads in the decision.
2. The abandon branch restores the counters the rewrite pass consumed (`media`, `shapeSeq`,
   `anchorCount`, `flowCount`, `fitted`, `brokePage`). It did not before, so abandoning a page left a
   duplicate media entry per re-emitted image.
3. `AUTO_LINE_EM` default 1.15 -> **1.45**.

One bug in the first draft, found by audit and fixed before measuring: `guardLineDeltaTw` ran the
floor test *before* the first-line bonus, while `spacing()` runs the bonus first. That made the helper
return 0 ("paid nothing") for a page-first paragraph whose bonus lifts it back inside the box, i.e. it
abandoned rewrites HEAD keeps - a document moving the wrong way. The bonus now runs first, in the
same order as `spacing()`.

## Measured, full corpus, both renderers

**At the default box (EM 1.15) the patch is a byte no-op.** All 244 documents converted on the
patched engine: `word/document.xml` identical to HEAD for **244 of 244**. So everything below is the
box, not the guard.

**At EM 1.45, 185 of 244 documents differ** in `word/document.xml` - the auto-construct set, the same
185 the 06:55 and 21:25 runs counted. All 185 were rendered through Drive (`GOOGLEDRIVE_UPLOAD_FROM_URL`
to a Google Doc, exported, page-counted) **at 1.45 and again at HEAD's bytes**, same instrument, same
round trip, 0 failures each way. The other 59 are byte-identical and cannot move.

| | HEAD | 1.45 + pinned guard |
|---|---:|---:|
| **Google refused, of the 185 changed** | 17 | **15** |
| Google fixed | | **2** - `363_warranty_card` 2->1, `59_landscape_mixed_portrait` 3->2 |
| Google broken | | **0** |
| still refused | 17 | 15 |

All 185 rendered through `soffice` as well, both builds, 0 failures:

| | HEAD | 1.45 + pinned guard |
|---|---:|---:|
| **LibreOffice refused, of the 185 changed** | 7 | **6** |
| LO fixed | | **1** - `newspaper-2col-fullwidth-headline` 2->1 |
| LO broken | | **0** |
| LO page count moved at all | | 1 of 185 |

Corpus totals: **Google refused 20 -> 18, LibreOffice refused 7 -> 6, no document worse on either
renderer.** `370_offer_letter`, the document the hand-off named as the mechanism, now keeps the auto
construct (`w:before` 79/266/40, `w:line="240" w:lineRule="auto"`) where the old guard reverted it to
exact (`w:before` 287/515/289, `w:line="13" w:lineRule="exact"`).

## Why it is not landed

`python3 tools/p2w-bench/regress.py --check` refuses it, on two grounds, and both are honest:

    google-leg : BLIND - no Google result carries the engine in the tree
    lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
    Prakashan_Print_Fidelity_Handbook: w:before-after-pagebreak 9 now, the mark has 8 for this document
    newsletter-3col-header-footer: w:before-any 118 now, the mark has 117 for this document
    REFUSED. This commit would land a regression or an unmeasured engine.

The first is the cost of any engine change: 243 documents must be re-scored on the new engine
(`score-slice.py`, ~43 min) and the Google check table re-measured (`gverify.py`), and this slot did
not have that much left after spending ~20 minutes of Drive round trips on the two 185-document
renders above. The second is real and small: two documents gain **one instance each** of a construct
Google ignores - a page-top `w:before` in `Prakashan_Print_Fidelity_Handbook` (8 -> 9) and one more
`w:before` anywhere in `newsletter-3col-header-footer` (117 -> 118). Both were refused before and
after, with the **same page count on both renderers**, so the rise is inside documents this change
does not fix and does not break - but it is a rise, and `google_safe.py`'s own message is that a
per-document rise must be attributed to a commit before it is re-stamped.

## What the next run does with this

1. Apply `PATCHES/auto-box-1.45-guard-pinned.patch` to a clean tree.
2. `score-slice.py` until DONE, then `rank.py`, then `gverify.py` for the Google leg.
3. `regress.py --check`. If the only refusal left is the two one-instance rises above, re-stamp
   `google_safe.py --corpus --mark --reason "..."` naming this finding - the rise is the box, it is
   two instances in two already-refused documents, and both renderers' page counts are unchanged for
   them.
4. Expect **Google 18, LibreOffice 6** after the commit. If the re-measure does not reproduce those
   two fixes, this finding is wrong and the numbers above are what to check it against.

Nothing was committed from this arm: the tree was left at HEAD.
