# A rewritten page is judged on the page it replaced — and 1531 is a portrait number

**11 Dec 2026 · relay slot, 16:11 IST start · STAGE A · engine in tree `318146e030145fdf`**

Stage A, read live this run: **Google refuses 26 of 244** (`page_count_refused` in
`benchmarks/gverify/`), **LibreOffice refuses 8 of 244**. Both above zero, so Stage A was the only
work and `[page-count]` the only row. Row 233, `341_shipping_manifest`, 2 pages for 1.

## What was measured before any change

All 26 Google refusals were converted on the tree engine with `-Dp2w.debugFlow=1` and classified by
which arm fires. 25 of the 26 are 2 → 1 (three are longer: 13 → 9, 15 → 10, 3 → 2). Two shapes:

| shape | documents | what the model says |
|---|---:|---|
| page was REWRITTEN for Google (`AUTOPAGE` printed) | 11 | writtenTw lands 158 to 2860 twips under the budget |
| no arm fires at all (no prose excess, table page) | 9 | writtenTw 1865 to 12293 twips under the budget |

## The defect the change targeted

`googleExtraTwSeen` is the prose excess of the layout **the rewrite threw away**. The rewrite re-lays
every line box, so that excess is gone from the bytes — but the BODYGAP arm still charges it to the
rewritten page:

```
300_prescription_rx  AUTOPAGE exact=16002 google=18753 extra=2751 budget=16836 auto=16664
                     judgedSlack = 16836 - (16664 + 2751) = -2579   -> arm OFF
```

A negative slack switches the arm off on exactly the pages the engine already decided Google
overruns. The change: `judgedExtraTw = autoRewrote ? 0 : googleExtraTwSeen`, and fire when either
term is non-zero. Non-rewritten pages are byte-identical to HEAD.

## What it measured

Built, 244 of 244 converted, 243 of 243 scored, `rank.py` published.

| | HEAD | patched |
|:--|--:|--:|
| `regress.py --check`, full corpus | — | **PASS** (first variant: 6 unjustified debt movements) |
| debt ratchet, final scope | — | 5 movement(s), every one justified, all page-count class |
| documents the arm fires on | — | 8 of 244 |
| Google refusals cleared | — | **0** |

`341_shipping_manifest`, through Drive, on the patched bytes: **2 pages, refused** — unchanged.
The shave did reach the bytes (instrumented `SHAVELASTBODY at=440558 val=3767 want=1321 -> 2446`),
and Google still broke the page.

## Why it failed, in one line

**The under-count on this page is ~1680 twips, and `GOOGLE_UNDERCOUNT_TW` is 1531 — a number measured
on a portrait sheet.** `341_shipping_manifest` is landscape (842 × 596 pt, budget 11904 tw). Google's
page 1 ends at **469.2 pt with 127 pt of the sheet free**, and the line it pushed to page 2 needs
`gap + line box` to fit; the gap left is 2446 tw = 122.3 pt, so 122.3 + 12 > 126.8. A gap of 2087 tw
would have fitted it. The arm shaved 1321 of the 3767 the gap held, which is 1531 − 210, and 1531 is
146 twips short of what this page needed.

So the constant is not a constant: it is a per-page quantity that the corpus-wide value
under-states on a short sheet. Choosing 1700 by fitting this one document is the rule this repository
forbids, and it is not done.

## The scoping that was measured and rejected inside this attempt

The first build had no boundary scope and fired on every rewritten page. It passed `regress.py`'s
docx leg but the debt ratchet caught **6 documents that are not refused in Google at all**:

    302_radiology_report        1.75 -> 7.83      (the 06:49 finding named this one before)
    342_packing_list            0.27 -> 0.58
    352_certificate_ornate_border 6.32 -> 8.21
    371_experience_certificate  0.00 -> 2.56  JOINED
    375_attendance_register     2.03 -> 2.40
    gst-invoice-3line-items    13.19 -> 16.89

`302_radiology_report` reproduces the 06:49 measurement to the digit, from the other side: an arm
built on a corpus-wide under-count fires on pages Google renders fine. Narrowing to
`judgedSlackTw <= FOOT_NUDGE_MAX_TW` (400) removed all six and kept `341_shipping_manifest`; that is
the variant whose full-corpus gate PASSed.

## What this leaves for the next run

1. **`GOOGLE_UNDERCOUNT_TW` must become a per-page number before any arm is allowed to pay it.**
   Two points are measured now: 1531 twips on `76_devanagari_table` (portrait, 842 pt sheet) and
   ~1680 on `341_shipping_manifest` (landscape, 596 pt sheet). The obvious candidate is a fraction of
   the sheet height or of the page's line count — that is the measurement to take, on ten documents,
   before the next arm.
2. **The nine documents no arm fires on are a different defect.** `344_customs_declaration`
   (slack 1865), `370_offer_letter` (4763), `52_one_cm_margin_wide_body` (4307), `401_trifold_brochure`
   (6972), `360_restaurant_menu` (3355 after CELLGAP paid 1960), `406_passport_mrz_page` (4180 after
   CELLGAP), `eq-matrix-05` (12293 after CELLGAP paid 3904 of 8425), `payslip-label-left-amount-right`
   (4624), `script-devanagari-heavy-08` (3945). These are table pages whose Google height the model
   does not see at all. `eq-matrix-05` is the loudest: `CELLGAP grow=3904 paid=3904` leaves a page
   4543 twips tall against a 16836 budget, and Google still refuses it.
3. **`gverify.py --report` and `attempt.py` disagree about how many refusals stand.** The store reads
   26 `page_count_refused`; `attempt.py` printed "34 refusal(s) stand" while admitting 20 page-count
   rows past the frozen watermark. One of those two is counting something else. Not chased this run.

## What is NOT claimed

No document became clean. The Google refusal count did not move: **26 → 26**. The change was
**reverted**; the tree is at HEAD `318146e030145fdf`, `regress.py --check` PASS, `benchmarks/`
restored from HEAD. Attempt 24 on `00_page_count` records this, as `reverted`.

## What would overturn this

A page on which 1531 twips of shave closes a Google refusal. Measured here: it does not on the one
document the arm could reach. A landscape refusal that closes at 1531 would say the constant is fine
and the instrument is the problem.
