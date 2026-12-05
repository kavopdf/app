# Scanned .docx - problem log from the user's screenshots

## SCOPE - READ THIS FIRST, IT IS THE MOST IMPORTANT LINE IN THIS FILE

**Every problem in this log happens ONLY when a SCANNED document is converted to .docx - a PDF with no
text layer, where the page is a picture and the text has to come from OCR.**

**When a NORMAL document is converted to .docx - one with a real text layer - everything arrives
correctly: font, colour, size, position, tables, rules, stamps. There is no problem there.**

Do not generalise this log to the whole tool. Do not "fix" the normal .docx path - it is not broken.
The difference is exactly this:

    normal PDF (has a text layer)    PdfToWord reads font, size, colour and position from the PDF itself
                                     -> .docx is correct. Nothing in this log applies.

    scanned PDF (no text layer)      there is nothing to read. The text comes from OCR, which gives words
                                     and boxes but no font, no colour, no signature and no stamp
                                     -> .docx loses all of that. Every problem below is from here.

So the fix belongs on the OCR / scanned path only. If a change to fix these would alter what a normal
document produces, that change is wrong.

The user is sending the .docx and the original PDF, one document at a time. Every problem is recorded
here as it is seen, including small ones. When all have been collected:

    small / immediately fixable   -> fixed here, with the fix measured
    everything else               -> handed to the fixer with this log

## Documents under review

    hand-note-mixed-03
    hand-note-plain-02
    hand-note-ruled-01
    hand-note-stamp-04
    scan-form-clean-05
    scan-form-shadow-06
    scan-receipt-07
    scan-tilted-08
    15_stamp_on_scanned_page

## Problems found so far

### P1 - the OCR text and the page image occupy the same space  [CONFIRMED]

Every scanned .docx contains the recognised text as ordinary paragraphs at the top of the page AND the
full-page raster placed after it. In the render the two overlap: the text runs across the top of the
image and the image's own lettering shows through underneath.

Seen on hand-note-mixed-03: "SUNRISE ENGINEERING WORKS" appears twice, once from the text and once from
the image, on top of each other. The footer line lands in the middle of the page where the text block
ends.

This is the largest defect and it makes every scanned .docx unusable as a document.

### P2 - OCR text is garbage on 4 of 9  [CONFIRMED]

    scan-form-clean-05         55% real words
    scan-form-shadow-06        51%
    scan-receipt-07            44%
    15_stamp_on_scanned_page   50%

scan-receipt-07 reads "pensar skis pray fy 4 1 1902061834" where the receipt says
"Paracetamol 500mg 2 x 42.00".

### P3 - every .docx carries a 7-8 MB page image  [CONFIRMED]

A one-page letter becomes a 7.8 MB .docx because the full-page PNG travels inside it.

### P4 - "Phase Il" on hand-note-mixed-03  [CONFIRMED]

The page says "Phase II"; the OCR reads a capital I as a lowercase l. Every lever tested - both models,
dictionary flags, five DPI levels. 200 dpi gets it right while 300 and 600 do not, so it is a coin flip.

### P5 - signature squiggle becomes junk text  [CONFIRMED]

hand-note-mixed-03 emits two junk lines ("i" and "~") where the hand-drawn signature is. Tesseract reads
the stroke as characters.

## Still to be reviewed

The screenshots for the remaining documents will be added below as they arrive.

## Placeholder for the rest

## DOCUMENT 1 - hand-note-mixed-03  (screenshots received)

Original: a letter on white paper. Heading centred, address line under it, a thin rule, Ref on the left
and Date on the right, three indented body paragraphs, "For Sunrise Engineering Works", a hand-drawn
signature, and a footer line with a double rule above it.

.docx: a block of flat text at the top, then the page image underneath, overlapping.

### P6 - Ref and Date are welded onto one line

Original has them at opposite ends of the page:

    Ref : SEW/PUR/2026/114                                   Date : 02-12-2026

.docx has:

    Ref : SEW/PUR/2026/114 Date : 02-12-2026

