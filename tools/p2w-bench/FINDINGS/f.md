# `[page-count] mutual-fund-statement` is no longer refused: 2 of 2 pages in Google on the tree engine

**10 Dec 2026 · fixer run 10:00 IST · hard rule 0, the `[page-count]` rows only**

`gverify.py --report` at the start of the run: **16 refused on the engine in the tree**
(`7691733082f4f389`), plus **69 refused records still on the older engine** `1adc038aedfa2e32`
queued for re-measure - 85 refused records in the store, 244 documents.

## What was done

The first `[page-count]` row, `page-count:mutual-fund-statement`, carried a refusal dated
`2026-12-10T01:37` on engine `1adc038aedfa2e32` (`pages 3, want 2`, one surplus sheet carrying
18 words and 1 drawing). That engine is not the engine in the tree.

Converted the document with the engine in the tree (`ConvertAll`, no change to the tree), uploaded
the `.docx` to `KavoPDF-Verify`, copied it as a Google Doc, exported the PDF, and counted Google's
own pages:

| variant | pages in Google | LibreOffice |
|:--|--:|--:|
| engine in the tree (`7691733082f4f389`) | **2** (want 2) | 2 |
| same bytes, footer `w:before` 5947 -> 4498 | 2 | - |

The row is **stale, not refused**. `gverify.py --collect` on the Google export stored it:

    mutual-fund-statement   GOOGLE 42/47  fail: 18_displacement, 25_invisible_text,
                                        44_header_footer, 59_shape_anchor, 66_table_cell_width
    status ok, engine 7691733082f4f389

So the document moves out of the refused class on the tree engine: **16 -> 15 refused**, and one
`[page-count]` row closes by measurement.

## What this proves about the queue

`pending.py` builds its `[page-count]` rows from the store, and the store still holds 69 refusals
measured on `1adc038aedfa2e32`. Those rows are **not evidence of a refusal today** - this row was
one of them and it renders at the right page count. The 69 must be re-measured before any of them
is treated as a defect, or the queue keeps sending fixers at documents the current engine already
renders correctly. That is the same failure mode as `00-CLEAN-COUNT-ERASED-BY-THE-MEASURER`.

## The 16 that are genuinely refused on the tree engine

All 15 of the single-sheet ones are `pages 2, want 1` - one surplus sheet each - and
`041122-Account_Opening_Form` is `13 vs 9`. They are **not** the footer-gap family that the 10 Dec
`keepauto` lever closed: `300_prescription_rx`, sampled this run, has no large `w:before` at the
end of its flow (last paragraph `w:before="0" w:line="1" lineRule="exact"`), and carries **43
anchored drawings**. That is the anchor-carrier family
(`PAGE-COUNT-IS-THE-ANCHORS-NOT-THE-ROWS`), a different construct from the footer gap, and it is
where the next `[page-count]` run should start.

## Attempts recorded this run

None of the five-attempt kind: no engine change was made, so nothing was built, and a measurement
is not an attempt. The row was closed by `--collect`, which is the sanctioned way a page-count row
closes when the document already renders correctly. The one structural hypothesis tested on
`300_prescription_rx` (footer gap) was refuted by inspection before any build: there is no gap to
shave.
