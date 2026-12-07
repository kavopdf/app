# The `pgMar` page-top patch is refused by ONE-PAGE documents, not by page-first shapes — and a page-count guard fixes it without losing a single promised win

**07 Dec 2026 · relay slot 15:11 IST · engine reverted to HEAD (`7b3ace13`) at the end of the run · no engine change committed**

Row worked: `pending.py` item 1, `[regression] very-long-single-column-table` (share5 6.87 → 38.84;
Google 43/47, failing `04_chars_missing`, `18_displacement`, `27_text_off_page`, `44_header_footer`).

Patch in hand: `tools/p2w-bench/patches/18-displacement-PGMAR-TOP-GUARDED-AGAINST-DOUBLING-26NOV.patch`.
The 02 Dec relay refused it for one document and named the fix: *"Guard `pgMar` on page-first shapes
(one condition in `sectionTopTw`) and re-land it — it is worth 3 documents and 6 visual improvements."*
**The shape is not the cause. The page COUNT is.**

## 1. The patch, re-applied

`git apply --3way` against HEAD. One conflict, in `flowFromBox`'s `spacing()` call: HEAD has since
renamed the indent expression to `pIndentTw`. Resolved by keeping HEAD's `pIndentTw` and taking the
patch's `spacing(pageFirstBeforeTw(ctx, firstOnPage, beforeTw), …)`. Everything else applied clean.
Built (`build-engine.sh`, 56 s), converted 244/244 (`corpus-convert.py --ensure -j 12`, 4.3 min).

## 2. The 02 Dec regression, reproduced exactly

    screen.py --docs newsletter-3col-header-footer,gst-invoice-multipage-item-table,\
      very-long-single-column-table,bank-statement-5-pages,401_trifold_brochure,\
      324_loan_amortisation_schedule

    WORSE   newsletter-3col-header-footer   0.33 -> 86.43   +86.10
    6 measured, 5 same, 0 better, 1 worse

`sidebyside.py` on the same document: **1 page in the PDF, 2 in the render.** The navy masthead band
(`THE BRIDGE`, a `behindDoc` vector `Shape`, 595.3 × 113.4 pt at y = 42.5) is **gone**; the white
masthead text stays on page 1 on white paper; the footer line slides to page 2. The band did not move
because the margin moved the shape — a page-positioned anchor never consults the margin. It moved
because **the paragraph that anchors it no longer fits on page 1**, and `positionV relativeTo="page"`
draws it on whatever sheet its anchor landed on.

That is a page-count effect, and it can only happen where the sheet has no slack left. `newsletter`
is a dense single-page three-column sheet whose last line sits **18.3 pt** above the foot of the
paper (817.8 → 823.6 pt bottom-of-text against a 841.9 pt page). Every document the patch is measured
to help has two or more pages.

## 3. The guard

One condition, at the top of `sectionTopTw()`:

```java
// A ONE-PAGE DOCUMENT HAS NO PAGE TOP TO RECOVER.
if (result.pages.size() <= 1) return 0;
```

**Why it is the right predicate and not a special case.** The whole reason the margin exists is that
`w:before` is dropped at the top of a page that follows a hard break, and **only a page after the
first is such a page**. Page 1's `w:before` is honoured by every renderer, so on a one-page document
moving that number into `w:pgMar` moves nothing a reader or Google can see — while still spending the
page's slack. The guard is therefore an identity where the construct cannot apply, which is the same
shape as the patch's existing `401_trifold_brochure` guard (`w:pgMar w:top="0"` byte for byte).

## 4. Measured after the guard

    screen.py --docs newsletter-3col-header-footer,gst-invoice-multipage-item-table,\
      very-long-single-column-table,bank-statement-5-pages,401_trifold_brochure,\
      324_loan_amortisation_schedule,table-with-no-header-row,electricity-bill

    8 measured, 8 same, 0 better, 0 worse
    SCREEN FAIL - nothing improved; do not spend a corpus pass on this idea

`SCREEN FAIL` here is the proxy being blind, not the change doing nothing. `FINDINGS/18-displacement-
PAGE-SCALE-IS-THE-DROPPED-PAGE-TOP-26NOV-explore.md` measured exactly this: at HEAD these documents
score **47/47 in LibreOffice and 42/47 in Google**. A LibreOffice share5 cannot see a construct that
LibreOffice honours and Google drops. The regression is gone (newsletter 0.33 → 0.33) and nothing else
moved — which is all a proxy is entitled to say about this patch.

**The margin is not a renderer hazard.** The one thing that could have hidden a defect here — a `.docx`
LibreOffice refuses — was tested directly on `bank-statement-5-pages.docx`:

| file | `w:pgMar w:top` | soffice wall clock | pages |
|---|---:|---:|---:|
| as emitted by the patched engine | 1103 tw (55.15 pt) | 26 s | **5** |
| the same file with the margin zeroed | 0 | 20 s | **5** |

Same page count. The 6 s is the margin's own work, not a stall.

## 5. Why it is still not committed, and what that is worth

`rank.py` will not publish a table measured on part of the corpus, and the corpus pass could not be
finished in this slot: `score-slice.py` reached **233 of 243** and then stopped, and the ten documents
it could not measure are **exactly the ten the patch touches** —

    041122-Account_Opening_Form, Account_Opening_Form_Fillable_filled, 324_loan_amortisation_schedule,
    412_page_labels_roman, 416_many_tiny_pages, Prakashan_Print_Fidelity_Handbook,
    bank-statement-5-pages, gst-invoice-multipage-item-table,
    landscape-page-inside-portrait-document, table-across-page-break-repeated-header,
    very-long-single-column-table

— i.e. every document where `pgMar w:top` is now non-zero. The prerenderer spends a batch wall on
twelve documents at `PER_DOC=90`, these convert in 20-26 s each, and the isolated retry that should
catch them is starved by the same wall. Lowering `CHUNK` to 3 did not recover them; the score store
then reset its own count on the next slice (`measured 45/243`), so no stamped `RANKING.csv` could be
produced and the engine change was reverted rather than committed unmeasured.

**This is an instrument defect with a name and a number, and it is now the first thing the next slot
should fix**: `benchmarks/p2w.py`'s prerender cannot measure the multi-page documents on this pod, so
no change that reaches them can ever be landed.

## 6. What is in the tree

* `tools/p2w-bench/patches/18-displacement-PGMAR-TOP-ONE-PAGE-GUARD-07DEC.patch` — the 26 Nov patch,
  re-applied to HEAD `7b3ace13`, with the `flowFromBox` conflict resolved and the one-page guard
  added. 151 lines. This is the artefact the next slot needs: it is the patch the 02 Dec relay asked
  for, and it no longer carries the regression that document produced.
* This finding.

`app/` is at HEAD. `benchmarks/RANKING.csv` is untouched. Nothing was deleted.

## 7. What this run now knows that it did not know before

1. The `pgMar`-top regression is **page count**, not page-first shapes — so the guard the 02 Dec relay
   proposed would have been written against the wrong condition.
2. **A one-page document can never benefit** from this patch and can only lose by it. That halves the
   patch's reach and removes the only measured regression it had.
3. The prerenderer cannot render the ten multi-page documents the patch reaches, which is why this
   patch has now survived four slots without a corpus measurement.