The right-aligned Date has lost its position and now sits one space after the Ref.

### P7 - the footer colon became a dash

Original:  `Regd. Office : 7 Shivaji Nagar, Aurangabad | This is a computer generated reference number.`
.docx:     `Regd. Office - 7 Shivaji Nagar, Aurangabad | This is a computer generated reference number.`

A `:` read as a `-`. Small, but it is a character the page does not have.

### P8 - the body text is not indented where the page indents it

The original's three body paragraphs start about 6 characters in from the left margin. The .docx text
block starts flush at the left edge. So the paragraph indent the page draws is not in the text.

### P9 - the thin rule under the address is missing from the text

The page draws a rule between the address line and the Ref/Date line. The .docx text has no rule; only
the image carries it.

### P10 - the double rule above the footer is missing from the text

Same as P9, for the footer's separator.

### P11 - the image is scaled and placed so its content lands on the text

In the .docx the page image is drawn at full width and its heading sits exactly where the text's body
line sits. The image's own "SUNRISE ENGINEERING WORKS", "Plot 14...", "Ref :" and "Date :" all show
through the text block above them.

This is P1 seen from the user's side, and it is the reason the document cannot be read.

### P12 - the image is larger than the original page in the .docx

The .docx render shows the letter's content filling the full width with the signature drawing much
larger than in the PDF. The PDF has generous white margins; the .docx does not reproduce them, because
the text block is laid out independently of the image.

### P13 - "Phase II" appears correct in this render

The .docx text block reads "Plot 14, MIDC Phase II, Aurangabad 431 136" - capital I, capital I. Earlier
I measured "Phase Il" from the raw OCR. So either this render differs from what I measured, or the
screenshot is showing a different generation. Needs re-checking against the sidecar before it is called
fixed or broken. Recording it as OPEN-UNCLEAR rather than claiming either.

### P14 - the "i" and "~" junk lines are present

Between "For Sunrise Engineering Works" and the footer line the .docx has two stray lines, `i` and `~`,
where the hand-drawn signature is. Same as P5.

### P15 - the footer text sits mid-page in the .docx

In the original the footer is at the bottom of the page. In the .docx it lands just below the text block,
part way down, because it is part of the flowing text rather than a footer.

## DOCUMENT 2 - 15_stamp_on_scanned_page  (screenshots received)

This is the one document of the nine that HAS a text layer (21 characters), so OCR skipped it and the
.docx text comes from the PDF itself. That is why it behaves differently from document 1.

Original: an RTC land record on cream paper. Government of Karnataka heading, No./Date line, title,
village/hobli/taluk/district row, survey/extent/land-type row, khatedar block, crop and revenue lines,
remarks, Tahsildar block, and a red "14 JUL 2025 TRUE COPY" stamp at the lower right.

### What is RIGHT here - and it is worth recording

    every line of text is present and in the right order
    "No. RTC/44/2/2024-25" and "Date: 14-07-2025" keep their left/right positions - the defect P6
      from document 1 does NOT happen here
    the four-column row (Village / Hobli / Taluk / District) keeps its columns
    the survey row (Survey No. / Extent / Land type) keeps its columns
    the Tahsildar block stays centred
    the red stamp is present and in the right corner
    no junk lines, no garbage text

So when the text layer exists, the engine lays the page out correctly. The damage in document 1 is on
the OCR path, not the layout engine.

### P16 - the page image is still carried, and the text sits on it

Same as P3 and P1 in kind: the .docx holds the full page raster, and the recognised text is drawn on top
of it. Here it does not visibly collide because the text positions came from the PDF, so text lands where
the image's own lettering is. That is alignment, not absence - the image is still there, and the file is
still 764 KB for one page.

### P17 - the .docx content is rendered slightly larger than the original

Comparing the two screenshots at the same width, the .docx text and the stamp both sit a little larger
and a little higher than in the PDF. The PDF has more white space at the top before the heading.

### P18 - the stamp's rendering differs

