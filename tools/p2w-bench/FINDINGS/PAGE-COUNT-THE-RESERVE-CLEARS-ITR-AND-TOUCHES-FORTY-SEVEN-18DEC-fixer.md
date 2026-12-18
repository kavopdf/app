# THE REWRITTEN-PAGE RESERVE CLEARS itr IN GOOGLE — AND THE CODE'S CLAIM THAT IT CANNOT MOVE A PASSING DOCUMENT IS FALSE

Written 18 Dec 2026 by the fixer run that claimed the slot at 00:56 IST.
Every number below is copied from a tool or from a PDF this run rendered through Drive. Nothing in
`app/` was changed and nothing was committed to the engine.

## 0. Where the run started

    python3 tools/p2w-bench/gverify.py --report | head -4

    244 verified | 13 pass every check offered | 226 fail at least one | 5 refused (page count)
    refused (page count), both gates: google 5 of 244, libreoffice 0 of 244

Stage A (Google refusals zero, LO refusals zero) — LO is already 0, Google is 5, so the only legal
row was `[page-count]`. The five:

    041122-Account_Opening_Form              renders 12, source 9
    Account_Opening_Form_Fillable_filled     renders 12, source 9
    Prakashan_Print_Fidelity_Handbook        renders 12, source 10
    eq-matrix-05                             renders 2, source 1
    itr-computation-with-slab-table          renders 2, source 1

## 1. The five re-measured by this run, through the documented route

All five were pushed through Drive exactly as `GVERIFY-BRIEF.md` documents (platform `upload` ->
`GOOGLEDRIVE_CREATE_FILE` as `application/vnd.google-apps.document` -> export as PDF ->
`gverify.py --collect`). Every count reproduces the store:

    041122-Account_Opening_Form      rendered to 12 page(s), the source has 9
    Account_Opening_Form_Fillable_filled  rendered to 12 page(s), the source has 9
    Prakashan_Print_Fidelity_Handbook     rendered to 12 page(s), the source has 10
    eq-matrix-05                     rendered to 2 page(s), the source has 1
    itr-computation-with-slab-table  rendered to 2 page(s), the source has 1

Committed as `7b15aae2d`.

### The instrument: CORRECTED 18 Dec by the `:10` run — it was the ARM, not the instrument

> **CORRECTION, 18 Dec (the `:10` fixer run).** The paragraph below is wrong and is kept only so the
> correction has something to point at. `14 / 14 / 19 / 2` is **the `-Dp2w.autoreserve=1200` build's
> own render**, measured through the documented route: `041122` 14, `Fillable` 14, `Prakashan` 19,
> `eq-matrix-05` 2. The sub-agent was not using a broken instrument; it was measuring this arm's
> build, and the arm makes three of the four refusals worse. The 17 Dec run measured the same
> documents through `GOOGLEDRIVE_UPLOAD_FROM_URL` and got 12/2/12/12/2/2/2, agreeing with the
> documented route, so the two routes do not disagree on a build. **Do not repeat "never measure with
> `UPLOAD_FROM_URL`"** — `probe-docx.sh` is built on that route and the claim would retire a working
> tool. Evidence: `FINDINGS/18DEC-SEVEN-ARMS-REFUTED-AND-THE-RESERVE-IS-THE-BAD-NUMBER-18DEC-fixer.md` §3.

A sub-agent on this run measured the same five on the same engine through `GOOGLEDRIVE_UPLOAD_FROM_URL`
with `mime_type=application/vnd.google-apps.document` and got **14 / 14 / 19 / 2 / 2**. Those numbers
are not Google's render of these bytes: the same bytes through the documented route give 12 / 12 / 12.
The URL-import route converts the `.docx` differently. **Do not measure with it.** This is a second
instrument in a pipeline that already had one too many.

## 2. What the surplus pages carry (`--collect`'s own census)

    041122 / Fillable  page 10: 143 words, 5 drawings, 0 images
                       page 11: 125 words, 142 drawings, 665 images
                       page 12:   0 words, 1 drawing, 15 images      <- an empty carrier
    Prakashan          page 11: 170 words, 27 drawings, 19 images
                       page 12:   0 words, 1 drawing, 22 images      <- an empty carrier
    itr                page  2:  24 words, 7 drawings, 0 images      <- real content, one row

The three forms and the handbook each end on a page with **no words at all**, and their surplus is
carried by the drawings: `041122`'s `word/document.xml` is 3.99 MB holding **2653 anchored
`wps:txbx` shapes** for 9 pages. Google lays those anchored text boxes in flow where LibreOffice
honours the anchor, which is why LO is 9 pages and Google is 12 — the same construct, two renderers.
That is a separate, larger arm than the one below and this run did not touch it.

