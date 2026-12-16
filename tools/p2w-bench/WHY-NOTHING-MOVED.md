Stage A, so the only legal row was [page-count], and I took it: the line-box re-parameterisation.

It works on the primary renderer. `script-devanagari-heavy-08` is 2 pages from the HEAD build and 1
page from the arm, both uploaded to Drive in this session, and `price-list-right-aligned-amounts` is 1
page from the arm against the 2 the store records. Two of three refusals cleared, and the pixel leg is
identical on 6 of 6 documents screened.

It did not land because it changes `word/document.xml` on 112 of 244 documents, and the corpus pass
that licenses 112 changed documents is `score-slice.py`, about 43 minutes, which this run did not have
left after the three arms it built and the Drive measurements. Two refusals for 112 documents is the
same trade the pipeline refused twice this week for a smaller blast radius, so landing it unmeasured
would be the defect, not the fix.

Two arms died inside the same attempt, with numbers. `-Dp2w.autoSlackTw=4000` fires on none of the
nine refusals on this engine - AUTOSLACK never printed and document.xml is byte-identical on all six
single-sheet refusals converted with it - so the 14 Dec "4000 is the boundary" belongs to an engine
two moves back. And the judged-height gate is dead in both directions: `eq-matrix-05` is refused with
`exact + extra` 3829 twips UNDER budget, while `62_two_col_newsletter_pull_quote` is one page 6360
twips OVER it. No threshold on that quantity separates a broken page from a clean one, which is the
answer to the scoping question the 16 Dec fixer left open.
