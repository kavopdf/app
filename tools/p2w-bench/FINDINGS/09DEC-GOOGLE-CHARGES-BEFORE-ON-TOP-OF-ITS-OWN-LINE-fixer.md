# Google charges w:before ON TOP of its own line box - the exact construct is the refusal

**09 Dec, relay/fixer.** The 190 page-count refusals are not the pitch rung and not table
height. They are the `lineRule="exact"` construct the engine writes on every flow line, and
Google Docs does not implement it. This is measured end to end on the real renderer, with the
numbers on both legs, and it is the reason the pitch rung is a red herring.

## What the engine writes, and what each reader does with it

Every flow paragraph is written

    <w:spacing w:before="{pitch - 13}" w:line="13" w:lineRule="exact"/>

The pitch is carried by `w:before`, and `w:line` is a 0.65 pt hairline. LibreOffice implements
`exact` and advances the line by `before + line` - the pitch, exactly. Google Docs does not
implement `exact`: it lays its own single line height and charges the whole `w:before` on top.

## Measured, 313_power_of_attorney (a document with NO table in it)

Source page pitch 15.00 pt (300 tw). Uploaded, converted to a Doc, exported, both PDFs opened:

    LibreOffice   advance 15.00 pt   = 14.35 before + 0.65 exact line   -> 1 page
    Google        advance 26.35 pt   = 14.35 before + 12.00 own box      -> 2 pages
    error         11.35 pt a line, 30 lines, five lines pushed to page 2

That single number explains the shape of the class: 172 of the 190 refused documents write
this construct on more than half their paragraphs, and the median refused document overflows
by 16 words - one to five lines, which is exactly what 11.35 pt a line buys.

It also disproves the attribution in
`REFUSALS-JUMPED-ON-07DEC-THE-PITCH-RUNG-IS-THE-TRADE-10DEC-agent.md`. `fa45d2bad` changed no
byte of 313_power_of_attorney (it has no table), yet the document went from `ok` to
`page_count_refused` between engine `fcd536d1c5423b13` (8 refused) and `7937e17cfa17d32a` (191
refused). A document the commit cannot reach cannot have been refused by it. The rung is not
the trade; this is.

## The fix that works on Google and does not work on the proxy

`-Dp2w.lineRule=auto` (the engine already had it, off by default) keeps the advance and moves
the remainder into `w:before`: `before' = before + line/20 - AUTO_LINE_EM*size`.

    Google, Drive round-trip, five refused documents:
      313_power_of_attorney       2 -> 1 page   pitch 26.35 -> 15.50
      340_bill_of_lading          2 -> 1
      353_admit_card              2 -> 1
      76_devanagari_table         2 -> 1
      19_hanging_indent_txtpos    2 -> 1
      07_stamp_over_table         2 -> 2   (not a flow-line document)

    LibreOffice, whole corpus, 243 scored:
      AUTO_LINE_EM 1.15   181 documents worse   (legal-indian-court-03 0.01 -> 94.04)
      AUTO_LINE_EM 1.16   202 documents worse

**So it was reverted, nothing landed.** The advance auto writes is
`before + line/20 - AUTO_LINE_EM*size`, so the em constant has to be the reader's own box, and
the two readers disagree: LibreOffice's box is 1.16 em (measured on 313: 1.15 -> 15.1 pt
advance, 1.16 -> 15.0 exact, 1.17 -> 14.9, 1.20 -> 14.6), Google's is 1.20 em. No single
constant is exact in both, and a hundredth of an em a line accumulates: 4 pt over forty lines,
against a 5 pt tolerance.

The 1.16 run's casualties are not drift, though, and that is the open lead. They are documents
writing `w:line="13"` / `w:line="12"` with `lineRule="auto"` - the floor branch, which fires
when the pitch is under one box and writes `beforeTw + lineTw` into an attribute whose unit
under `auto` is 240ths of a line, not twips. legal-indian-court-03 writes it on 24 of 97
paragraphs and reads 93.34 share5. Converting the pitch into 240ths (`pitch_pt / box_pt * 240`)
does not move that document, because its pitch is 0.65 pt and 13 twips happens to equal 13
240ths - so the collapse is upstream of the unit question, in the paragraphs that have no gap
of their own at all.

## What the next attempt should do

Do not land `auto` as a blanket default. Narrow it to the paragraphs the construct is wrong
for - a flow line whose pitch is at least one full box, where `before` is really carrying the
pitch - and leave every paragraph that already sits at a hairline pitch on the exact construct
it has today. That is a per-paragraph test the engine can make and this run did not: the flag
is document-wide, so the 190 that need it and the 200 that are hurt by it were changed
together.

The measurement to beat, before anything lands: Google page count on a refused document, and
`RANKING.csv` byte-identical on all 243.
