# 17 Dec — the model is short on its own refused pages, and here is by how much

Fixer slot 05:53 IST, 17 Dec 2026. Author: this run. Stage A (`00_page_count`).

## What the live tools said, copied, not remembered

    python3 tools/p2w-bench/gverify.py --report
      243 verified | 13 pass every check offered | 223 fail at least one | 7 refused (page count)
      current against the engine in the tree (cc26032089ec6e51): google 243 of 243, libreoffice 243 of 244
      refused (page count), both gates: google 7 of 243, libreoffice 0 of 244

    python3 tools/p2w-bench/classpick.py
      suggest : 00_page_count  because : STAGE A: google 7 refused ... libreoffice 0 refused

So: **STAGE A. Google 7 refused, LibreOffice 0.** The only legal row is `[page-count]`.

## First, the tree was unmeasured, and that was the work

On the clone, before anything else:

    gverify.py --report
      189 verified | 11 pass every check | 4 refused
      of those, carrying the engine stamp itself: google 0 of 189
      NOT BUILT HERE: 51 of 244 verdict(s) carry a word/document.xml hash whose .docx is not on this pod

OWNERSHIP §4b is explicit: an unmeasured tree means no number about the corpus is true. `install-gate.sh`
installs all three hooks in its first second and then times out in `pod-prep.sh` (corpus conversion
exceeds 300 s on a cold pod) — that is by design, the hooks go first. The conversion was finished by hand:

    python3 tools/p2w-bench/corpus-convert.py --ensure -j 6
      187/244 already converted on engine cc26032089ec6e51 - resuming
      244 converted in 0.6 min (6 workers) - cached for engine cc26032089ec6e51

After the build the same command reads **243 of 243 current**, up from 189 of 189 with 0 stamped and
51 unbuilt. That is the whole difference between a number and a guess.

## The seven, and proof each is a fact about today's bytes

A refused record is only current if its `word/document.xml` hash equals what the tree emits now
(`_record_current`). All seven match — so these are not stale refusals:

| document | Google pages / source | docxml stored = tree |
|:--|:--|:--|
| `041122-Account_Opening_Form` | 12 / 9 | `eb49bacc387c0f0b` ✓ |
| `Account_Opening_Form_Fillable_filled` | 12 / 9 | `69cbd546c14aa094` ✓ |
| `Prakashan_Print_Fidelity_Handbook` | 12 / 10 | `7518003d94cb3b4d` ✓ |
| `330_cad_drawing_sheet` | 2 / 1 | `b16da2fd4d5478be` ✓ |
| `eq-matrix-05` | 2 / 1 | `a8490b6be4af908c` ✓ |
| `itr-computation-with-slab-table` | 2 / 1 | `6f9988f6e860a3f4` ✓ |
| `script-devanagari-heavy-08` | 2 / 1 | `9534e27718de2e9a` ✓ |

## What the model claims, and what Google actually did

Two of the seven have a Google Doc copy in the corpus folder made on **16 Dec**, the same day the
refusal was recorded, so the export is the current build's render. Exported and measured with PyMuPDF:

**`330_cad_drawing_sheet`** (landscape 842 × 596)

    page 1: last flow block ends y = 590.8 of 596   → 5.2 pt of bottom slack
    page 2: one text block ' ' at y = 28.7–31.0 (2.3 pt)
            one image at y = 575.8–582.6, x = 19.6–283.6 (264 × 6.8 pt)
    model : BUDGET written=11339 … budget=11904, and after the auto rewrite
            FLOW page=1 writtenTw=10373 budgetTw=11904   → the model claims 1531 tw (76 pt) of slack

The model is **71 pt short** on this page: it believes 76 pt is free, Google had 5.2 pt, and the last
paragraph needed ~9 pt. `p2w.fitreserve` (96 tw = 4.8 pt) cannot see a 71 pt error, and the auto rewrite
already ran and left the page 76 pt "short" of a budget it was already over.

