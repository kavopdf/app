# THE ANCHORED SHAPES ARE ONE PAGE OF THE THREE, AND THE COALESCING THAT LOOKED LIKE A FIX WAS DELETING 31 ELLIPSES

Written 18 Dec 2026 by the relay run that claimed the fixer slot at 09:13 IST (attempt 150).
Every number below is copied from a tool, or from a PDF this run rendered through Google with the
documented three-call route (`upload` -> `GOOGLEDRIVE_CREATE_FILE` as
`application/vnd.google-apps.document` -> `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`). Nothing in
`app/` was kept and nothing was committed to the engine.

## 0. The pipeline was blind when this run started, and that was the first thing fixed

    python3 tools/p2w-bench/gverify.py --report | head -4      (09:15)

    5 verified | 0 pass every check offered | 5 fail at least one | 0 refused (page count)
    NOT BUILT HERE: 239 of 244 verdict(s) carry a word/document.xml hash whose .docx is not on this pod

The 09:07 watchdog wrote "measure-google is blind from here and stays blind ... there is no JVM to
build it with" and left it there. That is false, and it is false with two commands:

    bash tools/p2w-bench/corpus-fetch.sh     # 244 PDFs in 6 s, 0 missing, from the repo's own release
    bash tools/p2w-bench/jdk-fetch.sh        # JDK 17 from api.adoptium.net in 4 s
    bash tools/p2w-bench/pod-prep.sh         # libs from repo1.maven.org, stubs, engine, corpus

All three hosts are reachable from this pod (adoptium 200, repo1.maven.org 200, github release assets
download). The same four minutes put the whole corpus on disk and compiled the engine.

    python3 tools/p2w-bench/gverify.py --report | head -4      (09:24, after the build)

    244 verified | 13 pass every check offered | 227 fail at least one | 4 refused (page count)
    current against the engine in the tree (d68eac4fcd2fedff): google 244 of 244, libreoffice 244 of 244
    refused (page count), both gates: google 4 of 244, libreoffice 0 of 244

**The measurement is current on both legs for the first time since 07 Dec.** Every number the earlier
runs of today reported was measured over 5 rows and printed as if over 244.

## 1. What is left in Stage A, and what each surplus page actually is

    Google refused: 041122-Account_Opening_Form            renders 12, source 9
    Google refused: Account_Opening_Form_Fillable_filled   renders 12, source 9
    Google refused: Prakashan_Print_Fidelity_Handbook      renders 12, source 10
    Google refused: eq-matrix-05                           renders  2, source 1

`041122` was taken apart by measurement, one variable at a time, on the same source and the same
engine. The .docx was edited directly (so the renderer is the only variable), uploaded through the
documented route, exported, and its pages counted with PyMuPDF:

    variant (041122, source 9 pages)                              Google pages
    HEAD                                                              12
    every anchored shape stripped (2653 -> 0)                         11
    all 2463 vector shapes coalesced per paragraph per fill (-> 27)   11
    page-break carriers -> w:pageBreakBefore, all 8 breaks kept        12
    coalesced (27) + w:pageBreakBefore                                10   <- and 31 ellipses gone
    coalesced the way the engine was built (-> 60, ellipses kept)      12
    LibreOffice, HEAD / coalesced / w:pageBreakBefore                  9 / 9 / 9

Three things follow.

1. **The anchored shapes are worth exactly one page of the three.** Removing every anchor - the text
   boxes, the picture and all 2463 vector paths - still renders 11 pages for a 9-page source.
2. **The other two pages are text layout**, not anchors: the render leaves page 10 completely empty
   (0 words, 11 pt of ink) and pages 3, 5 and 6 end at 396, 266 and 216 pt of an 842 pt sheet. A
   document whose flow stops a third of the way down a page and then starts a new one is not a
   hairline overrun and no reserve, gap or shave arm can reach it.
3. **`w:pageBreakBefore` is not free either.** Moving the writer's break carrier onto the next
   paragraph leaves this document at 12 pages. It is a real construct - every renderer honours it -
   and it buys nothing here, so it was not landed on a 217-document changed set with no measured gain.

## 2. The arm that looked like a two-page fix was deleting painted content

Grouping the 2463 vector shapes by fill colour and emitting one page-sized `wps:wsp` per group
measured 12 -> 11 pages, and combined with the break rewrite, 10. It was refuted by its own bytes:

    041122, HEAD          prstGeom 251   prst="ellipse"  31   custGeom 2402
    041122, "coalesced"   prstGeom 190   prst="ellipse"   0   custGeom   27