In the PDF the stamp is a clean red outline with dark red lettering. In the .docx it looks slightly
thicker and the box edges are a touch heavier. Small, but it is a visible difference on a document whose
stamp is the legal mark.

### P19 - this document proves the split in the nine

    8 documents  no text layer   -> OCR path      -> text is garbage on 4 of them, and collides on all
    1 document   has text layer  -> PDF path      -> laid out correctly, only the image-on-text and
                                                    small scale differences above

So the two problems are separate: the LAYOUT is sound, the OCR is not.

## DOCUMENT 3 - hand-note-plain-02  (screenshots received)

Original: a handwritten-style letter on white paper. "To" alone on its line, then "The Manager," then
"Sagar Traders, Nashik". "Sub : Request for extension of credit period". Two body paragraphs. "Yours
faithfully," then a signature drawing, then "Prakash Deshmukh" in small type.

.docx: the same OCR-text-block-then-image structure as document 1, and the same collision.

### P20 - text and image collide, and the collision is severe here

The .docx text block at the top runs into the image's own lettering. "To The Manager, / Sagar Traders,
Nashik" appears twice - once as text, once from the image - and the second "The Manager," shows through
in the middle of the page where the image starts. Same defect as P1 and P11.

### P21 - "To" and "The Manager," are welded onto one line

Original:

    To
    The Manager,
    Sagar Traders, Nashik

.docx:

    To The Manager, Sagar Traders, Nashik

Three lines became one, so the letter's salutation block has lost its shape.

### P22 - three case errors

    original            .docx
    four years          four Years
    our payment         our PAYMENT
    I request you       I request You

Three words are capitalised that the page has in lower case.

### P23 - the space before the colon in "Sub :" is gone

Original: `Sub : Request for extension of credit period`
.docx:    `Sub: Request for extension of credit period`

### P24 - "account." became "account,"

The original's second body paragraph ends "a change in the IFSC code of your account." with a full stop.
The .docx has a comma there.

### P25 - the two body paragraphs are merged into one

The original has a clear break after "payment gone beyond the agreed date." The .docx runs on, so the
paragraph structure the page shows is not in the text.

### P26 - the signature drawing is not in the text

The original has a drawn signature between "Yours faithfully," and "Prakash Deshmukh". The .docx text
goes straight from "Yours faithfully," to the name. Only the image carries the signature.

### P27 - "Yours faithfully," appears twice, overlapping

Once from the text block and once from the image, in the same place, at different sizes.

### P28 - the body is not indented where the page indents it

Same as P8. The original's paragraphs start about 8 characters in; the .docx text is flush left.

### P29 - the font is not the page's font

The original is a handwritten-style face. The .docx text is a plain upright face. On a letter this is
visible immediately.

### P30 - the .docx text is larger than the original's

The text block fills more of the page width than the letter's own writing does.

## DOCUMENT 4 - hand-note-ruled-01  (screenshots received)

Original: handwritten on ruled paper with a red margin rule. "Dear Sir," then three paragraphs, ending
"Thanking you," on its own line.

### The OCR text itself is CORRECT here

Worth recording, because it is the first scan where the words are right:

    24 November                     correct
    short by eleven bags            correct
    two hundred bags                correct
    one hundred eighty nine         correct
    the gate by our watchman        correct
    before Friday                   correct
    the slab work is held up        correct

No garbage, no case errors, no punctuation errors in the words themselves. So the OCR engine can read
this handwriting; the damage on this document is layout only.

### P31 - text and image collide

"Dear Sir," appears twice, once from the text block and once from the image, on top of each other. The
line "Please inform the accounts office also so" overlaps the image's own copy of it. Same as P1, P11,
P20.

### P32 - "Thanking you," is welded onto the previous line

Original:

    that the bill can be corrected.
    Thanking you,

.docx:

    that the bill can be corrected. Thanking you,

The closing has lost its own line.

### P33 - the three paragraphs are merged into one run

The original has a clear break after "the gate by our watchman." and another before "Kindly check with".
The .docx runs them together, so the letter's structure is gone from the text.

