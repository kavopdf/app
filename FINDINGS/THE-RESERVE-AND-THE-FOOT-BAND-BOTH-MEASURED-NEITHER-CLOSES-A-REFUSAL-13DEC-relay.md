# The reserve and the foot band: both measured, neither closes a Google refusal

**13 Dec 2026, relay slot 14:41 IST · engine `a8562a56bb5e7cb3` · Stage A**
**Google refusals 16 of 244 at the start of the run, LibreOffice 7 of 244. Nothing landed.**

---

## 0. The slot

The :50 run claimed at 08:25:18Z and produced nothing - no beacon beat (beacon-fixer last beat
08:06:58Z, from the run that released at 08:09:49Z), no commit, no timeline line. At 09:08Z
`round.py --claim-fixer` still read it as busy (43 min of 45); at 09:11:44Z it took the slot and
archived the claim as dead. Nothing was force-released.

## 1. The two refusals, from the tools

    gverify.py --report : 13 pass every check offered, 215 fail at least one, 16 refused (page count)
                          google 244 of 244, libreoffice 244 of 244 - measured on the tree engine
    pending.py          : 238 pending, 22 blocked on a Google page-count measurement

`benchmarks/gverify-lo` holds 7 `page_count_refused` of 244. So **Google 16, LibreOffice 7**, and
the class is open on both renderers.

## 2. ARM 1 - the height the page is judged against (fitreserve). REFUTED.

The 10 Dec measurement on `76_devanagari_table` said the model believes 931 twips of slack where
Google needs ~16500-16836: the page is judged against a height that under-counts. The lever for
that is `p2w.fitreserve` (default 96 twips), which is what a page must be over by before
`shaveToFit()` takes the residue out of its largest gaps.

Measured on the bytes first, the whole corpus, one conversion per arm:

    fitreserve=700 : 64 of 244 documents change at word/document.xml, 180 byte-identical
    fitreserve=1200: the same 16 refusals change again (a bigger reserve, not a different set)

Then through Drive, `gpage.py` (unique name per arm, deletes its own copies), on the 9 Google-refused
documents whose bytes change at 700:

| document | source | HEAD | fitreserve=700 |
|---|--:|--:|--:|
| 041122-Account_Opening_Form | 9 | 12 | **14** |
| Account_Opening_Form_Fillable_filled | 9 | 12 | **14** |
| 300_prescription_rx | 1 | 2 | 2 |
| 330_cad_drawing_sheet | 1 | 2 | 2 |
| 363_warranty_card | 1 | 2 | 2 |
| 59_landscape_mixed_portrait | 2 | 3 | 3 |
| newsletter-3col-header-footer | 1 | 2 | 2 |
| newspaper-2col-fullwidth-headline | 1 | 2 | 2 |
| price-list-right-aligned-amounts | 1 | 2 | 2 |

**0 of 9 cleared, 2 made worse (12 -> 14).** LibreOffice on the 64 changed documents went from 5
refusals to 4 with no new refusal - the reserve is safe on the secondary renderer and useless on the
primary one. A page that must give up 604 twips of its gaps to answer a defect of 700-930 twips
cannot answer it, and on the two multi-sheet documents the shave moves content off sheet 1 and
Google answers with two more sheets.

## 3. ARM 2 - a foot band of more than one line, moved whole. LO CLEARS, GOOGLE DOES NOT.

`newsletter-3col-header-footer` is 1 source page and 2 in Google. What the surplus sheet carries,
measured on the exported Google PDF: **the running foot alone** - 4 lines, `Meridian Textiles Ltd. ·
Plot 14, GIDC Phase II, Vatva, Ahmedabad – 382445`, `Circulation: 4,120 employees ...`, `www...`,
`Page 1 of 1`. Page 1's body ends at 830 pt of 842. The pitch is NOT the defect here: median
baseline delta 12.00 pt in the source and 11.90 pt in the Google render, 104 line pairs each.

The foot is a **body** paragraph pair - `w:before="796"` on the first line, `w:before="0"` on the
second - and `footPart()` moves a foot line into a real section footer only when the LAST paragraph
with text carries the gap. On a two-line band the last paragraph is the second line, its gap is 0,
and the transform declined (`FOOTPART-DECLINE before=0 floor=673`). So both lines stayed in the body
and the band's own 796-twip gap put it past the paper.

Built: walk back over the paragraphs that carry no gap, take the first that does, move the whole
band, and judge the body's box (the spacing above the band) rather than the band's own box against
the footer's top. Result on the same document:

    LibreOffice : 2 pages -> 1  (the refusal clears)
    Google      : 2 pages -> 2  (the refusal does NOT clear)

and the reason is in the Google export: page 1 now ends at 814 pt with the foot at the bottom, and
**the KPI table's tail - `₹412 cr`, `14.2%`, `−11 days`, `₹214 cr`, `+12 % YoY` - has moved to
sheet 2**. A real footer costs the body its own height, so the space the band gave up is taken from
the table, which is the element that overflows. The document is not better: it is the same two
sheets with the body split instead of the foot.

Full corpus with the change: 71 of 244 change at `word/document.xml`, LibreOffice refusals on those
71 go 5 -> 3 (newsletter 2 -> 1, and no document that passed becomes refused), Google 0 of 9
cleared. Reverted. `regress.py --check` PASS on the tree.

## 4. What the next run should do with this

1. Do not spend an attempt on `fitreserve` for this class. It is measured: 0 of 9, two documents
   worse, at 700 and again at 1200.
2. `newsletter-3col-header-footer`'s payer is the **table**, not the foot. The band can be moved and
   LibreOffice is happy, but Google then breaks the table, so the arm that can close it must make
   the table's rows fit inside the body area a real footer leaves - `cellGrow` on this page is 587
   twips and the table is the page's content.
3. The same is true of `76_devanagari_table` (10 Dec) from the other side: there the footer gap was
   inert and the last BODY gap was the payer. Two documents, two payers, one class - the split the
   pending row already warns about is now measured on a third document.

## What is NOT claimed

No document became clean, and neither refusal count moved: **Google 16 -> 16, LibreOffice 7 -> 7**.
Two attempts were recorded on `page-count:newsletter-3col-header-footer`, both `reverted`.
