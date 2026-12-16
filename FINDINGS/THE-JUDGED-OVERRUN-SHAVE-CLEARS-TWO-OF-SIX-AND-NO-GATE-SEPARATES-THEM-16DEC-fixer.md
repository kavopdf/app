# THE JUDGED-OVERRUN SHAVE CLEARS TWO OF THE SIX SINGLE-SHEET REFUSALS ON GOOGLE - AND NO GATE I COULD BUILD SEPARATES THOSE TWO FROM FORTY CLEAN DOCUMENTS

**16 Dec 2026, fixer slot. Stage A. Google refused 9, LibreOffice refused 0, both read live off
`gverify.py --report` on engine `7cef7b3b4a2da27c`, 244 of 244 measured on the engine in the tree.**

Every page count below is a Google Docs render taken **this run**, through `gpage.py`, control and arm
each under its own Drive name, each release asset published so the count is attributable to bytes.
Four arms were built and measured. **None landed.** The engine is reverted to `7cef7b3b4a2da27c` and
the corpus is rebuilt on it; `regress.py --check` reads **PASS** on the full corpus.

---

## 1. The control, first, so every later number has a baseline in the same session

Release `p2w-unfold-ctl-16dec-fixer`, suffix `ctl16f`, the tree build of the six single-sheet refusals:

| document | Google pages |
|---|---:|
| `300_prescription_rx` | 2 |
| `330_cad_drawing_sheet` | 2 |
| `eq-matrix-05` | 2 |
| `itr-computation-with-slab-table` | 2 |
| `price-list-right-aligned-amounts` | 2 |
| `script-devanagari-heavy-08` | 2 |

Six of six reproduce the store's `page_count_refused` rows. The instrument agrees with the record.

## 2. Arm 1 - the top margin fold, refuted in one round trip

`foldTopGapIntoMargin` (`DocxWriter.java:3320`, called at `:3049`) moves the first paragraph's
`w:before` into the page's `w:top` on every single-page document. All six of these carry it:

| document | `w:top` in the emitted file | first paragraph `w:before` |
|---|---:|---:|
| `300_prescription_rx` | 264 | 0 |
| `330_cad_drawing_sheet` | 395 | 0 |
| `eq-matrix-05` | 1649 | 0 |
| `itr-computation-with-slab-table` | 387 | 0 |
| `price-list-right-aligned-amounts` | 987 | 0 |
| `script-devanagari-heavy-08` | 1330 | 0 |

The 16 Dec relay measured `price-list-right-aligned-amounts` at 2 pages with `w:top=987` and **1 page
at `w:top=787`**, and I read that as the fold costing a page. It is not. The hypothesis was that
Google suppresses space-before at the top of a page, so the gap is free as a paragraph property and
charged as a margin. Release `p2w-unfold-arm-16dec-fixer` is the same six documents with `w:top`
set to **0** and the gap restored as the first paragraph's `w:before` - total top room identical,
expressed the other way:

| document | arm `w:top` | arm first `w:before` | Google pages |
|---|---:|---:|---:|
| `300_prescription_rx` | 0 | 264 | 2 |
| `330_cad_drawing_sheet` | 0 | 395 | 2 |
| `eq-matrix-05` | 0 | 1649 | 2 |
| `itr-computation-with-slab-table` | 0 | 387 | 2 |
| `price-list-right-aligned-amounts` | 0 | 987 | 2 |
| `script-devanagari-heavy-08` | 0 | 1330 | 2 |

**0 of 6.** Google charges the top gap as margin and as space-before alike, so the fold is not the
cause of anything here and the relay's margin bisection is a statement about *how much* top room the
page has, not about *how* it is expressed. That closes the "build the smaller margin" arm the previous
finding's §5 asked for: the smaller margin only works because it is less room, and less room means
moving ink.

## 3. Arm 2 - the judged overrun, paid out of the last footer-scale gap: CLEARS TWO