### P34 - the ruled lines are not in the text

The original is on ruled paper - every line sits on a printed rule, and there is a red margin rule down
the left. The .docx text has none of them; only the image carries them.

### P35 - the body is not indented where the page indents it

The original starts each line after the red margin rule. The .docx text is flush left. Same as P8, P28.

### P36 - the font is not the page's font

Handwritten-style in the original, plain upright in the .docx. Same as P29.

### P37 - the .docx text is larger than the original's

The text block fills more width than the handwriting does.

## DOCUMENT 5 - hand-note-stamp-04  (screenshots received)

Original: a cash receipt on plain paper. Seven lines of text, "For Ganesh Provision Stores", a drawn
signature, and a red circular PAID stamp reading "GANESH PROVISION STORES / PAID / 25 NOV 2026 /
NASHIK ROAD".

### P38 - CONTENT LOSS: the first two and a half lines are MISSING from the text

This is the worst defect found so far on any document, because it loses the two facts that matter.

Original, first three lines:

    Received from Shri Anil Kulkarni the sum of
    Rupees Twenty Five Thousand only in cash
    towards the balance of the shop deposit.

.docx text block, which begins:

    towards the balance of the shop deposit. The original receipt book is not with me today, so this
    note is given as proof. Kindly adjust this amount in the ledger for the month of November.
    For Ganesh Provision Stores

**"Received from Shri Anil Kulkarni the sum of" and "Rupees Twenty Five Thousand only in cash" are not
in the .docx at all.** The payer and the amount - the only two facts a receipt exists to record - are
gone. Only the image carries them.

The user's own rule: "pdf ka ek ek cheez docs me jana chahiye kuch bachna nahi chahiye". This breaks it.

### P39 - "dd" and "EET" junk lines

Where the drawn signature is, the .docx emits two junk lines, `dd` and `EET`. Same class as P5 and P14.

### P40 - the red PAID stamp is not in the text

"PAID", "25 NOV 2026", "GANESH PROVISION STORES" and "NASHIK ROAD" are all inside the stamp. None of
them appear in the .docx text. Only the image has the stamp.

For a receipt, the PAID mark and the date are the legal content.

### P41 - text and image collide

The text block overlaps the image's own lettering again - "towards the balance of the shop deposit."
shows twice.

### P42 - the paragraph structure is one run

The original's seven lines form two paragraphs. The .docx has one block.

### P43 - font, indent and size

Same as P29/P35/P37: handwritten face replaced by a plain one, no indent, text larger than the page's.

## DOCUMENT 6 - scan-form-clean-05  (screenshots received)

Original: a goods receipt form. Title, a rule, a 6-row x 4-column bordered table, a "Condition on
arrival" row with four checkboxes (two ticked), a Remarks line, a bordered "Action taken by stores" box,
two signature blocks, and a copy-distribution footer.

### P44 - THE TABLE IS GONE

This is the largest structural loss on any document so far. The original's 6 x 4 bordered table becomes
six flat text lines with the label and value run together:

    Item code MS-4410 Qty received 240
    Batch no. B-2026-19 Qty rejected 06
    Date of receipt 28/11/2026 Accepted qty 234
    Store location Rack C - 12 Inspector S. More
    Vehicle no. MH 20 AB 7111 Time in 10:40
    Purchase order PO/26/0911 Invoice no. INV-2288 Condition on arrival : | sealed Torn packing Wet

No cells, no borders, no columns. On a form, the table IS the document.

### P45 - "Form No. GR-07" is missing entirely

The original has it at the right of the title. It is not in the .docx text at all.

### P46 - the four checkboxes are lost, and with them the two answers

Original: `[x] Sealed   [ ] Torn packing   [ ] Wet   [x] Short qty`

.docx: `| sealed Torn packing Wet` - no checkbox characters, "Sealed" lost its capital, and
"Short qty" is not on this line at all.

Two ticked boxes are two recorded facts. Both are gone from the text.

### P47 - "Short qty" is moved to the bottom of the document