A `prstGeom` shape (`prst="ellipse"`, `prst="rect"`) carries its geometry in an attribute and has no
`<a:path>` to move into the merged shape, so it was dropped from the output instead of carried. The
31 ellipses on this form are the radio buttons and the round bullets. **The pages came back because
31 painted shapes went away.** A page-count fix that deletes the artwork is not a fix; it is the
page-count number moving for the reason the number exists to catch.

The engine-side implementation built for this run had the same defect (the emitted `.docx` has
`prst="ellipse" 0`) and still rendered 12 pages, so it was **reverted, not repaired**. Anyone who
builds this arm again must merge `prstGeom` shapes as `custGeom` paths - a rect is four points, an
ellipse is four bezier segments - and must prove the painted set is unchanged before reading a page
count off it.

## 3. The instrument check, again

`GOOGLEDRIVE_UPLOAD_FROM_URL` with `mime_type=application/vnd.google-apps.document` is the route
`gcheck.py` uses and it is **not** the route that reproduces the store: on these same bytes the
documented `upload` -> `CREATE_FILE` route returns 12 / 12 / 12 for the three forms, which is what
`benchmarks/gverify/` holds. Any arm measured with `UPLOAD_FROM_URL` is measured with a different
converter. This run used the documented route for all 11 renders.

## 4. What the next run should do

1. `041122` / `Fillable` are a **text-layout** defect with one page of anchor flow on top: start from
   the empty page 10 and the three pages that end a third of the way down, not from the shapes.
2. `Prakashan` (12 for 10) is untouched by both arms and its twelfth sheet carries no words; it is a
   separate mechanism and the trailing carrier is still the first thing to look at.
3. `eq-matrix-05` (2 for 1) is still the only refusal with a proven clearing arm: `-Dp2w.lineRule=auto`
   renders it at 1 page in Google and 1 in LibreOffice (17 Dec, replicated). Landing it is a
   full-corpus Google measurement - about 2-3 h of Drive calls - and it is the cheapest remaining
   refusal on the board.
4. Do not report a page-count arm's result without the painted-shape census beside it. Two of this
   run's three arms moved the number by removing content.

## 5. Cost of each measurement, so the next run can budget

    corpus fetch (244 PDFs, repo release)            6 s
    JDK 17 (adoptium)                                4 s
    pod-prep (libs, stubs, engine, 244 conversions)  2 min 21 s
    one Google render (upload + create + export)     20-30 s
    one document converted + merged                  ~11 s
    full-corpus Google measurement                   2-3 h (the bar for any construct change)

## 6. Correction to section 1, and the census the next run should start from

The break carrier is written in **two** places, and only one of them is live on HEAD:

    :2357-2364   the page loop's "else" branch - ONE CARRIER PER SOURCE PAGE BOUNDARY   <- live
    :1815-1831   breakPage(), called only from flowRow :6034 and flowFromBox :7051,
                 both inside `if (fit == null)`, and fitPage returns null only at :1797
                 under BREAK_WHEN_UNFITTABLE, which is false at :552                <- DEAD CODE

So `041122`'s eight carriers are the page loop's, one per boundary, and `breakPage()` never ran on
it. The arm in section 1 was still applied to the right bytes (the pass keys on the carrier's exact
XML, whichever branch wrote it), but the next run should know that the budget guard is not the
producer and `-Dp2w.breakwhenunfittable` is not a lever here.

`tools/p2w-bench/pgcensus.py` was written this run for exactly this question - a per-page census of
the emitted `word/document.xml`, charging each block the way a renderer that ignores
`w:line="1" exact` would:

    python3 tools/p2w-bench/pgcensus.py 041122-Account_Opening_Form.docx --pages
    python3 tools/p2w-bench/pgcensus.py 041122-Account_Opening_Form.docx --empty
    python3 tools/p2w-bench/pgcensus.py 041122-Account_Opening_Form.docx --page 10

Its first run on this document says something no earlier finding records: **the writer's own declared
flow per page is 2 to 6 times the sheet.**

    pg  blocks  words  declared_pt   (sheet is 842)
     1      89   3395      3778.8
     2      60   3661      1365.3
     3      15   5440       876.5
     7       4   6281      2645.2
     8       6   3094      5247.9
     9      21   1922      3149.7

A page that declares 5248 pt of flow on an 842 pt sheet is not over by a hairline and is not paying a
reserve - it is a page whose blocks the writer never charged against a sheet at all. That, and not the
anchors, is where the next run's first hour belongs: `--empty` and `--page N` name the block.
