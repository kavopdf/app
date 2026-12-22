# Why no document became clean in Google this run

`415_inline_images` DID become clean in Google - 41/42 FAIL (`18_displacement`) to 42/42 PASS,
measured in the same run with a base control that reproduces the stored verdict exactly. It is not
in the clean count because the pass that did it is dormant by default and the corpus was not
rebuilt with it on: turning it on moves `word/document.xml` in 112 of 244 documents, and that
needs a whole-corpus Google pass this run did not have.

The reason the arm was not landed is a measurement, not a missing lever. This run implemented the
tier-2 payment that `linebox.py` documented and never coded, added the top-margin ceiling that
implementation turned out to need, and then measured the whole corpus in LibreOffice - not a
sample: **29 of 244 documents lose a check and 7 gain one, net -29.** `table-with-rotated-header`
47 -> 45, `23_timetable_grid_txtpos` 47 -> 45, `318_court_summons_form` 47 -> 45,
`legal-lineno-table-04` 44 -> 42, `08_two_overlapping_stamps` 40 -> 38. One clean Google document
bought with 29 checks in the renderer the user opens as a Word proxy is the trade `regress.py`
exists to refuse.

So the arm is landed behind its own switch (`P2W_LINEBOX_TIER2`, off even when `P2W_LINEBOX` is on)
rather than reverted, so the next run starts from the number instead of re-deriving it, and so a
run that switches the pass on does not silently inherit a -29.

And the class is smaller than the last handoff said. Of the 47 documents that fail `18_displacement`
and nothing else, **19 carry the construct at all** - the other 28 either have no exact line box in
the document (15) or have one that is already at or above Google's floor (13: `341_shipping_manifest`
300 of 301, `table-with-no-header-row` 208 of 209, `bus-timetable` 165 of 166). Diagnosed paragraph
by paragraph on `table-with-no-header-row`: 0 of its 209 paragraphs are the defect. Its displacement
is the table-row family, not the line box.

That is why nothing moved in the count: the largest lever in the corpus is now measured to be one
document wide in this construct, and its repair costs the secondary renderer 29 documents.