In the .docx text it appears at the very end, after "Verified by (Store)". In the original it is part of
the "Condition on arrival" row. A value has moved to a different part of the page.

### P48 - "ANNAPURNA POLYMERS PVT. LTD." is split over two lines

.docx:

    ANNAPURNA POLYMERS PVT.
    LTD.

Original has it on one line.

### P49 - "Remarks :" is separated from its value

.docx puts "Remarks :" on its own line and the value on the next. The original has them side by side.

### P50 - the rule under the GSTIN line is lost from the text

Original draws a rule there. Same as P9.

### P51 - the "Action taken by stores" box border is lost from the text

Original has a bordered box. The .docx has only the words.

### P52 - "Received by" and "Verified by (Store)" are no longer on one baseline

In the original they sit under their two signatures, level with each other. In the .docx "Received by"
comes before the copy-distribution line and "Verified by (Store)" after it, so the two labels have been
pulled apart.

### P53 - the text-image collision is the worst on this document

The text block is printed over the image's own table, so values appear twice and cross each other -
"HS-4410" over "MS-4410", the title twice, "Qty received 240" over the table's own "Qty received / 240".
The page is unreadable where they overlap.

### P54 - both signature drawings are only in the image

Same as P26.

## DOCUMENT 7 - scan-form-shadow-06  (screenshots received)

Original: the same goods receipt form as document 6, on a slightly shadowed page. Title, rule, 6x4
bordered table, four checkboxes (two ticked), Remarks, bordered Action box, two signatures, footer.

### P55 - THE IMAGE IS BROKEN IN THE .docx

**This is a new and critical defect.** Where the page image should be, the .docx shows a warning
triangle icon. The image did not load. So this document has neither a readable image nor readable text.

Every other scanned .docx at least carried the picture, which is why the original was still legible
through the collision. Here there is nothing to fall back on.

### P56 - "ANNAPURNA" lost its first letter

Original: `ANNAPURNA POLYMERS PVT. LTD.`
.docx:    `NAPPURNA POLYMERS PVT. LTD.`

The leading A is gone.

### P57 - the GSTIN is corrupted

Original: `24AAACA1234B1Z6`
.docx:    `24AAACA1234B126`

The `Z` became a `2`. A GSTIN is a legal identifier; one wrong character makes it invalid.

