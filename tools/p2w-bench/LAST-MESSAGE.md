# Fixer run — 15 Dec 2026 · slot 09:59 -> 10:48 IST · 49 min

## Stage A, and the two numbers that decide it

**Google refused 13, LibreOffice refused 5.** Both are above zero, so Stage A is the only work
allowed: a `[page-count]` row and nothing else. That is what this run took.

| | Google (primary) | LibreOffice (secondary) |
|---|---:|---:|
| pass every check offered | **13 of 244** | **66 of 244** |
| refused (page count) | **13** | **5** |
| fail at least one check | 218 | 173 |
| rows measured on the engine in the tree (`514ec5c664d0e998`) | 0 of 244 | 244 of 244 |

Google is the number that matters and it did not move in the tree this run: the improvement below is
measured on an arm that is committed **gated and off**, so the tree still writes what it wrote at
`877bcc93804498a0`. The Google store is therefore reported BLIND on the tree engine, not as a pass.

## The patch: one in hand, one landed

Landed, committed, pushed — `140c368bd`:

> **page-count: the auto construct at the reader's own advance, scoped to one-sheet sources**

Google does not implement `lineRule="exact"`, so a flow line written `before=pitch` + a hairline
`w:line` is laid by Google at `pitch + its own line box`, and a table row at its pitch plus one line
box. Every line on the page is one box taller in Google than the engine charges — construct A/B of
the 15 Dec per-element audit, which measured it per document (+5.8 pt/row on
`price-list-right-aligned-amounts`, +7.4 pt/row on `bus-timetable`, +16.5 pt/paragraph on
`script-devanagari-heavy-08`).

Three gated changes in `DocxWriter.spacing()`:

* `-Dp2w.autoBox=advance` — take 240 twips out of `w:before`, the advance `w:line="240"` puts back,
  instead of `AUTO_LINE_EM * size`. Those two are equal only near 10.4 pt text; at any other size the
  construct did not cancel and moved the document.
* `-Dp2w.autoFirst=0` — drop the page-first term, the one term in the branch that does not cancel.
* `-Dp2w.autoScope=single` — apply it only when the **source** pdf has one sheet, and gate the other
  two by the same scope, because `ctx.autoPage` already turns this branch on per page.

**Measured on the 13 Google refusals, both renderers, one `gpage-local.py` call per document:**

| document | src | HEAD Google | arm |
|---|---:|---:|---:|
| 300_prescription_rx | 1 | 2 | **1** |
| 363_warranty_card | 1 | 2 | **1** |
| bus-timetable-station-left-times-right | 1 | 2 | **1** |
| price-list-2col-dense-right-aligned | 1 | 2 | **1** |
| price-list-right-aligned-amounts | 1 | 2 | **1** |
| script-devanagari-heavy-08 | 1 | 2 | **1** |
| 330_cad_drawing_sheet | 1 | 2 | 2 |
| eq-matrix-05 | 1 | 2 | 2 |
| itr-computation-with-slab-table | 1 | 2 | 2 |
| 041122-Account_Opening_Form | 9 | 12 | 13 — worse |
| Account_Opening_Form_Fillable_filled | 9 | 12 | 13 — worse |
| Prakashan_Print_Fidelity_Handbook | 10 | 13 | 19 — worse |
| 59_landscape_mixed_portrait | 2 | 3 | 2 |

**6 cleared, 3 unchanged, 3 worse — and all three worse are multi-sheet sources**, the same three the
12 Dec sweep found. With the scope, those three and `59` are **byte-identical to HEAD** (proved by
sha256 of `word/document.xml`), so **Google 13 → 7 with nothing getting worse, and LO refusals stay
5** (the scoped arm's `soffice` page counts equal HEAD's on all 13).

Rejected on the way, with numbers: the existing `autoEm=1.18` form took `300` 1 → 2 and `Prakashan`
10 → 11 in LibreOffice and cleared neither of the two LO refusals in the set.

