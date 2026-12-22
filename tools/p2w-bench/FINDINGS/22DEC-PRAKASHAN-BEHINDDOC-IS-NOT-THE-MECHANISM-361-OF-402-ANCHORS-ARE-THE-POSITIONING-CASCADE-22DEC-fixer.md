# PRAKASHAN — behindDoc is NOT the mechanism, and 361 of 402 anchors are the positioning cascade

Run: fixer, 22 Dec 2026. Row: `open:Prakashan_Print_Fidelity_Handbook` (attempt 2 of 3).
Engine measured: `bd92cc904b0c3beb` (the tree), before and after. Nothing was kept.

## What was measured before anything was changed

Google, this engine, this document, one Drive round trip:

    google   28/47   fail: 04_chars_missing, 05_chars_extra, 10_font_sizes, 17_matched_runs,
                            18_displacement, 25_invisible_text, 26_text_overlap, 32_stroke_lines,
                            37_super_subscript, 38_list_markers, 42_justification_edges,
                            43_within_10pt_x, 44_header_footer, 45_char_accuracy, 47_margins,
                            52_outline, 53_embedded_faces, 59_shape_anchor, 60_text_column_right_edge
    libre     29/47   fail: the same list minus 05_chars_extra-less ones, plus 14_filled_shapes

    our .docx            : 22,534 chars in 1,115 w:t nodes
    Google's export      : 10 pages, 11,693 chars
    LibreOffice render   : 10 pages, 23,430 chars

The 11,693 reproduces the 19 Dec finding exactly (`PRAKASHAN-GOOGLE-DROPS-THE-FLOATING-TEXT-BOXES`).
Both verdicts above are now stored against the tree's engine; the previous stored Google verdict was
measured on `a252139c6eb989ca`, two engines ago.

## The arm: 349 text-bearing text boxes flipped from behindDoc="1" to behindDoc="0"

One character, one site — `DocxWriter.anchorShape` (line 8684), the only emitter of the floating
text box that `anchorBox()` and the `ctx.positioned` path use. Built (8 s), converted (39 s),
measured in both renderers.

| | behindDoc="1" (HEAD) | behindDoc="0" (arm) |
|:--|--:|--:|
| Google export, pages | 10 | **10** |
| Google export, chars | 11,693 | **11,693** |
| LibreOffice render, pages | 10 | 10 |
| LibreOffice render, chars | 23,430 | 23,424 |
| behindDoc="0" drawings in document.xml | 0 | 349 |

**REFUTED.** The export is character-for-character identical. Google does not care whether the
floating shape is behind the text or in front of it — it drops the text of the anchored shape either
way. That closes a family of arms that were still on the table: `behindDoc`, `allowOverlap`,
`layoutInCell`, `relativeFrom="page"` vs `"column"` are all z-order or container questions, and the
measurement says the loss is the construct, not its z-order. (Consistent with the 15 Dec measurement
on 401_trifold, where `behindDoc="0"` also changed the page count by nothing: "behindDoc=\"0\" 2".)

## The attribution — where the 402 anchored boxes actually come from

`-Dp2w.debugAnchorSite=1` (the engine already has it; it prints the caller of `anchorBox`), same
source, same engine:

    DocxWriter.para(DocxWriter.java:5697)        361     <- ctx.positioned, the whole-page cascade
    DocxWriter.pinnedBoxes(DocxWriter.java:6076)  23
    DocxWriter.flowRow(DocxWriter.java:6240)       5
    DocxWriter.flowFromBox(DocxWriter.java:7157)   5
    DocxWriter.flowFromBox(DocxWriter.java:7251)   5
    DocxWriter.flowRow(DocxWriter.java:6163)       2
    DocxWriter.para(DocxWriter.java:5712)          1

**361 of 402 — 90 % of them — are not a gap rule at all.** Line 5697 is the body of
`if (ctx.positioned && !anyRotated)`: once a page's flow has been marked positioned, every remaining
box on that page is anchored one by one. The engine's own counters on this document say the trigger
is small:

    zeroGap=24  zeroGapWorst=128.7  zeroGapAnchored=7

Seven lines trip the zero-gap anchor rule, `PAGE_POSITION_ON_ANCHOR` turns `ctx.positioned` on, and
the other 361 boxes — 12,023 of the document's 22,534 characters — are anchored as a consequence.

