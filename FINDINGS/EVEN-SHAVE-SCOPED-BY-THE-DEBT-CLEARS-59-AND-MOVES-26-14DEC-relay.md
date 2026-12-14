# THE EVEN-SHAVE ARM CLEARS 59_landscape_mixed_portrait, DOES NOT FIRE ON THE TWO DOCUMENTS IT WAS AIMED AT, AND MOVES 26 OF 244 TO DO IT

14 Dec 06:22-07:05 IST relay (the :10 slot, after the :50 slot's dead claim was recovered).
Engine in the tree at the start and at the end: `a8562a56bb5e7cb3`. Arm engine: `1395e95cdb7f8466`.
Every number below was measured in this run.

## What the arm was

`DocxWriter` already carries an arm that pays a page's own Google overrun out of its gaps EVENLY
(`shaveEvenly`, `DocxWriter.java:2481-2493`), capped at `EVEN_SHAVE_MAX_TW = 1200` tw (60 pt,
`:1335`), so that each gap moves by a fraction of the debt and the movement stays under the 5 px the
displacement check resolves. It was written for `77_arabic_rtl_document` and gated on
`carriesRtlText(pg)` (`:928`).

The 13 Dec refusal map (`FINDINGS/REFUSALS-SEPARATE-INTO-TWO-MECHANISMS-AND-401S-SURPLUS-IS-EMPTY-13DEC-relay.md`)
splits the 16 refusals by mechanism, and exactly two are `tail-spill` - the shape an even shave can
pay: `300_prescription_rx` (Google 873.9 pt on 841.9, surplus 31.9) and
`newsletter-3col-header-footer` (899.9, surplus 57.9). Both debts are under the 60 pt cap. Neither
carries RTL text, so the only arm that can pay a short tail was gated off on a property neither of
them has.

The arm: drop `carriesRtlText(pg)` and keep the arm's own three scopes - a Google excess must exist
on the page, it must be over the sheet, and `shaveEvenly` must find the whole debt in the page's
gaps or it pays nothing.

## What it measured

Built, `corpus-convert.py --force` on 244/244, engine `1395e95cdb7f8466`.

    word/document.xml content-changed vs HEAD   26 of 244
    of those, refused documents                  6   (041122, 330, 59, Fillable, Prakashan,
                                                      price-list-right-aligned-amounts)
    of those, 300_prescription_rx                  NO
    of those, newsletter-3col-header-footer        NO

**The arm does not fire on either document it was written for.** On both, the page already overruns
the writer's own model, so the later squeeze owns the page and this arm never sees a
`googleOverTw > 0` on a page the model says fits.

The 6 refusals it did change were rendered through Drive, unique names, `gpage.py --suffix evs1
--tag p2w-evenshave-14dec-relay`:

| document | source | HEAD (store) | arm |
|:--|--:|--:|--:|
| 59_landscape_mixed_portrait | 2 | 3 | **2** |
| 041122-Account_Opening_Form | 9 | 12 | 12 |
| Account_Opening_Form_Fillable_filled | 9 | 12 | 12 |
| Prakashan_Print_Fidelity_Handbook | 10 | 13 | 13 |
| 330_cad_drawing_sheet | 1 | 2 | 2 |
| price-list-right-aligned-amounts | 1 | 2 | 2 |

**One Google refusal cleared (16 -> 15), for 20 non-refused documents' bytes moved and not
measured.** That is displacement bought for one page, which is the trade `OWNERSHIP.md` §5 forbids,
so the change was reverted whole: tree back at `a8562a56bb5e7cb3`, corpus reconverted on it.

## The next arm this licenses - scope the shave to the page the surplus can be on

The 20 documents that moved are the evidence that the gate is in the wrong place. An overrun on a
page that is FOLLOWED by another page costs nothing: the content flows onto the next sheet and the
page count is unchanged, so a shave there moves pixels and buys no page. An overrun on the LAST page
of the document is the only one that can produce a surplus sheet. `59` cleared because its surplus
was on its last page.

So the scope should be "this is the last source page of the document", which is a general property
of the page and not of the document. That is unmeasured and is the arm to build next; the prediction
it makes is that `59` stays cleared and the 20 fall out.

## Two static measurements taken in this run that change what the next run should spend

Both are read-only and are in the same run's record:

1. **The `eq-matrix-05` shortfall is not in its table rows.** The 11 rows are 1305 tw of an 8447 tw
   page model and their charge (3760 tw from the emitted bytes) already exceeds the 12 Dec probe's
   prediction for what Google lays in them (4454 tw). The rows explain none of the 12392 tw
   shortfall; ~650 pt has to sit in the 25 prose/equation paragraphs, whose declared boxes are 5655
   tw. The 14 Dec relay's lead - "cellGrowTw charges 3904 where Google lays 12400" - compares a row
   charge against a whole page's shortfall and is not two measurements of one quantity.
2. **`script-devanagari-heavy-08`'s 425 missing twips are the cell paragraphs' `w:before`.** 546 tw
   are declared across the 21 cell paragraphs and only 182 survive, because every route from a
   cell's space-before to the page runs through a per-row `Math.max` (`rowContentTw` :9410,
   `rowGrowTw` :9412) and then the row's `w:trHeight 580 atLeast` floor. 182 < 426 < 546: the
   number brackets the gap, and a change written in the row-max idiom cannot fire this page.

## Falsification

The 59 measurement is wrong if `gpage.py`'s export is not the arm's bytes. It is: the release
`p2w-evenshave-14dec-relay` holds the 6 .docx built from the patched tree and each was uploaded and
resolved under its own `__evs1` name. The blast-radius number is wrong if `word/document.xml`
content is not what the renderer sees; it is, and the zip-level sha256 that reads 244 of 244 changed
is a red herring - `diff -rq` on two extracted docx shows identical content, so the file hash moves
with zip metadata and only the content hash is a blast radius.

## Second measurement in the same run: the last-page scope does NOT narrow it, and why

The first arm's 20 moved non-refused documents were predicted to be pages that are not the last page.
Built and measured: gate the shave on `pageIdx == lastBodyPage` (keeping the RTL gate the arm was
proven under), converted 244 of 244 on `74b7108307899e14`.

    word/document.xml content-changed vs HEAD   21 of 244   (was 26)

It removed **5** documents, not 20, and the corpus explains why: most of these documents are ONE
page, so the last page is the only page and the property does not discriminate.

**The general finding, and the reason no future run should spend renders on this arm:** the
documents it moves that do NOT refuse are pages whose model predicts a small Google overflow that
Google does not actually have; the documents that DO refuse are pages whose model under-predicts a
large one. The SIGN of the model's excess is not a property of the page, so no page-level scope
separates them. The arm is a coin flip on the prediction, not a fix. Reverted; tree rebuilt to HEAD
`a8562a56bb5e7cb3` and 244 converted on it.

What this leaves for the class: the trigger itself. `writtenTw + googleExtraTwSeen > pageBudgetTw`
reads 8307 against 11904 on `eq-matrix-05` whose Google height is 1035.8 pt, i.e. the model is at
40 % of the renderer. Every arm that pays a page's predicted overrun is measuring the model's error,
not the page's, and that is why six different arms have cleared one document each and moved twenty.
