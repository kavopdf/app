# 18_displacement: a scope survives the record, and what would have to be measured to believe it

**23 Dec 2026 · fixer · sub-agent 1 · question: can the tier-2 linebox arm be scoped so Google gains
while nothing regresses in LibreOffice?**

## The measured facts this rests on

From `ATTEMPTS.json` key `18_displacement` (43 recorded attempts) and the 22 Dec findings:

* Tier 2 in Google **cleared exactly one document**: `415_inline_images` 41/42 → 42/42. It lowered the
  magnitude but cleared none of the six biggest solo-18 documents (purchase-order 32.0→24.4,
  gst-invoice 31.3→17.4, insurance-policy 24.9→17.4, two-tables-stacked 14.5→9.1, eway-bill 33.1→21.2,
  electricity-bill worst 71.7→64.1).
* LibreOffice on the **same** documents: 415 42/42 → 42/42, purchase-order 46/47 → 46/47,
  gst-invoice 46/47 → 46/47. **Not one document Google improved lost a check in LibreOffice.**
* The 29 LibreOffice losses are all on documents Google never improved — every named loser already
  fails 2 to 7 Google checks (table-with-rotated-header 42/47, 23_timetable_grid_txtpos 45/47,
  318_court_summons_form 40/47, legal-lineno-table-04 39/47, 08_two_overlapping_stamps 35/42,
  60_page_border 39/42, newsletter-3col-header-footer 39/42, 14_stamp_chars_positioned_td 36/42,
  311_fir_police_form 42/47). **The two populations are disjoint.**

## The trigger that survives

Four candidate triggers fail the record — single-page (already the arm's own gate at `linebox.py`),
no-table, surplus-fits-under-`w:pgMar/@w:top` (already the ceiling), paragraph count (a
per-document rule, forbidden). One holds:

    displacement-only vs mixed: 415_inline_images' ONLY failing Google check is 18_displacement;
    every named LibreOffice loser fails two or more.

Mechanism backs it: five of the nine losers lose `59_shape_anchor` and three lose `25_invisible_text`,
both page-position-sensitive, which is the same split `PAGE-TOP-MARGIN-IS-NOT-FREE-ON-ANCHORED-PAGES`
recorded at corpus scale.

## The condition, and the gap

The reduction lives in **`tools/p2w-bench/linebox.py`**, `transform()`, lines ~240-248 (the
`w:pgMar/@w:top` subtraction); the tier-2 acceptance is line ~198 (`elif tier2 and pages == 1:`), the
ceiling at ~220-224. The scope is `tier2 = solo18 && pages == 1`, where `solo18` is read from
`benchmarks/gverify/<doc>.json` by the caller (`corpus-convert.py:700 _linebox()`).

**THE GAP, and it is the reason this did not land:** the record names only **9 of the 29** LibreOffice
losers; the other 24 are not in it. Under the scope those 24 cannot fire unless they are solo-18
single-page, but that has to be *measured*, not assumed. The confirming measurement is the LibreOffice
leg, base vs arm, on the 19 reachable solo-18 documents — 0 losses required.

`18_displacement` stands at 43 attempts and is **parked**. It is the single biggest lever in the
corpus: **44 documents fail exactly one check and it is this one.**
