# 041122-Account_Opening_Form — where the drawings actually go

Read-only analysis. Nothing in the clone was modified. No build, no upload, no render.

## Bytes examined

- `benchmarks/gv-auto/041122-Account_Opening_Form.docx` (committed build, 11 Dec).
  `word/document.xml` sha256 = `6e1e4e72497cb3b7533c711f18be9ff5cbb9ce2afc5e59598cb16661bb9b4e39`.
  The store's record for the 12-page measurement carries `docxml: eb49bacc…`, i.e. **this is not the
  measured build** — the numbers below are structural facts on a build of the same document, and they
  are matched against the 16 Dec census.
- Census used: `benchmarks/gverify/041122-Account_Opening_Form.json` (`extra_pages`) and the
  per-page Google/LibreOffice counts in the brief.

## Structure of the emitted document

| | value |
|---|---|
| `w:p` top level | 583 + 26 `w:tbl` |
| `<wp:anchor>` | **2653** (all `positionV relativeFrom="page"`, all `behindDoc="1"`, all `<wp:wrapNone/>`, all `locked="0"`, **0** `w:anchorLock`) |
| `<wp:inline>` | 0 |
| real pictures (`pic:pic`) | **1** |
| vector shapes (`wps:wsp`) | **2652** |
| `<w:br w:type="page"/>` | 8 (→ 9 source-page segments) |
| paragraphs holding anchors | 20; largest holds **646** |
| `w:txbxContent` (text boxes among the anchors) | 189 |

## The fit, per source-page segment

`seg` = the 9 groups between the 8 hard breaks. `flow words` = text in the flow, `txbx words` = text
inside an anchored text box. Google and LibreOffice columns are the census, in the same order.

| seg | anchors | of which text boxes | flow words | txbx words | Google words / images / drawings | LO words / drawings / images |
|--:|--:|--:|--:|--:|:--|:--|
| 1 | 647 | 0 | 602 | 0 | 681 / **647** / 186 | 602 / 831 / 1 |
| 2 | 559 | 0 | 545 | 0 | 595 / **559** / 43 | 545 / 601 / 1 |
| 3 | 419 | **124** | 97 | **720** | **99** / **419** / 28 | **819** / 322 / 1 |
| 4 | 232 | 3 | 539 | 30 | 577 / **232** / 45 | 569 / 273 / 1 |
| 5 | 55 | 0 | 1808 | 0 | 1812 / **55** / 1 | 1808 / 55 / 1 |
| 6 | 26 | 0 | 1635 | 0 | 1635 / **26** / 1 | 1635 / 26 / 1 |
| 7 | 26 | 0 | 991 | 0 | 483 / 0 / 28 | 993 / 55 / 1 |
| 8 | 9 | 0 | 579 | 0 | 523 / 26 / 8 | 579 / 53 / 1 |
| 9 | 680 | 62 | 125 | 225 | 436 / 9 / 44 (then p10–p12) | 350 / 759 / 1 |

Extra Google sheets: p10 = 143 w / 5 draw / 0 img, p11 = 125 w / 142 draw / **665 img**,
p12 = **0 w / 1 draw / 15 img**.

## What closes

1. **Every sheet's image count is a whole segment's anchor count.** 647, 559, 419, 232, 55, 26 for
   segments 1–6; segment 8's 9 sits on p9; segment 9's 680 = 665 (p11) + 15 (p12).
2. **Segment 7 is the proof that the set moves as a unit.** Its flow (991 words) spilled off p7
   (483 words left there), and its 26 drawings are **not** on p7 (0 images) — they are on p8 (26
   images). A paragraph pushed to the next sheet took its drawings with it.
3. **Page 3 is not broken early.** Google's 99 words = the segment's flow words (97). The other 720
   words are inside the segment's 124 anchored **text boxes**, which Google exports as raster images
   (`verify_google.py:1261-1266`, `:3415-3418`), so they leave the text layer. LibreOffice draws those
   boxes' text as text: 97 + 720 = 817 ≈ its 819. Same page, same content, different medium.
4. **Google's `images` + `drawings` = LibreOffice's `drawings` on every page that stayed put**:
   p1 833 vs 831, p2 602 vs 601, p4 277 vs 273, p5 56 vs 55, p6 27 vs 26. The "images" column is
   Google rasterising the same vector objects, not a pile of pictures.

## Reproduce

    git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
    cd /scratch/work/x && unzip -o -q /scratch/work/CS/benchmarks/gv-auto/041122-Account_Opening_Form.docx -d d041
    # then: split word/document.xml on <w:br w:type="page"/>, and per segment count
    #   .//wp:anchor, .//wps:txbx, and w:t words with/without a drawing ancestor
