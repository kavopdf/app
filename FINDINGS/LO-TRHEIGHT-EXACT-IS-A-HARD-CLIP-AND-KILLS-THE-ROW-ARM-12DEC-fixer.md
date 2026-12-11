# `w:trHeight hRule="exact"` is a HARD CLIP in LibreOffice below the natural line height. The row arm is dead.

**12 Dec 2026 · fixer slot 03:54 IST · STAGE A · `[page-count]` · attempt on `page-count:341_shipping_manifest`**

The 02:55 run's brief put the row lever at the top of the queue: Google honours
`w:trHeight hRule="exact"` (`FINDINGS/GOOGLE-IGNORES-W-LINE-IN-A-CELL-BUT-HONOURS-TRHEIGHT-12DEC-fixer.md`),
the engine writes `hRule="atLeast"`, and `341`, `330` and `401` were said to be "waiting on" it. That
finding named its own first requirement: *"LibreOffice's side of the same probe. Google is primary,
but a `trHeight` that is exact in Google and clipping in LibreOffice trades one renderer for the
other."* This run ran that leg. **The arm does not survive it.**

## The numbers this run started on, read from the tools

```
gverify.py --report  : 244 verified | 13 pass every check offered | 208 fail at least one | 23 refused (page count)
                       on the engine in the tree (fd52b32025558764): google 244 of 244, libreoffice 244 of 244
gverify.py --matrix  : LibreOffice 66 of 221 pass every check offered | Google 13 of 221
pending.py           : PENDING (250) - 209 closeable by a patch, 37 blocked on a Google measurement, 26 no verdict
classpick.py         : refused: PENDING FIRST: 56 item(s) you can close
pagecount.py         : Google refused 23, LibreOffice refused 7 (both > 0, so STAGE A)
```

Both refusal counts are above zero, so the only row this run may take is `[page-count]`.

## The probe

One `.docx`, one table, six rows, one cell each, `Ag 1,234.00` at 10 pt, built with python-docx and
patched at `word/document.xml` so every row carries the same `w:trHeight` and `hRule`. Rendered with
LibreOffice 7.4.7.2 (`soffice --headless --convert-to pdf`) and read with PyMuPDF: the row pitch is
the delta between consecutive text baselines.

| variant | `w:trHeight` | `hRule` | asked | laid row pitch in LO | words | descender ink | clipped |
|:--|--:|:--|--:|--:|--:|--:|:--|
| E1 | 240 | exact | 12.00 pt | **12.00** | 12 | 18 | no |
| E2 | 400 | exact | 20.00 pt | **20.00** | 12 | 18 | no |
| E3 | 600 | exact | 30.00 pt | **30.00** | 12 | 18 | no |
| A1 | 240 | atLeast | 12.00 pt | **14.20** (grew to content) | 12 | 18 | no |
| A2 | 131 | atLeast | 6.55 pt | **14.20** (grew to content) | 12 | 18 | no |
| E4 | 131 | exact | 6.55 pt | **6.60** | **24** | **6** | **yes - hard clip** |
| E5 | 200 | exact | 10.00 pt | **10.00** | 12 | 18 | not by this detector |

E4 and E5 were added beyond the requested five because none of E1-E3/A1-A2 declares a height *below*
what its content needs, and that is the only case that matters here.

## What it means, and why it closes the arm

1. **LibreOffice honours `hRule="exact"` as a hard clip, not as a floor.** At 6.55 pt the row's text
   is cut: the text layer splits into 24 tokens instead of 12 (characters separated by the clip) and
   the descender ink falls from 18 to 6 - the comma and the full stop are gone from the page. Under
   `atLeast` at the same 6.55 pt the row grows to 14.20 pt and nothing is lost.
2. **The threshold is the natural line height, not the declared number.** LibreOffice's content floor
   for 10 pt text in this table is 14.20 pt (A1 and A2 both land there). `exact` above the floor is
   honoured to the twip and loses nothing; `exact` far below it clips. **A text-layer word count alone
   is not a sufficient clip detector** - E4's 24 tokens look like a bigger document, not a cut one -
   so any future run measuring this must read the ink, not the words.
3. **The engine writes the rows this arm would need to pin at 6.55 pt.** `341_shipping_manifest`'s
   rows are `w:trHeight w:val="131" w:hRule="atLeast"` — 6.55 pt for 10.5 pt type, which is the
   declared-below-content case. Under `atLeast` LibreOffice grows them to content and the page is
   correct (LO renders 341 at its source count). Under `exact` LibreOffice clips them to 6.55 pt.
4. **Google's own numbers do not offer a way out.** Asked 12/20/30/40/60 pt, Google laid
   12.80/21.00/30.70/40.50/61.90 — always at or above the content floor, which is the `atLeast`
   behaviour. So `exact` in the engine would buy Google a floor it already has, and cost LibreOffice
   a clip it does not.

**The row arm is dead, and it must not be built.** `341`, `330` and `401` are not waiting on
`trHeight`; they are waiting on the thing that makes Google lay a cell at 1.25 em where the page drew
1.0 em, which is the row's *content box*, not its declaration.

## What this does NOT claim

* It does not measure Google for these variants — the Google side is the 02:55 run's own probe and is
  quoted, not repeated.
* It does not say `w:trHeight` is useless. `hRule="atLeast"` at the drawn pitch is what the engine
  writes and what LibreOffice needs. The claim is narrow: **`exact` is not available as a
  page-count lever in this corpus.**

## Reproduction

    python3 tools/p2w-bench/probe-trheight.py --keep

The tool is committed with this finding: it builds the seven variants, converts each with `soffice`,
and prints the table above (page count, words, row pitch, descender ink). It needs no corpus, no
Drive and no upload - one run is about 20 s.
