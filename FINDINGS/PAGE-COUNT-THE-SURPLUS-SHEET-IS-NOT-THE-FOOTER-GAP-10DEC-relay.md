# The surplus sheet is not the footer gap — measured on the bytes, 10 Dec

**Run:** relay slot 17:20 IST, 10 Dec 2026 · engine in tree `6e8d25367905235e`
**Class:** `00_page_count` · **Google refusals at start of run: 57 of 244**

## What the pending list tells a run to do, and what it measures

Every `[page-count]` row in `pending.py` carried this instruction:

> "the render drew the wrong number of pages, so it was never compared line by line. Re-measure it
> on the current engine, then fix the page count — **the scoped auto line box closes this class
> where the document-wide construct could not.**"

That sentence names one mechanism. It was measured on the bytes this run, on the document it was
first measured on, and it does not hold.

## The measurement — `76_devanagari_table`, 1 source page, 2 rendered

Round trip used: `.docx` → `GOOGLEDRIVE_CREATE_FILE` (mimeType `application/vnd.google-apps.document`)
in probe folder `1-0awfAc-v_TpHo6CX4aa7gdqTrCzlU65` → `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`
(`application/pdf`) → page count by PyMuPDF.

**The surplus sheet carries the running footer and nothing else** — 44 characters,
`कर्नाटक राज्य अनुवाद विभाग, बेंगलुरु ५६० ००९`. Page 1's text ends at **y = 830.0 of 842.0 pt**:
the body already fills the sheet.

Six arms, each a single edit to `word/document.xml` of the same `.docx`:

| arm | change to the bytes | Google pages | verdict |
|---|---|--:|---|
| control | none | **2** | refused |
| sh157 | last (footer) `w:before` 517 → 360 (−157 tw = the writer's own overrun) | **2** | no effect |
| sh400 | last (footer) `w:before` 517 → 117 | **2** | no effect |
| sh517 | last (footer) `w:before` 517 → **0** — the gap removed entirely | **2** | no effect |
| vC | footer line box `w:line="13" exact` → `"240" auto`, gap rebalanced to keep the same total | **2** | no effect |
| vD | footer gap 0 **and** a real auto line box | **2** | no effect |
| vA | last **body** gap `w:before` 1063 → 663 (−400 tw) | **2** | not enough |
| **vB** | last **body** gap `w:before` 1063 → 463 (**−600 tw = −30 pt**) | **1** | **closes it** |

**The footer's gap is inert. The body's last gap is the payer.** Removing the entire 517-twip footer
gap — 25.9 pt of paper — does not move the page count by one. Removing 600 twips from the gap above
`मुख्य अनुवादक` does.

## Why: the writer's Google-height model under-counts by ~900 twips here

`-Dp2w.debugPage` (added, read, reverted this run) prints the page's own sum at the point the ladder
decides:

```
PAGESUM written=12447 budget=16836 over=-4389 box=0 extra=3458
```

`written + extra = 15905` against a budget of `16836` — the model believes the page has **931 twips
(46.6 pt) of slack** and writes it with no rewrite, no squeeze and no shave. Google overflows it.
The measured truth sits between the −400 arm (still 2 pages) and the −600 arm (1 page), so Google
lays **~16500–16836 twips where the model says 15905**: the under-count is **~700–930 twips**.

That number is the defect, and it is the reason the `[page-count]` rows have survived five runs of
arms: every arm so far has tried to change *how* the page is written, and none has corrected the
height the page is judged against.

## It is not one rule — a second document refuses the same arm

`370_offer_letter`, 1 source page, 2 rendered. Same probe:

```
PAGESUM written=11929 budget=16836 over=-4907 box=0 extra=4585
```

`written + extra = 16514` — **322 twips of slack**, and the page's last two gaps are **297 and 607
twips**. There is no 600 twips of body gap to give: the arm that closed `76_devanagari_table` has
nothing to take here. Google lays this page's table ~1.37× taller than the writer charges
(`cellGrow` 1701 tw), which is the table-growth cause, not the gap cause.

So the class splits at least two ways, and **a rule written for one of them cannot be general**.

## What this changes

1. `pending.py`'s page-count row no longer prescribes the scoped auto line box as the closing
   mechanism. It names the measurement a run must take first (what the surplus sheet carries) and
   records that the footer gap is inert.
2. The next run does not spend an attempt on the footer gap. That arm is now measured, not assumed.

## What is NOT claimed

No document became clean this run and the Google refusal count did not move: **57 → 57**. The arms
above were measured on the `.docx` bytes, one document at a time, and none was carried into the
engine — so there is no full-corpus regression number to report for them, and none is reported.

## What would overturn this

A page where the footer gap *is* the payer — i.e. a document whose page 1 body ends well above the
foot of the paper and whose surplus sheet still carries the footer alone. `353_admit_card` was
recorded on 01 Dec as exactly that shape (3597 twips of line excess, footer shave fixed 0 of 6); it
agrees with this finding rather than contradicting it.
