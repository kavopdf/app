# MANUAL SIDE-BY-SIDE AUDIT - 5 documents - what the checks call clean is not clean

Picked 5 maximally different documents, converted on the latest engine, compared by hand.
The point of this file is the last section: THREE OF FIVE PASS THE CHECKS AND ARE BROKEN.

## The five

| document | check verdict | what I actually saw |
|---|---|---|
| 360_restaurant_menu | PASS 6/12 (t02 abstained, 11.6%) | 2 columns welded onto one 158-char line |
| 77_arabic_rtl_document | PASS 9/12 | invoice id split across 3 lines |
| eq-matrix-05 | FAIL 8/12 (t01 94.6) | 6 words absent, matrix entries split |
| journal-2col-with-footnotes | PASS 9/12 | 2 columns INTERLEAVED line by line |
| 041122-Account_Opening_Form | FAIL 10/12 (t06 47477 vs 127) | 128 words wrong, max line 1858 chars |

## PROBLEM 1 - two-column pages are welded onto ONE line

`360_restaurant_menu`: the PDF draws STARTERS at x=40..290 and MAINS at x=317..600 - two columns,
side by side. The .txt writes them on one line:

    Paneer Tikka ........................................ 320 Dal Makhani ............ 290

That line is 158 characters. The page is about 100 columns wide. Reading order is destroyed: a
left-column dish and its price, then a right-column dish and its price, on the same line.

`journal-2col-with-footnotes`: a DIFFERENT and worse fault - the two columns are INTERLEAVED,
not welded. Measured on the file: line 5 has indent 9 (left column), line 6 indent 57 (right
column), line 7 indent 9, line 8 indent 57, alternating to the end. Neither column can be read:
you get one line of the left column, then one line of the right column, then the next line of the
left. 72 lines, longest 187 characters. The PDF draws 536 words in the left column and 168 in the
right; the .txt alternates between them.

The checks do not see it. `360_restaurant_menu` PASSES on 6 applicable checks; `journal` PASSES
on 9. `t02` abstains on the first (coverage 11.6 %), which is at least honest, but `journal` is
judged and passes.

## PROBLEM 2 - the page width is not respected at all

`041122-Account_Opening_Form` has a line of **1,858 characters**. A .txt line is supposed to be
a page line; this is nineteen page-widths on one line. No check charges it.

## PROBLEM 3 - an identifier split across three lines

`77_arabic_rtl_document` line 2 reads `رقم الفاتورة:  2025 0884`, line 3 is a bare `/`, line 4 is
`ME/INV/`. The invoice number `ME/INV/2025 0884` is one token in the PDF and three fragments in
the file, out of order. Nothing is missing - the check passes 9/12 - but a reader cannot recover
the identifier without reassembling it by hand.

## PROBLEM 4 - math matrix entries split and six absent

`eq-matrix-05`: absent are `a11a22`, `−a12a21.`, `\uf8fb,`, `−2`, `−a12`, `−a21`. The bracket and
its contents are separated: a line holds `[      ]` and the next holds `a11` alone. `t01` catches
this one at 94.6, so this is the one class the suite does charge.

## PROBLEM 5 - ligature characters are wrong, not missing

`041122-Account_Opening_Form`: 128 words carry `ģ`, `Ħ`, `Ĥ` where the page draws `ff`, `fi`,
`ffl` - `Staģ`, `oĦce`, `QualiĤcation:`. The font's `/ToUnicode` maps those CIDs to U+FFFD or to
nothing, so the writer emits the CID number as a character. `t06_encoding` charges it (47477 vs
127), so this class is also caught - but the text is still wrong.

## PROBLEM 6 - 212 blank lines in one document

`041122-Account_Opening_Form`: 609 non-blank lines, 212 blank - 26 % of the file is whitespace.
The blank-line fix landed (0f1abfc) and took 7,610 blank lines out of the corpus, so this is
either a different mechanism or one the fix does not reach.

## THE POINT OF THIS AUDIT

Three of five PASS. Both of the two that fail are caught by a check that already exists
(`t01`, `t06`). Neither of the two welded-column documents is caught by anything, and the
1,858-character line is caught by nothing.

So "219 of 244 clean" is not a statement about the .txt files being right. It is a statement
about twelve checks, none of which asks whether the line you are reading fits the page.

## WHAT TO FIX, IN ORDER

1. A line must not exceed the page's own width. `041122` at 1,858 characters is the extreme, but
   `360` at 158 and `journal` at 187 are the same fault, and they are common.
2. Two columns must not be welded. The page drew two gutters; the .txt should show two blocks.
   This is the one that makes three of five "clean" documents wrong.
3. An identifier split across lines must be joined - `ME/INV/2025 0884` is one token.
4. Blank lines: 212 in one document after a fix that claimed to remove them.