## 3. The arm: the rewritten-page reserve

`DocxWriter.java:3132-3145`. When a page has been rewritten with `lineRule="auto"` and its own model
still overruns the paper (`autoRewriteTw > pageBudgetTw`), the fit reserve is raised from 96 twips to
`p2w.autoreserve`, default **400**.

    -Dp2w.autoreserve=400   itr: FLOW overTw=183  ... writtenTw=15636
    -Dp2w.autoreserve=1200  itr: SHAVE over=1209  left=0  writtenTw=15636

Measured through Drive on the same source PDF, same engine, only that flag different:

    HEAD (autoreserve 400) : 2 pages, page 1 last text y 834.2 of 842, page 2 last text y 53.6
    autoreserve 1200       : 1 page,  last text y 828.1 of 842        <- source is 1

**The arm clears `itr-computation-with-slab-table` in Google.** That is a real refusal, cleared, on the
renderer that decides.

## 4. Why it was NOT landed: the code's own justification is false, measured

`DocxWriter.java:3141-3142` says of this reserve:

> Every document it touches is already page_count_refused in Google, so no document that passes
> today can be moved by it.

Measured this run — the whole corpus converted twice on the same engine, once at the default and once
at `-Dp2w.autoreserve=1200`, and `word/document.xml` hashed for all 244:

    changed: 47 of 244

    041122-Account_Opening_Form, Account_Opening_Form_Fillable_filled, Prakashan_Print_Fidelity_Handbook,
    eq-matrix-05, itr-computation-with-slab-table      <- the 5 refusals
    + 42 documents that are NOT refused today, among them
    350_question_paper, gst-invoice-multipage-item-table, legal-lineno-table-04, 322_mutual_fund_factsheet,
    323_credit_card_statement, 340_bill_of_lading, 353_admit_card, 80_gstin_pan_cin_ifsc_table,
    academic-paper-ieee-2col-abstract, journal-2col-with-footnotes, ... (full list in the attempt record)

**5 of 47 are refused; 42 are documents that pass or fail checks but are not refused.** The reserve
therefore CAN move a document that is not refused, and 42 of them would need a Google measurement
before this could land. That is the measurement the next run owes this arm — not a re-derivation.

The 400 was chosen on a sweep (`353_admit_card` and five more: 400 and 800 gave the same page count and
the same checks, 160 still refused). This run's measurement does not overturn that; it only shows the
raise is not free, which is exactly what the comment claimed it was.

## 5. The cell-gap shave, refuted with numbers (a sub-agent, this run)

The candidate "let the cell-gap shave fire when the flow fits but Google's extra does not" was built
and measured over all 244 documents:

* the guard at `DocxWriter.java:2545` (`writtenTw + googleExtraTwSeen <= pageBudgetTw`) blocks it on
  the itr page, and it is the ONLY page in the corpus where `written <= budget < flow`;
* `shaveTableGaps` is all-or-nothing and pays **0 on 22 of the 23 pages** it reaches; on itr it is
  asked for 1657 and returns 0 (`CELLGAP grow=1657 paid=0`);
* over the whole corpus the change alters exactly **1 document** (`64_newspaper_uneven_columns_ad_boxes`)
  and does nothing at all to the row it was written for.

Dead arm. Do not rebuild it.

## 6. What the next run should do with this

1. `-Dp2w.autoreserve=1200` clears itr. Land it only after measuring the 47 changed documents on
   Google (and the LO leg of the same 47), or narrow the reserve so its changed set is the refused
   set — and prove the narrowing, do not assert it.
2. The three forms and Prakashan are NOT a reserve problem: their surplus is 2653 anchored text boxes
   laid in flow by Google. That is a construct problem, and `041122` alone carries 665 images on one
   Google page.
3. ~~Never measure with `GOOGLEDRIVE_UPLOAD_FROM_URL` + `mime_type=google-apps.document`; it reports
   14/14/19 where the documented route reports 12/12/12.~~ **WITHDRAWN 18 Dec: 14/14/19 is the
   `autoreserve=1200` build, measured through the documented route. The route is fine; the arm is
   worse. Do not land the reserve — see
   `FINDINGS/18DEC-SEVEN-ARMS-REFUTED-AND-THE-RESERVE-IS-THE-BAD-NUMBER-18DEC-fixer.md` §3.**