The engine already computes Google's height on every page. The `AUTOPAGE` line prints it:

    AUTOPAGE exact=16056 google=17133 extra=1077 budget=16836 auto=16187

i.e. `google = exact + extra`, on all nine refusals. So the writer's own model says, on every one of
these pages, that Google lays more than the sheet - and the amount by which it does is a measured
number, not a constant. `GOOGLE_UNDERCOUNT_TW` (1531) is a stand-in for it; the overrun itself is the
quantity.

Arm 2 pays `(writtenTw + googleExtraTwSeen) - pageBudgetTw` out of the last top-level footer-scale
`w:before` that can hold the whole of it (`shaveGapThatCanPay`). Release `p2w-judged-16dec-fixer`:

| document | judged overrun (tw) | gap before -> after (tw) | Google pages | result |
|---|---:|---|---:|---|
| `price-list-right-aligned-amounts` | 428 | 1898 -> 1470 | **2 -> 1** | **CLEARED** |
| `300_prescription_rx` | 2579 | 7754 -> 5175 | **2 -> 1** | **CLEARED** |
| `330_cad_drawing_sheet` | 608 | 2015 -> 1407 | 2 -> 2 | not cleared |
| `itr-computation-with-slab-table` | 466 | no gap >= 1500 | 2 -> 2 | not cleared |

**Two of six, on the primary renderer, with the control measured in the same session.** The construct
is real and it is the relay's construct reached from the engine rather than by hand.

`330_cad_drawing_sheet` needs more than its own overrun. Release `p2w-caddose-16dec-fixer`, a dose
sweep on its 2015-tw gap:

| shave (tw) | Google pages |
|---:|---:|
| 1000 | 2 |
| 1500 | 2 |
| **1900** | **1** |
| 2015 (gap to 0) | 1 |
| both gaps to 0 | 1 |

So it needs **1500-1900 tw** while its model reports 608 - `extra` of 766 under-counts by about 1000
there. Any rule written on the model's overrun alone cannot reach it.

## 4. Why arm 2 cannot land: `exact + extra` is NOT Google's laid height in general

Built and converted on all 244, arm 2 changed **47 documents**, and only 3 of them were refusals.
The other 44 are documents Google renders correctly today, and the shave moved their ink by up to
**9409 tw (470 pt)**. Read off `-Dp2w.debugFlow=1` on the arm, three of them:

| document | `exact` | `extra` | `exact + extra` | budget | Google pages |
|---|---:|---:|---:|---:|---:|
| `305_vaccination_certificate` | 15688 | 1786 | 17474 | 16836 | **1** |
| `361_product_catalogue_grid` | 16047 | 5603 | 21650 | 16836 | **1** |
| `62_two_col_newsletter_pull_quote` | 16121 | 7075 | 23196 | 16836 | **1** |

All three are over the sheet in the writer's own model and all three are one page in Google. So
`googleExtraTwSeen` over-counts, by up to 6360 tw on `62`, and **any gate built on the judged height
crossing the sheet fires on pages that are not broken.** That is the whole reason this arm is a
finding and not a commit.

I tried three narrowings. Each is recorded because each failed for a different reason:

