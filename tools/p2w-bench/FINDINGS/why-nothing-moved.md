This run made **no attempt** on 18_displacement, and that is the honest result: both candidate
constructs were refuted by measurement before a build was spent on them.

1. **The handoff's lead - "make Google honour the page-top w:before" - cannot clear any of the 45
   solo-18 documents.** A census of all 45 (sub-agent A, `FINDINGS/01JAN-TOP-GAP-IS-NOT-THE-OFFSET-ON-THE-45-SOLO-DOCS-01JAN-agent.md`)
   read the built .docx: the page's first paragraph carries **w:before = 0 in 42 of 45**. The three
   non-zero ones (417 61.35 pt, balance-sheet-and-profit-loss 38.85 pt, landscape page 2 44.0 pt)
   have med_dy of +2.3 / -11.9 / +6.3, nowhere near their gap. The first block is always a w:p
   direct child of w:body, never a table. So there is no top gap to honour on these documents.

2. **The 11 block-shifted solo-18 documents are not a page-top effect at all** (sub-agent B,
   `FINDINGS/01JAN-BLOCK-SHIFT-IS-THE-PRE-TABLE-EXACT-SPACER-01JAN-agent.md`): the displacement
   starts at the first table, and the construct is the engine's **pre-table spacer paragraph written
   w:lineRule="exact"**, which Google lays at max(2.65 pt, 2.29 x declared). Predicted +11.1 pt
   against med_dy +13.0 on balance-sheet-two-columns-of-figures; 342_packing_list first row +11.28
   predicted +10.1. On annual-review-2col-uneven-columns (no spacer above the table, med_dy -4.2)
   the term is the writer's baseline-in-line-box assumption (1.138 em) against Google's
   box_bottom - descent: predicted -4.16 against -4.2 measured.

3. **The construct already exists and already cannot land.** Attempt 112 built it (spacer auto line,
   before = spacerTw - 27); attempt 114 landed it scoped to zero-drawing documents (2 of 244 moved,
   362_price_list_dense became clean, Google 46 -> 47). Attempt 112 on all 131 spacer documents lost
   59_shape_anchor on 21 documents. Two prior sub-agents proved no docx-visible predicate widens it:
   drawing-count admits 6 losers for every N > 0, the 59-subject predicate also fails, and this run's
   check of the anchor-reference predicate is dead too - **every drawing in all 45 solo-18 documents
   is positionV relativeFrom="page"**, so there is no "moves with the paragraph" group to admit.
   The 45 documents use only Arial, DejaVuSans, Times New Roman, DejaVuSerif, Courier New and
   DejaVuSansMono - all already in autoBoxFaceEm except DejaVuSerif, which attempt 113 refused for
   LibreOffice debt - so there is no face-table gain either.

No document became clean. Google clean 47 of 244, LibreOffice clean 81 of 244, refused 0 and 0,
Stage B snapshot CLEAR.