### P58 - the OCR text is garbage across the whole document

    original                          .docx
    Qty received                      Oty; received
    Qty rejected 06                   Qty rejected 06      (ok)
    Accepted qty                      Accepted gry
    MH 20 AB 7111                     HH 20 AB 141
    Time in 10:40                     imein 10:40
    PO/26/0911                        PO/26/0%1%
    Invoice no. INV-2288              invoice tio, INV-2288
    [x] Sealed [ ] Torn packing [ ] Wet   Seed [[] omens we
    Six pieces bent at the edge       my pieces bent at the edge
    (nothing)                         3 Tekapo

"Oty", "gry", "imein", "0%1%", "tio", "Seed [[] omens we", "3 Tekapo" - most of this is not English.

### P59 - the table is one long run

Same as P44, and worse: the whole 6x4 table plus the Condition row plus the Remarks value are in a
single paragraph.

### P60 - "White copy : Stores" is missing

The footer's first item is gone. Only "Accounts | Pink copy : Supplier" survived.

### P61 - the checkboxes and their two ticks are gone

Same as P46.

### P62 - this document is unreadable in both directions

The text is garbage and the image is broken. There is nothing on the page a reader can use.

## DOCUMENT 8 - scan-receipt-07  (screenshots received)

Original: a printed medical receipt. SHREE SAI MEDICAL, Near Bus Stand Kalyan (W), Tel 0251-2203145,
Bill No 4471, Date 30/11/2026 19:42, four item lines with quantities and rates, Sub Total 411.50,
GST 12% 49.38, Round Off 0.12, TOTAL Rs 461.00, Paid by UPI, Txn 4122 8890 1173, two footer lines.

### P63 - the OCR text is 100% garbage. Not one usable word.

.docx text block:

    EeA——————————— EE Ca
    ER SEL
    RR ean pensar skis pray fy 4 1 1902061834 Bem CC ite
    1 ISA EE pI ALTA Nt. 2 do, SoA a ——— ATA ew seo ll os TCS IS SAE AEDST ENA AI SHAR IE
    pecans hse SEN hie
    ES SAE —— -
    —— EPR Sas
    a OR EE eo ASE RTO PRS + ne Sn FA AE LA BRS
    ES,
    EE mar
    A AT CN AR 5 NSAI
    SR ATO SARI
    ——— Jui TS
    sty nyc fy fp
    a nor Hc AACS ESE NST AA

### P64 - ZERO content survived

Checked every fact the receipt carries, against the .docx text:

    SHREE SAI MEDICAL        not present
    Bill No : 4471           not present
    Date : 30/11/2026        not present
    Paracetamol 500mg        not present
    Cetirizine 10mg          not present
    ORS Sachet               not present
    Digital Thermo           not present
    Sub Total 411.50         not present
    GST 12% 49.38            not present
    TOTAL Rs 461.00          not present
    Paid by UPI              not present
    Txn 4122 8890 1173       not present

**Not one of the twelve. The document's entire content is missing from the text.**

### P65 - the image is correct, and it is the only thing that makes the file usable

The receipt image is intact in the .docx and legible. So unlike document 7 (broken image), this one can
be read - but only by looking at the picture. The text contributes nothing.

### P66 - the image is offset to the right and smaller than the page

The original's receipt sits centred with wide margins. In the .docx it is pushed to the right of the
page and slightly reduced.

### P67 - the garbage text overlaps the left of the image

The text block runs across the left portion of the receipt image.

### P68 - this corrects my own earlier measurement

I reported scan-receipt-07 as "44% real words" from a token count. Looking at the actual text, that
number was generous: tokens like "pensar", "skis", "pecans", "hse" pass a vowel test but are not words.
The honest figure for this document is zero usable content. Recording my own error.

## DOCUMENT 9 - scan-tilted-08  (screenshots received)

Original: a dealership certificate. BHARAT AGENCIES with a right-aligned address block, a rule,
"Wholesale Stationery & School Supplies", Date, three paragraphs, "For Bharat Agencies" with a drawn
signature, "Authorised Signatory", and a footer with the registration number and GSTIN.

### P69 - the image is TILTED and the text is not, so the collision is diagonal

Every other document had a straight image. This one is rotated a few degrees, so the horizontal text
block cuts across the tilted image at an angle. The two sets of lettering cross each other.

### P70 - "our" became "OuF"

Original: `is our authorised dealer`
.docx:    `is OuF authorised dealer`

### P71 - "Shop No. 4" became "Shop No- 4"

A full stop read as a dash. Same class as P7.

### P72 - the postcode lost its space

Original: `Pune 411 002`
.docx:    `Pune 411002`

### P73 - the registration number and GSTIN are garbage

Original: `Regd. No. MH/RS/2293      GSTIN 27AMCFE1234M1Z4`
.docx:    `Regd. No. PERIL OTN 27ascrBli2MNlZE`

Both legal identifiers are destroyed. This is the same class as P57 (the GSTIN with Z read as 2) and it
matters more than a normal word error, because a wrong registration number is worse than no number.

### P74 - "3" and "ES --" junk lines

Where the drawn signature is. Same as P39.

### P75 - the right-aligned address is welded to the company name

Original puts "BHARAT AGENCIES" on the left and "1st Floor, Ravivar Peth, / Pune 411 002" at the right
edge. The .docx runs them together:

    BHARAT AGENCIES 1st Floor, Ravivar Peth,
    Pune 411002 Wholesale Stationery & School Supplies

Three separate blocks became two lines.

### P76 - the rule under the subtitle is lost from the text

Original draws a rule across the page there. Same as P9, P50.

### P77 - the three paragraphs are merged

Same as P25, P33, P42.

### P78 - the signature drawing is only in the image

Same as P26, P54.

### P79 - the image is reduced and offset

The original fills the page width with generous margins; the .docx image is smaller and pushed right.

## All nine documents reviewed

    hand-note-mixed-03          text good, 10 problems, footer colon and Phase Il
    hand-note-plain-02          text good, 3 case errors, 11 problems
    hand-note-ruled-01          text PERFECT, 7 problems, layout only
    hand-note-stamp-04          CONTENT LOSS - payer and amount missing
    scan-form-clean-05          TABLE DESTROYED, checkboxes lost
    scan-form-shadow-06         GARBAGE TEXT + BROKEN IMAGE
    scan-receipt-07             ZERO usable content
    scan-tilted-08              identifiers garbled, tilted image collides
    15_stamp_on_scanned_page    text layer present, layout correct

### The split, stated plainly

    OCR text GOOD        4 of 9   hand-note-ruled-01, hand-note-plain-02, hand-note-mixed-03,
                                  hand-note-stamp-04 (partial - content loss)
    OCR text PARTIAL     1 of 9   scan-tilted-08 (identifiers garbled, body readable)
    OCR text BAD/EMPTY   3 of 9   scan-form-clean-05, scan-form-shadow-06, scan-receipt-07
    No OCR (text layer)  1 of 9   15_stamp_on_scanned_page

**All three of the bad ones are `scan-*`. All four of the good ones are `hand-note-*`.** That is a clean
split and it is the most useful single fact in this log.

### Problems that appear on EVERY document

    P1/P11/P20/P31/P41/P53/P67/P69   text block and page image occupy the same space
    P3/P16                            the full page raster travels inside the .docx (7-8 MB per page)
    P8/P28/P35/P43                    the body is not indented where the page indents it
    P25/P33/P42/P77                   the paragraphs are merged into one run

### Problems that lose CONTENT, not just layout

    P38   hand-note-stamp-04   payer and amount missing entirely
    P44   scan-form-clean-05   6x4 table destroyed
    P45   scan-form-clean-05   Form No. GR-07 missing
    P46   scan-form-clean-05   four checkboxes and two ticked answers missing
    P55   scan-form-shadow-06  the page image does not render at all
    P57   scan-form-shadow-06  GSTIN 24AAACA1234B1Z6 -> 24AAACA1234B126
    P64   scan-receipt-07      all twelve facts missing
    P73   scan-tilted-08       registration number and GSTIN destroyed

These eight are the ones that make a document unusable rather than merely ugly.



## THE TWO ROOT CAUSES - verified in the .docx XML, and they explain most of the log

The user looked at all nine and named two things common to every one. Both were then checked
directly in `word/document.xml` of a generated .docx. Both are exactly right, and together they explain
most of the 81 problems above.

### P80 - THE PAGE IMAGE IS A BACKGROUND, ANCHORED AT THE PAGE ORIGIN

Measured in hand-note-mixed-03.docx:

    wp:simplePos      x="0" y="0"
    wp:positionH      relativeFrom="page"
    wp:positionV      relativeFrom="page"
    wp:extent         cx="7562088" cy="10689336"
    wp:anchor         behindDoc="1" locked="0" layoutInCell="1" allowOverlap="1"

So the image is not an inline picture. It is a **floating anchor positioned at the top-left corner of the
page, marked `behindDoc="1"`, with `allowOverlap="1"`** - a full-page background. The text is then drawn
on top of it.

That single fact produces the collision on every document (P1, P11, P20, P31, P41, P53, P67, P69), and it
is why the text block and the image's own lettering cross each other.

### P81 - THE TEXT HAS NO MARGINS, NO INDENT AND NO ALIGNMENT

Also measured:

    w:pgMar    top="0" right="0" bottom="0" left="0" header="0" footer="0" gutter="0"
    w:ind      count = 0        (no indentation anywhere in the document)
    w:jc       count = 0        (no alignment anywhere - nothing centred, nothing right-aligned)
    runs       count = 10

With zero margins and zero indentation, every paragraph begins at x = 0. That is the upper-left corner the
user described.

This one fact explains:

    P8, P28, P35, P43      the body is not indented where the page indents it
    P6, P75                the right-aligned Date and the right-aligned address lose their position
    P22                    no centring means the letter's shape is gone
    P25, P33, P42, P77     with nothing to hold the paragraphs apart, they run together

So the two causes are:

    1  the image is a background anchored at page (0,0)
    2  the text is laid out at page (0,0) with no margin, no indent and no alignment

Both put their content at the same corner. Neither knows about the other. That is why they collide.

### What a correct .docx would do, given these two facts

    either   drop the background image and lay the text out to match the page (indent, alignment,
             margins from the PDF), so the .docx is a real document
    or       keep the background image and place each text run at its measured position on top of it,
             so the text sits where the page's own lettering sits instead of in a column at the corner
    not      what happens now - a background at the origin plus an unindented text column at the origin

The engine already knows the positions: the .txt path writes every word at its measured column. The .docx
path is not using them.


## THE THIRD CLASS - things that are not in the .docx AT ALL

The user named these after looking at all nine: font, colour, signature, stamp, and the accurate position
of everything. These are not "in the wrong place" - they are **absent from the text layer**. Measured in
`word/document.xml` of three generated .docx:

    doc                     w:color  w:rFonts  w:u  w:b  w:sz  fonts used  colours used
    hand-note-mixed-03          0        0      0    1     10  []          []
    hand-note-stamp-04          0        0      0    1      5  []          []
    hand-note-ruled-01          0        0      0    1      7  []          []

### P82 - NO FONT IS SPECIFIED ANYWHERE

`w:rFonts` count is **0** in all three. Not one run names a font. So every character renders in the
document's default face, whatever that happens to be - never the face the page uses.

The original documents are handwritten-style, serif and sans in different places. None of it survives.

### P83 - NO COLOUR IS SPECIFIED ANYWHERE

`w:color` count is **0** in all three. So:

    the red PAID stamp on hand-note-stamp-04         not in the text
    the red margin rule on hand-note-ruled-01        not in the text
    any coloured text on any of the nine             not in the text

The page's own colours exist only inside the background image, and the image is what P80 puts behind the
text. So the colour is visible but it is not the document's colour - it is a picture of it.

### P84 - THE SIGNATURE IS NOT IN THE TEXT LAYER

Every hand-drawn signature on every document exists only inside the background image. None is a shape, an
image object or a drawing in its own right, so it cannot be moved, resized, or kept if the background is
removed. Same finding as P26, P54, P78, now confirmed at the XML level.

### P85 - THE STAMP IS NOT IN THE TEXT LAYER

The red PAID stamp on hand-note-stamp-04, the TRUE COPY stamp on 15_stamp_on_scanned_page - neither is an
object in the .docx. They exist only as pixels in the background image. The stamp's text (PAID, 25 NOV
2026) is not text; the stamp's shape is not a shape.

### P86 - ONLY SIZE AND BOLD SURVIVE

`w:sz` is present (10, 5 and 7 runs across the three documents) and `w:b` appears once. So font SIZE is
carried, and nothing else is. That is why the text looks uniform in the renders: one face, one colour,
one weight, varying only in size.

### Why this is a separate class from P1 and P81

    P80/P81   the text IS there, in the wrong place, on top of a background
    P82-P86   the text is there but has LOST its appearance, and the signature, stamp and colour
              are not objects at all - they only exist as pixels in the image

So fixing the collision (P80/P81) would still leave a document with the wrong font, no colour, no
signature object and no stamp object. Both classes have to be fixed for the .docx to be a real document.

### What the engine already has

`PdfToWord` reads fonts, sizes and colours from the PDF - the `.txt` path proves positions are measured.
For a scanned page there is no text layer, so those values have to come from the OCR pass instead: the
Tesseract word boxes give position and size, and a colour sample at each box gives the colour. That is
new work, not existing work.