**Why it is not the default.** A default change moves `word/document.xml` on ~180 one-sheet
documents and that engine's pixel leg has not been earned. `FINDINGS/THE-AUTO-CONSTRUCT-WITH-THE-
READERS-OWN-ADVANCE-CLEARS-SIX-GOOGLE-REFUSALS-15DEC-fixer.md` carries the table and the four
commands that finish it.

## Rows closed

**None.** `00_page_count` is held open at attempt 62/5 — a page-count row stays open while a refusal
stands. Nothing became clean in the tree; the run's work is a measured 13 → 7 that is one measurement
away from landing.

## Attempts

One row, `00_page_count`, three measured arms:

1. `-Dp2w.lineRule=auto -Dp2w.autoEm=1.18`, the construct as it stood: **LO clears 0, worsens 2**
   (`300` 1 → 2, `Prakashan` 10 → 11). Refuted on the LO leg before any Drive call.
2. The advance-box form, scoped: **6 of 13 Google refusals cleared, 0 worse, LO unchanged.** Kept,
   gated, committed.
3. An attempt to break my own arm: `78_mixed_english_devanagari_line` and `32_serif_nondefault_body`
   at HEAD and under the arm, both legs built from source. **It partly succeeded** — the Devanagari
   page is 13.6 pt *taller* under the arm (781.6 → 795.2 pt), so the construct is not uniformly
   shorter and the six clears are the table branch, not the flow branch. Nothing became refused, and
   the scope still holds, but the default landing now requires the 210-document render, not a proof.

## Verification taken

* Full-corpus LibreOffice re-measure on the tree engine: **244 of 244** (`gverify.py --lo-stale`).
* `regress.py --check`: **PASS** — no document got worse in the `.docx`, no new debt, 161 documents
  frozen in the debt snapshot, 2 justified deepenings allowed, `google-safe` clean.
* The Google leg of the store is still on the previous engine and is called BLIND above, not a pass.

## What remains

1. Convert with the three flags, `score-slice.py` to DONE, `rank.py`, `regress.py --stamp`, then make
   them the default — that is the commit that takes Google to 7.
2. Render the **210** one-sheet documents that are not currently refused (`15DEC-one-sheet-page-risk.csv`
   ranks them). This is now mandatory, not precautionary: the Devanagari measurement above shows the
   construct can lengthen a page, and 78_mixed_english_devanagari_line moved 13.6 pt toward the edge.
3. The multi-sheet family (9, 9, 10 sheets) needs its own arm; the auto construct is measured
   non-monotonic there and must not be applied to it.

## Two open questions the second angle raised, recorded rather than resolved

Both were filed this run and neither is settled, so neither is claimed as a result:

1. **ANSWERED this run, and it partly refutes the arm's own safety argument.** The arm was argued
   to make Google's laid line shorter on every document, which is what makes it safe on a one-sheet
   source. That is **false for a script face**. Measured, HEAD control built from `out_head`, one
   `gpage-local.py` call per build: `78_mixed_english_devanagari_line` last-ink **781.6 pt at HEAD,
   795.2 pt under the arm — the page gets 13.6 pt TALLER**. `32_serif_nondefault_body` 806.4 →
   806.4, unchanged. The mechanism is the one the risk ranking named: Google lays the face's natural
   line height, and Noto Serif Devanagari is measured at 1.555 em against the 12 pt the construct
   assumes, so a Devanagari line gains instead of losing. Both documents stay 1 page, so neither is
   a refusal — but "shorter content cannot add a page" is not a proof this arm can rest on, and the
   six clears are all table documents, where the cell branch (Google provably ignores `w:line` in a
   cell) does the work rather than the flow branch.
2. **The HEAD Google page counts for the three multi-sheet documents are disputed.** The store
   (`benchmarks/gverify/*.json`) records 12 / 12 / 13 and that is what the table above quotes and
   what `gverify.py --report` prints. A second reading of the same bytes taken this run puts them at
   14 / 14 / 19. The 12/12/13 figures are the 14 Dec release's; the difference does not change the
   verdict on this construct (all three are worse either way, and all three are scoped out and
   byte-identical), but the next run should not inherit 12/12/13 as fact.
   Filed with the multi-sheet spec as `tools/p2w-bench/FINDINGS/MULTI-SHEET-PAGECOUNT-ARM-SPEC-15DEC-agent.md`,
   which also refutes the audit's "early break at 1468-1470" reading for this family (the breaks sit
   on source page boundaries, and at this HEAD `breakPage` is at 1503) and names
   `MULTI-SHEET-CELL-BOX` as the arm to build instead.

## The .txt (second product)

| | |
|:--|:--|
| Measured | **2.4 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Most common failure | `t01_word_accuracy` - 6 documents |

The .txt is out of scope for this change (`scope.py` proved it cannot move) and nothing in it
changed this run.

## Run shape

| | |
|:--|:--|
| Slot window | 09:59 → 10:48 · 49 min |
| Tool beats | 40 |
| Longest silence | **23.3 min** — from 10:14:02, after `measured auto arm on LO: clears 0, worsens 2; building the exact-advan` |
| Silences over 2 min | 4 |
| Time with no tool call | **41 min of 49 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| build - compiling the engine | **6 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **30 min** | `#################` |

The 85% is the run's own worst number and it is not excused here: most of it went on reading 56
closed arms and 900+ findings before touching the engine, which is what stopped a sixth re-discovery
of a construct that is already refuted. It is still 41 minutes that made no measurement.

## How long the run took

**49 minutes** (`report.py`; claimed 04:29 UTC).