So the mechanism for this document is **the cascade, not the cap**: raising `GAP_CAP_TW`, spending
gaps, or touching the wide-gap rule cannot move a single one of the 361, because none of them
consult a gap. Any arm that is framed as "the gap is too wide" is aimed at 7 boxes and 12,023
characters are behind a flag.

## What this rules out, and the next arm

Ruled out, with numbers:

* `behindDoc` / z-order / `allowOverlap` / `layoutInCell` / `relativeFrom` — export identical.
* The wide-gap cap, `GAP_CAP_TW`, `GAP_CAP_SPEND_TW`, `spendGaps` — reach at most 10 of 402 boxes
  on this document.
* "Google rasterises the boxes because they are behind an image" — the 19 Dec experiment already
  removed all 4.41 MB of media with `document.xml` byte-identical, and this run's z-order flip is
  the same statement from the other side.

The next arm, and the probe that decides it: make the cascade local. `PAGE_POSITION_ON_ANCHOR` is
`static final boolean` — the 21-overlap measurement it rests on (policy-2col-spanning-section-heading)
is about a page where the anchored lines and the flow disagree; it is not evidence that a page with
seven anchored lines must give up 361. The discriminating measurement is cheap and needs no Google:
flip it off, convert Prakashan and policy-2col, and read `zeroGapAnchored` / `cenAnchorPos` /
overlap count. If the 361 boxes come back into the flow on Prakashan with no overlap growth on
policy-2col, Google's export character count is the next measurement (prediction: 11,693 -> ~22,000).

A run that takes this row again should start from `PAGE_POSITION_ON_ANCHOR`, not from a gap.

## Appendix — commands

    python3 tools/p2w-bench/gverify.py --stage Prakashan_Print_Fidelity_Handbook
    cp .../stage/Prakashan_Print_Fidelity_Handbook.docx /scratch/output/probe-prak-before.docx
    upload -> GOOGLEDRIVE_CREATE_FILE(mimeType=google-apps.document, parents=[KavoPDF-Verify])
    GOOGLEDRIVE_DOWNLOAD_FILE(fileId, mime_type="application/pdf")   # 10 pages, 11,693 chars
    python3 tools/p2w-bench/gverify.py --collect Prakashan_Print_Fidelity_Handbook <path>
    sed -i '8684s/behindDoc="1"/behindDoc="0"/' app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
    bash tools/p2w-bench/build-engine.sh ; <convert one>
    ... same Drive loop again  -> 10 pages, 11,693 chars   (identical)
    soffice --headless --convert-to pdf front.docx         # 10 pages, 23,424 chars
    java -Dp2w.debugAnchorSite=1 -cp $CP ConvertAll <shard> <out>
    git checkout -- app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
    python3 tools/p2w-bench/regress.py --check             # PASS

## And the arm that finding pointed at: the cascade is what holds Google at 10 pages

`PAGE_POSITION_ON_ANCHOR` is read from a system property, so this needed no build — the same source,
the same engine, one JVM flag (`-Dp2w.pagepos=0`), measured in both renderers:

| build | text boxes in `document.xml` | chars inside drawings | Google export | LibreOffice |
|:--|--:|--:|:--|:--|
| HEAD (`pagepos` default on) | 349 | 12,042 | **10 pages, 11,693 chars** | 10 pages, 23,430 chars |
| `-Dp2w.pagepos=0` | 250 | 8,516 | **19 pages, 15,972 chars** | — |

Turning the cascade off does buy text — 4,279 characters Google can now read — and it costs **nine
extra pages**. The source has 10 pages. That is a page-count refusal, which STAGE A says must stay
at zero on both renderers, so this arm cannot land however many characters it recovers.

**The trade is now measured, and it is the opposite of what the previous paragraph guessed.** The
positioning cascade is not the accident that loses 12,023 characters; it is what keeps Google's import
at the source's page count. A page whose flow has run out of room is placed, and placement is what
Google reproduces as ten pages. Flowing it back out gives Google a document it paginates itself, and
it paginates it into nineteen.

So the row is not closable by any flag. What would close it is a construct that carries the text of a
placed line in a form Google both reads AND keeps at the page's own y — a table cell or a body
paragraph is read but reflows, an anchored box is placed but not read. Nothing measured so far is
both, and that is the honest state of this row: three attempts spent, a mechanism named, and the two
ways out of it measured as dead.
