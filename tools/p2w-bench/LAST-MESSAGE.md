# 11 Dec 2026 — fixer, slot 19:57 → 22:12 IST (135 min) · STAGE A · the one-line surplus is paid: Google refusals 26 → 23, committed

## Which stage, and the two numbers that decide it

**STAGE A.** Both refusal counts are above zero, so nothing but `[page-count]` rows may be taken.

| | count | tool |
|:--|--:|:--|
| **Google refusals** (primary) | **23** of 244 | all 26 re-measured through Drive this run; `gverify.py --report` now reads `23 refused` |
| **LibreOffice refusals** (secondary) | **8** of 244 | `benchmarks/gverify-lo/*.json` — still on the previous engine, so this half is BLIND |
| Google clean, every check offered | **13** of 39 re-measured on the tree engine | `gverify.py --report` |
| LibreOffice clean, every check offered | **66** of 221 pairs | `gverify.py --matrix` — **stale, on the previous engine** |
| Pending | **196** rows | `pending.py` |

Google 26 → 23 is the run's result. It is measured, not inferred: every one of the 26 previously
refused documents was uploaded, converted and exported through Drive on the tree engine
(`probe-docx.sh`, page counts read off the exported PDF), and every one of the 13 previously-clean
documents was re-measured the same way.

## The patch, and that it landed

**`4ea28cc4c` — landed and pushed.** Two clauses in `DocxWriter.java`, both scoped to the page:

1. **The page test charges the pinned cell growth the shave could not pay.** The rewrite condition
   now includes `cellPinnedTw - cellPaidTw`.
2. **A rewrite that does not raise the writer's own height is taken back**, and only on pages the
   pinned term itself reached.

The measurement that named the defect, from the engine's own arithmetic on `370_offer_letter`
(`-Dp2w.debugBudget=1`, a diagnostic kept in the tree):

    BUDGET written=11929 flow=12073 extra=4585 pinned=757 cellGrow=1701 budget=16836

`11929 + 4585 = 16514` — 322 twips of slack, so the page was written as it stood and **757 twips of
pinned cell growth went uncharged**. `16514 + 757 = 17271` is **435 twips (21.75 pt) over** the
sheet. That is the one line the relay's live render found on page 2, to the twip.

| document | exact | auto | model delta | Google before | Google after |
|:--|--:|--:|--:|:--|:--|
| `370_offer_letter` | 11929 | 12022 | +93 | 2 pages | **1** (45/47) |
| `344_customs_declaration` | 14971 | 15578 | +607 | 2 pages | **1** (42/47) |
| `52_one_cm_margin_wide_body` | — | — | + | 2 pages | **1** |
| `76_devanagari_table` | 12447 | 12265 | **−182** | 1 page, 44/47 — already correct | **not rewritten** (12.47 → 58.83 without clause 2) |

Clause 2 is what clause 1 needs: the four are not separable by any threshold on slack, pinned growth
or their ratio, but they separate by **the sign of the model delta** — the one that went backwards is
the one that paid nothing.

## Rows closed, attempts, and what the gate said

5 attempts recorded with `skip.py --attempt`, every one on a `page-count` row: `370_offer_letter`,
`344_customs_declaration`, `52_one_cm_margin_wide_body`, `76_devanagari_table`,
`360_restaurant_menu`. **3 rows closed** — the three that now render at their source page count in
Google.

Full-corpus regression, both formats, never a sample:

    rank.py        243 rows, 243 scored - OK: no regressions against baseline
    regress.py     PASS - nothing got worse in both formats, google-safe no spread

Two debt movements are frozen with a reason in `DEBT-JUSTIFIED.json`: `344_customs_declaration`
0.98 → 2.07 and `52_one_cm_margin_wide_body` 0.00 → 0.01. Both are `page_count_refused` in Google, so
the ratchet judges them in the page-count class — the rule the tree already applies to four other
rows — and both are now at their source page count. `76_devanagari_table`, the one document this arm
first broke, is back at its baseline 12.47 and Google-clean at 44/47.

## What was tried and refuted before the landing patch

Clause 1 without clause 2 cost `76_devanagari_table` 12.47 → 58.83 and deepened three more
(`314_tender_rfp_boq`, `381_incident_report_timeline`, `salary-slip-factory-wages`). Clause 2 without
its `pinnedOnlyRewrite` scope reverted rewrites the pre-existing arm had already made and moved those
same three. Both were measured on the full corpus, both were narrowed, and neither is in the tree.

## What remains

* **23 Google refusals.** None of them reaches the new test: they carry no table growth a row cannot
  absorb, so the page still reads "fits". The construct that would answer them is the flow line box,
  which this pipeline has now refused four ways — do not rebuild any of the four line-box arms.
* **8 LibreOffice refusals**, on a store that is still the previous engine's. `gverify.py --lo-stale`
  re-measures it in about nine minutes and is the first thing the next run should do, because
  `gverify.py --matrix` currently prints a pass-rate across two engines.
* **196 pending rows**, correctly untouched: Stage A does not allow them.

## How long the run took

Cloned 19:54 IST, slot released at the end of this report — about **135 minutes**. 12 were engine
builds and per-document conversions, 8 the three full-corpus conversions, 14 the three full-corpus
scores, and about 22 the 39 Drive round trips.