**`eq-matrix-05`** (portrait 596 × 842)

    page 1: flow blocks run y = 83.4 → 801.0  → 718 pt of flow
    page 2: 8 blocks of real content, y = 89.4 → 161.8 ('∣ ∣ ∣…', 'det M = 1 · ∣…', '(5)')
    model : BUDGET written=8447 flow=8425 extra=4560 budget=16836
            → written is 8447 tw = 422 pt, i.e. the model claims 3829 tw (191 pt) of slack
            AUTOPAGE exact=8447 google=13007 auto=8324 → "AUTOPAGE ABANDONED - the rewrite paid nothing"

The model says 422 pt is on the page and Google laid 718 pt. **296 pt short**, and because of that the
rewrite that would have saved the page was abandoned as "paid nothing".

## Three explanations measured and ruled out, so the next run does not re-test them

1. **The drawing-only carrier paragraphs are not the cause here.** `041122-Account_Opening_Form` has
   582 paragraphs and exactly **2** drawing-only ones — the `flushShapes` consolidation works. The
   0.83 pt-per-paragraph figure from `00_page_count-EMPTY-PARAGRAPH-COSTS-THE-PAGE-0530-fixer.md` is
   intact and cannot account for 3 extra pages on a 582-paragraph document.
2. **Table row heights are not the cause on `eq-matrix-05`.** 11 `w:trHeight` rows sum to 1305 tw
   (65 pt). The gap to close is 296 pt.
3. **The 10 Dec `keepauto` + 400-twip `autoreserve` patch is already in the tree** — `fitreserve` 96 and
   `autoreserve` 400 at `DocxWriter.java:2989-3001`. That lever is spent, not pending.

## What this leaves, and the shape of the next attempt

Every one of the seven is the same defect with a different size: **the page's Google estimate is short,
so no arm fires on a page that Google is already refusing.** The two measured sizes are 71 pt and 296 pt;
`itr-computation-with-slab-table` shows the same thing from the other side — the flow test reads 400 tw of
slack (`writtenTw=16436`, `budgetTw=16836`) while Google puts 24 words and 7 drawings on page 2.

The arms that exist are all gated on the estimate crossing the budget:

    cell-gap arm   pinned >= FOOTER_SHAVE_MIN_TW (1500). 330 carries pinned=654 (33 pt) → does not fire.
                   eq-matrix carries pinned=3904 and CELLGAP grow=3904 paid=0 → the gaps are too small to pay.
    rewrite arm    needs written + extra > budget. On 330 and eq-matrix it does not cross.
    fitreserve    96 tw. Two orders of magnitude below the measured error.

So the next attempt is not another shave and not another scope on a shave. It is one of exactly two
things, and it must be measured per document rather than guessed as a constant:

* **charge the real per-line Google box per FACE instead of the constant `GOOGLE_LINE_EM = 1.18`.**
  `carriesRtlText` exists because "no constant in this file knows" that Noto Naskh lays at 1.73 em; the
  same argument applies to whichever face makes 582 paragraphs need 1133 pt where the model says 837.
  The metric is in the font, not in a constant.
* **give the page its measured excess**: the estimate is a model; the export is a measurement. A page
  whose render overflows by 71 pt is a page that needs 71 pt, and the number is available from
  `gverify`'s stored `extra_pages` census once the census records *where* the first page ended.

Neither is a patch this run could build, measure on both renderers and land inside its window. That is
recorded as an attempt, not as a success.

## Reproduce

    python3 tools/p2w-bench/corpus-convert.py --ensure -j 6
    python3 tools/p2w-bench/gverify.py --report | head -4
    # export a current Google Doc copy, then:
    python3 -c "import pymupdf as f; d=f.open('render.pdf'); \
      [print(i+1, [(round(b[1],1), round(b[3],1), b[4][:30]) for b in p.get_text('blocks')]) \
       for i,p in enumerate(d)]"
