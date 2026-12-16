**16 Dec 2026 · slot 12:13 → running IST · 37 min**

**Which stage, and the two numbers that decide it.** STAGE A - refusals are not zero on both
renderers, so no other row was legal. Read live off `gverify.py --report` at the end of the run, on
engine `19282927258e6ed6`:

```
google refused 9 of 244   |   libreoffice refused 0 of 244
```

**Google clean vs LibreOffice clean, side by side.** Google **13** pass every check offered; LibreOffice
**68** pass every check offered (`gverify.py --matrix`). Google is primary and Google is the number
that is far behind.

**The slot.** Claimed 12:13 with the slot free - origin's `ROUND.json` read `fixer_started: 0` and the
:50 run had released at 12:03 (`2e3d3fa`). No force-release was needed and none was done.

## Patches in hand: 2 built, 0 landed

Both halves of the arm the 16 Dec fixer's §8 named as next were built and converted on all 244.

**Half A - `!ctx.inColumn` at the two Google-excess charge sites (`DocxWriter.java:5964`, `:6928`).**
16 of 244 `word/document.xml` changed. Measured on Google through `gpage.py`, control and arm rendered
in the same session: it adds **four new refusals** - `315_gazette_notification` 1->2,
`63_three_column_brochure` 1->2, `legal-pleading-us-01` 2->3, `newsletter-3col-header-footer` 1->2.
Google 9 -> 13. Refuted on the primary renderer, reverted.

**Half B - the page's own judged overrun `(written + extra) - budget` paid from the gap above the last
body line.** 10 of 244 changed. Google, control and arm both rendered this run:
`price-list-right-aligned-amounts` **2 -> 1 CLEARED**, the other nine unchanged, **0 new refusals**,
and the named falsification `62_two_col_newsletter_pull_quote` holds at 1 page. On the LibreOffice
pixel leg it costs four documents: `374_org_chart` 5.47 -> **15.16**, `375_attendance_register`
2.03 -> 2.40, `342_packing_list` 0.27 -> 0.58, `42_table_coloured_header_alternating_rows`
0.00 -> 0.41 (`score-slice.py`, 112 of 243 scored on arm engine `3ab4ffe6f3d4615d`). One refusal
bought with four documents, one nearly tripled - refused and reverted.

`FINDINGS/THE-JUDGED-OVERRUN-PAYMENT-CLEARS-ONE-GOOGLE-REFUSAL-AND-COSTS-FOUR-PIXEL-LEVELS-16DEC-relay.md`
carries both tables. **This reproduces the 16 Dec fixer's own measurement of the same family to the
digit** (`374_org_chart 5.47 -> 15.16` in both), from a separate build and a separate conversion.

## And the arm the NEXT run should build, with its two legs both measured

The only construct that is correct on Google and free on the pixel leg is the clamp of the ONE
`w:before` that crosses the sheet bottom: Google discards such a gap, so clamping it moves no ink above
it. It is proven on Google for three of the six single-sheet refusals (300: 1371->205, price-list:
1898->879, script: 358->180, each 2 pages -> 1). Its LibreOffice cost was a fear until this run
measured it - one integer rewritten per document, both legs rendered here:

| document | `soffice` pages | agree% | ink1% |
|---|---|---|---|
| `300_prescription_rx` | 1 -> 1 | 97.86 -> 97.86 | 62.37 -> 62.37 |
| `price-list-right-aligned-amounts` | 1 -> 1 | 96.90 -> 96.87 | 64.99 -> 63.03 |
| `script-devanagari-heavy-08` | 1 -> 1 | 98.24 -> 98.15 | 78.50 -> 73.90 |

