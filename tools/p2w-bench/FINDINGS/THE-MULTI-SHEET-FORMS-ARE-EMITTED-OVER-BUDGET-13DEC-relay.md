# THE MULTI-SHEET FORMS ARE EMITTED OVER BUDGET, AND THE ENGINE PRINTS THE NUMBER

**13 Dec 2026, relay slot · STAGE A · engine `a8562a56bb5e7cb3`**

`041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` are 9-page bank forms that
Google renders at **12** and LibreOffice at **10**. They are 3 of the 16 Google refusals and the
largest deficit in the corpus after `Prakashan`. Nobody had read the engine's own page ledger for
them; this run did, with `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1`.

## What the ledger says, page by page

`041122`, 9 pages emitted for a 9-page source, budget 16836 tw per page:

    page  writtenTw  budget  over  arms fired                        written after the arms
    1      16742     16836   -    AUTOPAGE, SHAVE left=0            16436
    2      16778     16836   -    AUTOPAGE, SHAVE left=0            16436
    3       6363     16836   -    (none - the page is 62 % empty)   6363
    4      16807     16836   -    AUTOPAGE, SHAVE left=0            16436
    5      16728     16836   -    AUTOPAGE, SHAVE left=2074          18510   OVER by 1674
    6      16716     16841   -    AUTOPAGE, SHAVE left=1799          18240   OVER by 1399
    7      16922     16841  +1    (squeeze 0.988)                    16730
    8      16646     16841   -    FOOTERGAP gave 653                 16644
    9      12392     16841   -    (none)                             12392

**Two pages are written over their own budget and the engine prints the deficit.** `left=2074` and
`left=1799` are the twips the shave could not pay because no `w:before` was left to take them; the
page then goes out at 18510 and 18240 against a 16836 budget — **1674 and 1399 twips over**, which is
83 and 70 pt. That is the mechanism behind +3 pages: an over-budget page spills its tail, the tail
lands on the next sheet, and every sheet after it shifts.

## Why no arm can pay it

The shave walks `w:before` values. On these pages the height is **not in the gaps** — it is in the
table rows, and after the gaps are gone there is nothing left to take. `cellGrow` on those pages is
553 and 395 twips, an order of magnitude below the debt, and the pinned-growth arm needs
`cellPinnedTw >= FOOTER_SHAVE_MIN_TW` (1500) before it will move at all, which it does not here.

So the page is over by ~100 pt of **row height**, and the only levers that reach row height are the
two that were measured and refuted on 12 Dec: `w:trHeight hRule="exact"` is a hard clip in
LibreOffice, and `atLeast` at the content floor changes no pixel.

## What that leaves, and what must NOT be tried

The writer's own geometry is taller than the source's on these pages — page 5's content needs
18510 tw where the source page drew 16836. Reducing the *charge* cannot help, and this run measured
that it makes Google worse: the box-dependent charge renders `041122` at **14** pages where HEAD
renders **12**. The pitch itself has to come down, which is the auto line box, and AUTOPAGE has
already fired on pages 1, 2, 4, 5 and 6 without bringing them under budget — so the auto box on this
document is not paying either.

**The next run should not spend an upload on `041122`'s page geometry.** The honest next question is
whether the 2,653 anchored drawings this document carries (`08_image_count` render 2653, source 1)
are inflating the row heights the writer computes — that is the same emission defect `401` shows from
the other side, and it is where both documents point.

## Measured the same run: the anchored shapes are worth one page of the three

Both forms were rebuilt with every `<w:drawing>` removed (2,653 from `041122`, 2,656 from
`Fillable`), everything else byte-identical, and rendered through Google by `gpage.py`:

| document | source | HEAD | every drawing stripped |
|:--|--:|--:|--:|
| 041122-Account_Opening_Form | 9 | 12 | **11** |
| Account_Opening_Form_Fillable_filled | 9 | 12 | **11** |

So the shape emission costs **one page of the three**, on both documents, and the other two are the
over-budget rows above. `08_image_count` records `render 2653, source 1` for `041122` — one image in
the source, **2,653 anchored shapes emitted**, every one of them `wrapNone` and `relativeFrom="page"`.

That is the same defect `401` shows from the other side (26 shapes → 1 empty sheet), and it is now
measured on two documents of very different shape counts. **It is an emission defect, not a page
geometry one**, and it is the first lever on this class that has a measured Google page in it.

Removing the drawings is not a fix — the rules are the form. The fix is emitting one shape per drawn
path instead of one per fragment, or grouping them, and it needs a 244-document convert, `p2w.py`
scoring and `regress.py --check` before it can land. It is the next run's first job on this class.