| narrowing | what it was meant to exclude | measured result |
|---|---|---|
| `(pageBudgetTw - writtenTw) <= GOOGLE_UNDERCOUNT_TW` (the page is also nearly full) | pages with real slack | 47 -> **42** changed; `305` still fires (`writtenTw` at the gate is 16032, slack 804, not the 1786 the final `FLOW` line prints - the wrong instrument was read first) |
| `overTw >= googleLineExcessTw(4f)` (a shave smaller than one line's excess buys no line) | rounding-residue shaves | removed `11_stamp_with_signature_image` and `39_small_caps_letter_spacing`; `62` (overrun 6180) still fires |
| `!hasColumnBands(page)` | pages where the second-to-last gap is a COLUMN gap | excludes `62` - **and excludes `price-list-right-aligned-amounts` too**, which is the one document this arm clears. `ctx.secCols` does not exclude `62` at all (it is 1 column; its columns are a table) |

**No gate I could build separates the two pages this construct clears from the forty it damages.**

## 5. Arm 3 - the pixel-safe form, and the two documents it cost

`shaveGapThatCanPay` takes the nearest gap walking back from the end of the page. `shaveLastBodyGap`
takes the gap *above the last content line*, which the arms table in
`16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-...` records as pixel-safe ("identical to three significant
figures at 1531 and at 4000"). Arm 3 is the same judged-overrun payment through
`shaveLastBodyGap`. Blast radius **7 of 244**. Releases `p2w-lastgap-ctl-16dec-fixer` and
`p2w-lastgap-arm-16dec-fixer`, both measured this run:

| document | control pages | arm pages | verdict |
|---|---:|---:|---|
| `price-list-right-aligned-amounts` | 2 | **1** | **CLEARED** |
| `11_stamp_with_signature_image` | 1 | 1 | page count held |
| `342_packing_list` | 1 | 1 | page count held |
| `374_org_chart` | 1 | 1 | page count held |
| `375_attendance_register` | 1 | 1 | page count held |
| `39_small_caps_letter_spacing` | 1 | 1 | page count held |
| `62_two_col_newsletter_pull_quote` | 1 | 1 | page count held |

That looks landable. It is not. On the full corpus `regress.py --check` refused it:

    docx: 2 document(s) fail MORE of Google's 42 checks than the committed results:
      11_stamp_with_signature_image  5 -> 6 failing
      62_two_col_newsletter_pull_quote  0 -> 1 failing

`62` was a **clean** document and the shave cost it a check. Two of the three causes were found and
removed:

1. **`ctx.flowTw -= gaveTw` re-lays the rest of the page.** It gave `11_stamp_with_signature_image`
   an EXTRA paragraph (22 gaps became 23, a new 276-tw gap appeared) and `62` another (33 became 34).
   Removed - the relay's construct is a pure byte rewrite of one integer with no bookkeeping at all.
2. **`writtenTw -= gaveTw` does the same**, through the shave ladder below it. Removed as well.
3. **`62` still differs, and the difference is not a shave.** The arm emits a flow paragraph where
   HEAD emits a carrier paragraph (`w:line="240" w:lineRule="auto"` with tabs and indent, against
   `w:line="1" w:lineRule="exact"`). Its gap is a COLUMN gap - the page is set in columns - and
   moving it changes which construct the writer picks for the paragraph above it.

Build determinism was checked rather than assumed, because the previous finding's §4 reports two
builds of one engine differing on 8 documents: two `corpus-convert.py --force` runs on the SAME arm
engine produce byte-identical `word/document.xml` for `62`, `342` and `price-list` - so `62`'s
difference is the arm, not the sharding.

## 6. What this run established, in one place

* The judged-overrun shave **clears `price-list-right-aligned-amounts` 2 -> 1 and
  `300_prescription_rx` 2 -> 1 in Google**, control in the same session. It is the second and third
  document this class has ever had a working construct for, after the relay's hand-written clamp.
* `330_cad_drawing_sheet` needs 1500-1900 tw, not the 608 its model reports.
* `itr-computation-with-slab-table` has no top-level gap of 1500 tw or more, so no gap shave can
  reach it at all.
* `foldTopGapIntoMargin` is not a cause of any refusal (0 of 6 cleared by undoing it).
* `exact + extra` is not Google's laid height in general, and that is why every gate on it is
  unsound. **This is the fact the next run needs**: the model needs a better Google height before a
  rule can be scoped on it, and the three clean pages in §4 are the calibration set (305: 17474
  reported, 1 page; 361: 21650, 1 page; 62: 23196, 1 page).

## 7. State after this run

* Engine **reverted**; the tree is `7cef7b3b4a2da27c`. Corpus rebuilt on it, 244 of 244.
* `benchmarks/gverify/` and `benchmarks/gverify-lo/` restored to HEAD, so the store describes the
  engine in the tree again: **google 244 of 244, libreoffice 244 of 244** rows on it.
* `regress.py --check`: **PASS** on the full corpus.
* Google refused **9 of 244**, LibreOffice refused **0 of 244** - unchanged. Stage A is still the
  only stage, and Stage A is still where the work is.
* Nothing deleted. The five releases this run published are evidence and stay.

---

## 8. Two agents, and the fifth arm they produced

Two investigations ran in this slot and both are committed beside this file.

`FINDINGS/LASTINK-PREDICTOR-16DEC-agent.md` tested whether the SOURCE PDF's last-ink y predicts the
Google break. It does not. Twelve documents, three candidate quantities, and every monotone threshold
scores 9 of 12 - identical to the trivial constant "all twelve break", which is exactly the three
calibration documents in §4 as false positives. `writtenTw` is numerically closest to the ink (median
error 149 tw on the nine, 22 on the three) but it is a clamped quantity and the outcome still splits
2 breaks to 3 fits among the five documents where it agrees with the ink within 47 tw. The finding's
own conclusion is the one that matters: the excess is **construct-dependent, not height-dependent** -
the two largest per-line excesses in the sample (361 at 169.8 tw/line, 62 at 196.5) are both ONE page
in Google, so the accumulated excess over-charges exactly the constructs Google does not re-lay.

`FINDINGS/THE-IN-COLUMN-CHARGE-IS-THE-OVERCOUNT-16DEC-agent.md` says where. Both accumulation sites
(`DocxWriter.java:5887` in `flowRow`, `:6851` in `flowFromBox`) charge `googleLineExcessTw` on a
paragraph that may be a cell of the fixed-geometry layout table a columns page is written as, whose
height is declared `w:trHeight w:hRule="exact"` (`:4319-4321`) - and `:4316-4318` says in the file's
own words "the renderer has no line-box of its own to add to it". `:1831-1839` forbids this charge
entering the page-break test for exactly the reason this run measured from the other side: "a charge
that entered the page-break test would rewrite pages that fit today". `:2245-2246` points at "line
~5133"; the gates are at 5887 and 6851, which is why a grep for the quoted numbers finds nothing.

**Arm 5, built and measured: `!ctx.inColumn` on both sites.** Engine `df613ed43f1a90a6`, corpus
converted 244 of 244, diffed against the HEAD build by `grestamp.py --prove`:

    unchanged 239, changed 5
    CHANGED  315_gazette_notification
    CHANGED  361_product_catalogue_grid
    CHANGED  63_three_column_brochure
    CHANGED  legal-pleading-us-01
    CHANGED  newsletter-3col-header-footer

Five documents, every one a column document, **and not one of them a Google page-count refusal**. So
the arm is correct in the sense the finding predicts - it moves only column pages - and it buys
nothing for Stage A on its own: it changes no refusal's bytes, so it cannot clear one. Landing it
would need the full 244-document Google and LibreOffice restamp for a page count that does not move,
and `regress.py --check` refuses an unmeasured engine, so it was not landed.

**The combined arm was attempted and is NOT measured.** The in-column fix plus the §3 shave, on the
theory that an honest `extra` would let the judged overrun separate the broken pages from the clean
ones. It was built but the block landed inside `AUTOSLACK`'s scope rather than after it, was moved,
and the slot ran out of memory before the corpus was rebuilt on it. Nothing about it is claimed here.
The exact form to build next run is the §3 block with `judgedOverTw = (writtenTw + googleExtraTwSeen) -
pageBudgetTw` and `shaveLastBodyGap`, on top of `!ctx.inColumn` at both charge sites - and its
falsification is `62_two_col_newsletter_pull_quote`, which is the document that refused the §5 form
and is a column document, so the in-column fix is the one thing that could plausibly rescue it.
