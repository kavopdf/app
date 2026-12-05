# Tiling at 150 recovers the footer but JOINS MORE WORDS - it is a trade, not a fix

The previous finding said tiling at 150 DPI is the fix. Measured on the one document that got worse,
it is not a clean win, and this records why before anything is changed.

## scan-tilted-08, word-level diff

    120 dpi full page     62 distinct words of 4+ letters
    150 dpi x 3 strips    34 distinct words of 4+ letters

In 120 but NOT in 150-strip (51 words):

    Agencies, Bharat, Book, Dealers, Depot, Floor, Laxmi, Road, School, Shop, Stationery

In 150-strip but NOT in 120 (23 tokens):

    Allsuppliesmadetothemcarryourstandard, AuthorisedSignatory, BookDepot,
    Dealersarerequestedto, ForBharatAgencies, LaxmiRoad, SchoolSupplies,
    ShopNo, Thiscertificateisvalidupto, WholesaleStationery, andisissued

## What that means

The words are not lost - they are MERGED. `Book` and `Depot` become `BookDepot`. `Laxmi` and `Road`
become `LaxmiRoad`. The content is there; the separation is gone.

So the two settings fail in opposite directions:

    120 dpi full page    words separated correctly, but the FOOTER IS LOST
    150 dpi x 3 strips   footer recovered, but words inside a line are MERGED

Neither is acceptable on its own. 120 loses content; 150-strip loses position.

## Why the merge happens

At 150 DPI the strip is 1.25x wider in pixels than the full page at 120, and rapidocr's line detector
appears to return one box covering several words instead of one box per word - so the text arrives as
a single string with no separator to insert.

That is a property of how the boxes come back, not of the characters. It is fixable the same way the
first finding proposed: use the box width and the character count to insert separators where the page
had them.

## The honest conclusion

    the footer loss IS the DPI (measured: 120 -> 0/4, 150 -> 3/4, 150-strip -> 4/4)
    raising the DPI IS what recovers it
    but raising it ALSO merges words on documents with tight leading

So the change is not "tile and raise DPI". It is "tile, raise DPI, AND split merged words from the box
geometry" - all three together, or the tool trades one defect for another.

## What to do before changing anything

    1. measure all 8 documents on word-count and footer-recovery at 120 full vs 150-strip
    2. look at the merged-word rate for each, not the character count
    3. only then decide, and expect to need the box-based word splitter in the same change

## Status

Nothing changed. This corrects the previous finding, which over-claimed. The measurement that matters
is words-separated and footer-present TOGETHER, and no current setting achieves both.