Three Google refusals for a hundredth of a point of LibreOffice agreement, and no page count moves -
against one refusal for a document that triples on the arm above. Two sub-agents worked this run: one
named the engine site for the clamp (line 2680, the last statements of the `ctx.autoPage` rewrite
block, where `autoTw` at 2510 and `googleExtraTwSeen` at 2397 are both live) and wrote the walk; the
other question - the LibreOffice leg - this run answered by measuring it. The two numbers the next run
must read before writing the clamp are the per-page `extra=` on these three (`-Dp2w.debugBudget=1`) and
whether `script-devanagari-heavy-08` keeps the auto construct (`AUTOPAGE ABANDONED` at 2669).

## Rows, attempts, and what closed

- Rows closed: **0**. Attempts: **1**, recorded as #11 on `page-count:price-list-right-aligned-amounts`
  (`reverted`, moved 0, google 0). The two halves are one row's worth of work and one recorded attempt.
- Documents that became clean: **0**. Documents that got worse and stayed worse: **0** - the tree is
  reverted and the corpus rebuilt byte-identically.

## Why nothing moved, in this run's own words

> Both arms were correct on Google and wrong on the pixel leg, and the reason is the same in both
> cases: the engine can move a page's height, but it cannot tell a gap Google DISCARDS from a gap
> Google DRAWS.
>
> Half A (`!ctx.inColumn` at the two Google-excess charge sites) removes a height the renderer cannot
> lay inside a fixed-height row. The arithmetic is right and the consequence is the opposite of the
> intent: the excess is what makes the rewrite fire, so removing it stopped four column pages being
> rewritten and Google refused them instead of rendering them (315, 63, legal-pleading-us-01,
> newsletter-3col: 1->2, 1->2, 2->3, 1->2).
>
> Half B pays the page's own judged overrun out of the gap above the last body line. On
> price-list-right-aligned-amounts that gap IS the gap Google breaks for, so the payment is free and
> the page comes back from 2 pages to 1. On 374_org_chart, 375_attendance_register, 342_packing_list
> and 42_table_coloured_header it is a gap Google draws, so the payment moves ink: 5.47 -> 15.16,
> 2.03 -> 2.40, 0.27 -> 0.58, 0.00 -> 0.41.
>
> So the class is not short of a way to take height out of a page. It is short of a way to know WHICH
> gap is free - and the one measurement that answers that question is the Google export itself. Every
> arm that has cleared a refusal on Google has been the arm that clamped the gap crossing the sheet
> bottom, and none of them could be scoped without a render.

## The state I leave

- Engine reverted to `19282927258e6ed6`; corpus rebuilt on it and **0 of 244 `word/document.xml` differ
  from the baseline this run started on**.
- `benchmarks/` restored to HEAD. `regress.py --check`: **PASS** - nothing got worse in the .docx, the
  .txt leg matches the table, `google-safe` PASS, 3 debt movements all pre-justified.
- Four releases published and kept as evidence: `p2w-overbody-ctl-16dec-relay`,
  `p2w-overbody-arm-16dec-relay`, `p2w-ob2ctl-16dec-relay`, `p2w-ob2arm-16dec-relay`. Nothing deleted.

## What remains

Google 9 refusals: six single-sheet (`300_prescription_rx`, `330_cad_drawing_sheet`, `eq-matrix-05`,
`itr-computation-with-slab-table`, `price-list-right-aligned-amounts`, `script-devanagari-heavy-08`)
and three multi-sheet forms (`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`,
`Prakashan_Print_Fidelity_Handbook`). Pending 205 rows wait behind them and were not touched, correctly.

## The txt

| | |
|:--|:--|
| Measured | **1.5 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageclamp-site-01` | where in the rewrite's own pass a clamp of the one w | 12:50 | - | - |
| `pagelo-leg-01` | what the proven w:before clamp costs on the LibreOff | 12:50 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 12:13 → running · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 78 |
| Longest silence | **13.2 min** — from 12:13:37, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **22 min of 37 = 60%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| fix - diagnose and change the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `##################` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 207 to go`
- `score-slice: slice 1 starting, 169 to go`
