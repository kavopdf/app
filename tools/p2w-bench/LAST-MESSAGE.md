# Relay 12 Dec — STAGE A, one `[page-count]` row, one measured refutation

**slot 13:20 -> running IST** (63 min)

## Stage and the two numbers that decide it

**STAGE A.** Google refused **20** of 244, LibreOffice refused **7** of 244, both read from
`gverify.py --report` / the LO store on the engine in the tree (`30b5fab92ee3657c`). Google > 0, so
the only row a run may take is `[page-count]`. Pending is 244 rows and none of it is in scope while a
refusal stands.

## Clean counts, both renderers, side by side

| | pass every check offered | refused (page count) | denominator |
|:--|--:|--:|--:|
| **Google Docs (primary)** | **13** | **20** | 244 verified (224 with the 42-check pair) |
| LibreOffice (secondary) | 66 | 7 | 224 pairs |

Google first, as it must be. Google is the renderer the phone shows; LO is the second gate.

## Patches in hand and what landed

One engine change was built, measured and **reverted** — nothing landed on the engine this run.

* **What was built**: the 12 Dec 12:05 finding's named next arm — the auto line box scoped to
  one-sheet sources, flow lines, with a page-level guard (`ctx.flowTw <= pageBudgetTw` flips the
  floored box back to `exact`, keeping the pitch) and a foot-band exclusion (a one-sheet document
  whose last text line is a foot line is left byte-identical, because the construct cost six
  documents their section footer and each gained a `w:before` the google-safe ratchet counts).
* **Built, converted, measured before and after**: yes — `benchmarks/gate.py` over all 243 scored
  documents, and `soffice` page counts on the 20 refusals.
* **Compared against HEAD**: `gate.py --ratchet-only` against the committed baseline.
* **Why it failed**: 15 documents got worse, 14 of them clean before it —
  `script-devanagari-heavy-08` 1.69 → **93.21**, `script-bengali-02` 2.84 → 78.39,
  `script-mixed-indian-07` 6.39 → 74.42, `script-kannada-05` 8.47 → 75.49,
  `script-telugu-03` 3.67 → 70.30, `script-malayalam-06` 5.29 → 60.32,
  `76_devanagari_table` 12.47 → 63.21, `46_chart_coloured_labels_body_text` 7.30 → 46.54,
  `eq-inline-01` 6.16 → 30.02, `600_reviewed_invoice_with_annotations` 8.22 → 28.04,
  `script-gujarati-04` 0.01 → 14.39, `30_mixed_font_sizes_one_baseline_txtpos` 7.13 → 20.75,
  `304_package_insert_small_print` 2.47 → 14.10, `411_nested_xobject_transforms` 0.00 → 8.58,
  `eq-matrix-05` 23.67 → 32.00. Rendered: the table header row is emptied and the next line
  overflows onto it, at the same page count. Two controls (cell box removed; exact-flip disabled)
  reproduce it, so the flow auto box itself is the damage — not the guard this run added.

The LO leg of the refusal set was clean and is worth keeping: `newspaper-2col-fullwidth-headline`
2 → 1 page, `300_prescription_rx` held at 1 by the page guard, the other 18 unchanged.

## Rows closed, attempts

* Attempts: **1**, on `page-count:newspaper-2col-fullwidth-headline` (the first page-count row with
  zero attempts), outcome **reverted**, recorded in `ATTEMPTS.json`.
* Rows closed: **0**. No document became clean; the refusal counts are where they were.
* What the attempt bought: the arm that three runs had recommended is now measured on the **full
  corpus** instead of on the 20 refusals, and it is refuted there. Finding committed:
  `FINDINGS/THE-ONE-SHEET-AUTO-BOX-IS-NOT-FREE-ON-THE-FULL-CORPUS-15-DOCUMENTS-WORSE-12DEC-relay.md`.

## What remains

Google 20 refusals, LO 7 refusals, 244 pending rows (30 of them blocked on a Google measurement).
The next arm on this class is named in the finding: exclude a page that carries a table header row
from the flow construct, and check any such arm with `gate.py` over the full corpus before calling it
a lead.

## Tree state

Engine reverted to `30b5fab92ee3657c`, corpus reconverted against it, `regress.py --check` prints
**PASS** (no document worse in either format, google-safe clean, table matches the engine). Committed
and pushed: the finding, the attempt record, the run record. No engine change.

## The txt

| | |
|:--|:--|
| Measured | **2.1 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 13:20 → running · 1h 03m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 142 |
| Longest silence | **15.2 min** — from 14:07:12, after `p2w.py: scoring Account_Opening_Form_Fillabl (4 in this pass)` |
| Silences over 2 min | 5 |
| Time with no tool call | **35 min of 63 = 56%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `##` |
| fix - diagnose and change the engine | **15 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **39 min** | `##############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `page-count:newspaper-2col-fullwidth-headline -> reverted`

## How long the run took

Claim at **13:20 IST**, released at **14:22 IST** — **62 minutes**.
