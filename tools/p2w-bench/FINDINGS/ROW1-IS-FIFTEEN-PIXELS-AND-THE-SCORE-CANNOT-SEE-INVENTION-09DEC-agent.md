# Row 1 is fifteen pixels, and the score cannot see the defect that is actually there

09 Dec 2026 · agent · measured on the engine in the tree (1b676f5e0 / 8b03cf425af2d7f3)

## First, the gate that blocked every run

`--claim-fixer` could not push: `install-gate.sh` installs a pre-push hook, and the hook refused
every push because the corpus table was stamped on engine `ab31fe10cec0a1c0` while the tree's
engine was `8b03cf425af2d7f3` (the floor fix `1b676f5e0` landed at 01:43, the table was last
measured at 01:09). No run could claim a slot, commit a finding or land a patch.

Fixed the only honest way: re-measured the whole corpus on the tree engine and stamped it.

```
gate.py --budget 240        3 slices, 243 of 243 scored, complete
regress.py --check          PASS - nothing got worse, table matches the engine
stamp                       docx ab31fe10cec0a1c0 -> 8b03cf425af2d7f3
commit 9b103c857            pushed
```

## Row 1: `scan-receipt-07`, share5 20.00

The number is 15 pixels. The source page is a photograph of a receipt with **no text layer and
almost no ink**: its darkest pixel is 63 of 255, and exactly 15 pixels fall under the instrument's
`INK` threshold of 68.

```
source ink px        15        (values 63..67, i.e. inside 5 grey levels of the threshold)
our ink px           12 652    (14 paragraphs of OCR text)
invent5              99.91 %
share5               20.00 %   = 3 of those 15 pixels
median_pt            6.96      = the distance from those pixels to the nearest OCR glyph
```

The scan itself is placed correctly: the picture box in our render is `[0, -0.05, 595.45, 841.65]`
on a `595.30 x 841.89` page, at the source's own 2481x3507 pixels with no resampling. At the 15
source-ink pixels our render reads 63..70 against the source's 63..67 - a ±4 grey-level difference
from LibreOffice re-encoding the PNG as JPEG on the way to the PDF, and four of them cross 68.

**So the 20.00 is the LibreOffice proxy's JPEG noise on 15 threshold-straddling pixels, not a
layout defect.** Google's own 41-check record for this document (`benchmarks/gverify/`) fails
`05_chars_extra`, `13_text_colours` and `28_clipped_at_edge` - and no position check.

## What IS wrong on this document, and on all eight scans

`invent5` - the share of our ink with no counterpart in the source - is 51 to 99 percent on every
scanned page in the corpus. The engine typesets the OCR sidecar text as **visible body paragraphs
on top of the scan**:

```
scan-receipt-07       invent5 99.91     hand-note-plain-02   99.87
hand-note-ruled-01            93.39     hand-note-stamp-04   78.47
scan-tilted-08                78.17     scan-form-clean-05   60.98
scan-form-shadow-06           51.47
```

A user opening that .docx sees the receipt with OCR noise printed over it. That is the real defect
in this group, and `share5` - the score everything is ranked by - does not measure it.

## The patch, built and measured corpus-wide, and REFUSED

`PATCHES/SCAN-PASSTHROUGH-09DEC.patch`: on a page that carries one picture covering the sheet, do
not lay the OCR text over it. The picture is the page.

Built the engine, converted the whole corpus (244 documents, 60 s), measured 243 of 243:

| document | share5 before -> after | invent5 before -> after |
|---|---|---|
| scan-receipt-07 | 20.00 -> 20.00 | 99.91 -> **14.29** |
| hand-note-plain-02 | 7.14 -> 7.14 | 99.87 -> **31.43** |
| hand-note-ruled-01 | 13.88 -> 14.23 | 93.39 -> **19.28** |
| scan-form-clean-05 | 1.06 -> 1.39 | 60.98 -> **1.48** |
| scan-form-shadow-06 | 0.84 -> 0.90 | 51.47 -> **2.61** |
| scan-tilted-08 | 0.17 -> 0.23 | 78.17 -> **3.02** |

`regress.py --check` refused it: four documents rise 0.06 to 0.35 pp of share5. Removing invented
ink necessarily un-matches the few source pixels that invented ink happened to cover, so the
change cannot satisfy "no document gets worse" - the 12 652 px of OCR noise removed from
`scan-receipt-07` are not in the score at all, and the 0.35 pp it costs `hand-note-ruled-01` is.

The engine change is reverted; the patch is saved at
`tools/p2w-bench/PATCHES/SCAN-PASSTHROUGH-09DEC.patch` and its measurement is above.

## What the next run needs, in one sentence

The scan group needs a decision the instrument cannot make: either `invent5` becomes a ratcheted
axis (a page may not gain invented ink), or the eight scan documents are allowed a named, bounded
share5 rise in `DEBT-JUSTIFIED.json` - today that file's entries are checked against the debt
ratchet, not against the per-commit regression list that actually refused this patch.
