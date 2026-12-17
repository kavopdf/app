# 17 Dec — 041122 holds twelve carrier paragraphs, not one, and the model is 3,835 pt short of what Google lays

Second explore agent, 17 Dec fixer slot, Stage A (`00_page_count`). Read-only census of
`041122-Account_Opening_Form`, the document this run's carrier-join probe left at 12 sheets.

## The census the writer's own comment assumes away

`flushShapes()` (`DocxWriter.java:5174`) wraps a page's collected shape runs in ONE paragraph, and
the comment at `:3572-3574` says "one line box for the page". The committed document holds **twelve**
carrier paragraphs (pPr = `SHAPE_PARA_PPR`, `:5147-5153`), and they are not one per page:

| page | carriers | body children / anchors |
|--|--|--|
| 1 | 1 | #89 / 1 (picture) |
| 2, 5, 6, 8 | 0 | — |
| 3 | 2 | #161 / 29, #164 / 95 |
| 4 | 2 | #200 / 1, #214 / 2 |
| 7 | 1 | #403 / 26 |
| 9 | **6** | #412/4, #415/8, #418/13, #423/8, #426/14, #429/15 |

There are **two write sites per pass** (`:3593` the flush, `:3590-3591` orphan runs) plus one per
non-column text box (`:3519`), so a page can carry several. Why page 9 gets six is **not stated** in
the code; the docPr ids are contiguous (1973–2034), one flush each.

Twelve carrier paragraphs at Google's ~0.83 pt each is ~10 pt — **that is not the three sheets**, and
it is consistent with this run's probe: joining the trailing one moved `041122` 12 -> 12.

## What the file holds, and where the height could be

| construct | count in this document | why Google can bill it and LibreOffice does not |
|:--|--:|:--|
| anchored objects (`wp:anchor`) | **2,653** (0 inline) | Google rasterises each; its image census equals whole page segments (665 on p11) |
| anchored text boxes (`w:txbxContent`) | **189** | words leave the text layer: p3 carries 720 words, Google returns 99, LibreOffice 819 |
| table rows with an uncharged cell line box | **88** | `spacingTw` skips cell `w:before`/`w:line` (`:719-722`); all 88 rows carry `trHeight` + `cantSplit` |
| hairline flow paragraphs (`w:line` <= 20 tw) | 21 | Google lays ~2.59 pt each (~54 pt total) |
| post-table separators | 1 | ~4 pt |

The engine's own budget for the page is 138,187 tw; Google laid **214,886 tw** — a deficit of
**76,699 tw (3,835 pt)**, about 4.5 sheets. The two terms big enough to hold it are the 2,653
anchored objects and the 88 rows whose cell line box the writer never charges.

## The measurement that would settle it

1. Strip all 2,653 anchors from the document (text intact), export through Drive: **9 sheets means
   the anchors drive it**, 12 means they do not.
2. Shave one line box per row across the 88 rows — the 15 Dec audit records row growth as
   "not measured", so this is the one number in the file nobody has.

Both are pure `.docx` edits and cost two Drive exports each, which this run measured at ~4 s a
document (`upload` -> `GOOGLEDRIVE_CREATE_FILE` with `mimeType=application/vnd.google-apps.document`
-> export PDF, the last two batched in one `run_program`).

**Note for the next run:** the 15 Dec finding's line references (1468-1470, 9247, 9495, 654-659) are
from clone `9c62b47`, not HEAD — do not cite them as current.
