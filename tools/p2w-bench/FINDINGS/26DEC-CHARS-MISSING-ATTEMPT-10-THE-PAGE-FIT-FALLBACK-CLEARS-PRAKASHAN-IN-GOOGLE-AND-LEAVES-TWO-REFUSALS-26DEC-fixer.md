# 26 DEC — `defect-group-big:chars-missing` attempt 10/10: the page-fit fallback clears Prakashan in Google, leaves 330 and magazine refused — REVERTED, row closes at its limit

**Run:** fixer, 26 Dec 16:22 UTC slot · **Row:** `defect-group-big:chars-missing` (9 → 10 attempts,
the kind's limit) · **Outcome: REVERTED**, engine back at `658d89848a3cca19`, corpus 244/244,
`regress.py --check` PASS.

## The arm

Base: `FINDINGS/26DEC-HOIST-ARM-ATTEMPT7-RECONSTRUCTED.patch` with its page-slack guard REMOVED
(that guard is attempt 7's; without it the arm is attempt 6's: the in-place hoist flush, the
`!ctx.inHoist` cap guard and `hoistRuns` carrying the box's own rPr). Measured in the tree:
`git apply` clean at HEAD.

The new lever, and the reason it is new: attempts 7, 8 and 9 all tried to separate the refusing
PAGE by a predicate over the BOX (slack guard 3 refusals, single-line scope 3, per-line placement
withhold 6) and none did. This arm stops predicting and measures: the engine already writes every
page once in `ctx.measuring` mode before writing it, so the page's own need is known there.

* `Ctx.hoistOff` / `Ctx.hoistCount` (new fields); `hoistTxbx` returns false while `ctx.hoistOff`
  and counts each hoisted box;
* in the page loop, right after the measuring pass:
  `if (ctx.hoistCount > 0 && !ctx.hoistOff && (needTw > pageBudgetTw || writtenTw > pageBudgetTw))`
  → undo the measuring pass exactly as the auto-construct rewrite below it undoes it, set
  `ctx.hoistOff = true`, and measure again. The page is then written **as HEAD writes it** — the
  anchored `wps:txbx` boxes, not flowed lines;
* both fields are cleared at the top of each page (`ctx.autoPage = false` block).

So the hoist is a PAGE-FIT decision: a page that does not fit the paper with the hoist is not
hoisted at all.

## Measured

Built engine `d473ca2f9d66d6d3` (7 s), corpus converted 244/244 (2.4 min, -j 8),
`corpus-changed.py --record`: **29 of 244** `word/document.xml` moved (attempt 6 moved 32 — three
documents now come out byte-identical to HEAD, i.e. every page that carried a hoisted box
overflowed and fell back).

Google, all 29 measured (`gh release p2w-hoist-pagefit-26dec`, `gcheck.py --suffix hp26a/hp26b
--jobs 4`, 27 scored + 2 REFUSED):

* **24 documents GAIN** a check, **2 LOSE** one, **Google clean 28 → 29**
  (`20_numbered_list_separate_column_txtpos` 36 → 42/42). Biggest: 323 36 → 45, 69 31 → 36,
  20_numbered_list 36 → 42, 311 42 → 45, 80 35 → 38, policy-2col 32 → 36, academic-paper 38 → 42,
  gst-invoice 32 → 36, 65 34 → 37, 371 36 → 39, legal-pleading-us-02 39 → 41, newspaper 39 → 41.
* **2 checks LOST**: `60_page_border` 39 → 38 (−18_displacement), `eq-matrix-05` 31 → 30
  (−26_text_overlap).
* **Google page-count refusals 0 → 2**: `330_cad_drawing_sheet` (2 pages for 1),
  `magazine-2col-pullquote-spanning` (2 pages for 1).
* **Prakashan_Print_Fidelity_Handbook is CLEARED in Google**: 11 pages for 10 → **10 pages, 29/47
  scored**. That was attempt 6's only refusal, and this is the first arm that clears it.
  It is still refused by **LibreOffice**: `benchmarks/gverify-lo` records 11 pages for 10.
* `gverify.py --report`: google clean 28 → 29, google refused 0 → 2, libreoffice refused 0 → 1.
* `regress.py --check`: **REFUSED** — "7 document(s) newly fail a Google check" (60_page_border,
  66, 69, eq-matrix-05, gst-invoice, legal-lineno-table-04, policy-2col) and the two refusals.

**REVERTED.** `DocxWriter.java` back to HEAD, engine `658d89848a3cca19`, corpus reconverted
244/244, `benchmarks/gverify` and `benchmarks/gverify-lo` restored from git,
`gverify.py --report` google 28 / libreoffice 75 / refused 0 of 244 both gates,
`regress.py --check` PASS.

## What it proved

1. **The page's own measured flow DOES separate the refusing page** — the one quantity no box
   predicate had. Prakashan page 10 (15252 tw at HEAD, 17446 with the hoist, budget 16836) is
   cleared in Google by the fallback.
2. **It does not clear 330 or magazine**, and both are refused at the arm's own bytes. They are
   refused at EVERY arm that hoists them (attempts 8, 9, 10), so the refusal there is not the
   page overrunning its flow budget: their hoisted lines are re-anchored by `flowFromBox`'s
   pitch-gap branch (measured by agent `25DAAHFD`: 330 gap 164.6 pt, magazine 197.9 pt), so the
   page's flow never crosses the budget and the test never fires — yet Google lays a second page.
3. **The loss set is down from 7 documents (attempt 6) to 2**, so the page-fit fallback removes
   most of the collateral damage as well as one of the two refusals.
4. **A refused Google document is not necessarily refused in LibreOffice and the reverse**:
   Prakashan is 10 pages in Google and 11 in LO at the same bytes. Google is primary and both
   gates must read 0, so the arm still fails.

## Row status

`defect-group-big:chars-missing` reaches **10 of 10 attempts** — the kind's limit — with no
landed change. Attempts 1–10 covered: the row-mate claim (1), the ungated gap-cap at two doses
(2), the band-row-gated gap-cap (3), the scoped txbx hoist (4), the in-place hoist flush (5),
the hoisted run's own rPr (6), the page-slack guard (7), the single-line box scope (8), the
per-line placement withhold (9) and this page-fit fallback (10). The row is SKIPPED at its limit.

## Subagent (1 this run)

`25DAAHFD` — `FINDINGS/26DEC-agent-HOIST-REFUSER-DISCRIMINATOR-26DEC-agent.md` (branch
`fixer-agent-hoist10`): measured the boxes left anchored on the three refusers (330: 1, magazine:
33, Prakashan: 173), showed 330 and magazine are byte-identical between the attempt-6 and
attempt-7 arms, showed Prakashan page 10 is 15252 → 17446 tw against a 16836 budget (this is
what the page-fit test was built on), and brute-forced 10 features × 2 signs × all pairs over
202 leftover boxes vs 13 gainer boxes: no predicate separates them (peak 0.967, and the top
feature fires on a gainer).
