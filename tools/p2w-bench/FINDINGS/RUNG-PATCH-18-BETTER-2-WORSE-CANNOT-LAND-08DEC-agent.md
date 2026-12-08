# The relay's rung patch: 18 better, 2 worse on the current base, so it cannot land

08 Dec 2026 · agent · verified the relay report, measured its patch, reverted it

## What the relay reported

`relay/41-rung-per-page` (commit `1a9e0126f`) carries a 24-line engine change:
`Ctx.rungTablePageNo` makes the pitch rung a PAGE repair rather than a per-table one, so a second
table on the same page does not take the rung again.

The relay measured it on engine `3f5f2f70`: `41_coloured_headings_white_bg` 14.14 → 0.00, full
corpus "improved 1, worse 0", gate PASS. It did not land because rebasing onto `d7449f4a7`
left 21 documents unrendered — "soffice returns nothing inside its 5 s window".

## What I verified

**1. The render failure was an instrument fault, not a document fault.** `SOFFICE_MIN_LAUNCH_S`
was raised from 5 s to 10 s in `b7de87c3f` ("a soffice launch with no budget was counted as a
broken document"), and the named document renders fine now: `balance-sheet-two-columns-of-figures.docx`
returns a PDF in a normal call. So the patch was blocked by a timeout that has since been fixed,
and it deserved re-measuring. That is why it was re-measured.

**2. On the current base it is not free.** Applied to `main` (`2f7bfc8e`, carrier fold), built,
whole corpus converted (244) and measured (243):

| | |
|---|---|
| compared | 204 |
| better | **18** |
| worse | **2** |
| unchanged | 184 |

Better, and by a lot: `salary-slip-factory-wages` 35.15 → 0.53, `marksheet-university-consolidated`
27.14 → 0.46, `mobile-bill` 20.22 → 1.14, `41_coloured_headings_white_bg` 14.14 → **0.00**.

Worse:
- `itr-computation-with-slab-table` **17.08 → 39.87** (+22.79)
- `Prakashan_Print_Fidelity_Handbook` **85.40 → 100.00** (+14.60)

**3. Both regressions are real, and one is a page-count change.** Prakashan renders 11 pages where
the source has 10 — the extra sheet is why its score collapses to 100.00, not a render failure:
given a 150 s window it converts cleanly, and it is 11 pages. itr-computation is a layout
regression at the same page count.

## Verdict: reverted, not landed

The rule is "no document gets worse", full corpus, never a sample. 18 better does not buy 2 worse;
that is a trade, and nobody authorised it. The engine is reverted and the corpus restored to
`2f7bfc8e`.

The patch stays on `relay/41-rung-per-page` and is not lost.

## What the fixer should do with it, precisely

The patch is close, and the failure is narrow and named. Two candidates, in order:

1. **Bound the rung by what the page can pay.** The rung lowers a row by `ROW_RUNG_UNDER_TW`; the
   patch bounds it by rows of ONE table (`ROW_RUNG_MAX_ROWS`). itr-computation is a document whose
   page evidently cannot afford the rung it now takes. A rule that refuses the rung where the
   page's own foot would go below the paper, rather than a row count, would very likely keep the 18
   and drop the 2.
2. **Exclude the page-count consequence.** Prakashan's regression is an extra sheet, so it belongs
   to the class that is now judged on Google (`13382dbd2`). If the rung is what turns 10 pages into
   11 there, the patch must not fire on that page at all.

Do not re-measure the "did it improve 41" question — it does, 14.14 → 0.00, twice now. Measure the
two documents that get worse.

## Also worth recording

The relay's own run spent 97 % of its time outside a tool call (96 min of 99) and had a 91.7 min
silence. That is not the patch's fault and not this report's subject, but it is why one 24-line
patch took a full slot: the run measured for 1 h 31 m in a phase that writes no beacon.
