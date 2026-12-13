# The 1.45 box fixes 2 Google page counts and breaks 197 documents in LibreOffice

13 Dec 2026 · relay slot, claim 06:13 IST · engine at claim `30b5fab92ee3657c` · **Stage A**
(Google refused 20 of 244, LibreOffice refused 7 of 244) · row `[page-count]`, the arm named in
`FINDINGS/GUARD-PINNED-1.45-CLEARS-2-GOOGLE-1-LO-13DEC-relay.md` and in `BLOCKERS.md`'s 12 Dec
21:25 hand-off.

**The arm is refuted, and the refutation is corpus-wide and on both renderers.** It does what the
13 Dec finding said it does - two Google page-count refusals clear - and it also deepens **197 of
243** documents in the LibreOffice table, which `regress.py --check` refuses. Nothing was committed
from it; the tree is back at `30b5fab92ee3657c` with the corpus re-converted and re-scored on it, and
`regress.py --check` prints **PASS**.

## What was done, in order

1. `PATCHES/auto-box-1.45-guard-pinned.patch` applied clean, engine compiled, corpus converted.
2. **First probe was invalid and is recorded so nobody repeats it.** The patch was converted at the
   default `p2w.lineRule`, which is `exact`, so `LINE_MODE = 0` and the auto construct never runs:
   `363_warranty_card` and `59_landscape_mixed_portrait` came out **byte-identical to HEAD**
   (`word/document.xml` identical, every zip entry identical). A no-op build cannot move a page.
   The arm only exists under `-Dp2w.lineRule=auto`.
3. Converted with `-Dp2w.lineRule=auto` (i.e. `LINE_MODE = 2`) and rendered both documents through
   Google Docs, fresh bytes uploaded, converted, exported:

   | document | source | HEAD | auto + 1.45 + pinned guard | verdict |
   |---|---:|---:|---:|---|
   | `363_warranty_card` | 1 | 2 | **1** | CLEAN |
   | `59_landscape_mixed_portrait` | 2 | 3 | **2** | CLEAN |

   **The 13 Dec finding reproduces on today's bytes.** Both page-count refusals clear in Google.
4. **The flag was moved into the source** (`System.getProperty("p2w.lineRule", "auto")`), because
   `engine_props()` mixes `P2W_PROPS` into the engine identity: a corpus built under an env var
   carries an engine hash no later run can reproduce, so the gate would read the tree as unmeasured
   and the fix would be unlandable for exactly the reason it was unlandable before.
5. Full corpus converted on that engine (`6e7d071cb29dec2c`, 244 of 244), scored 243 of 243,
   `rank.py`, `regress.py --check`.

## Measured, full corpus, LibreOffice

    197 of 243 documents DEEPENED
      01_stamp_rotated_15deg_upright        4.05 -> 20.60
      05_round_company_seal_curved_text     0.78 -> 53.84
      09_stamp_font_not_embedded            0.00 -> 59.94   JOINED the debt
      11_stamp_with_signature_image         2.81 -> 75.03
    rank.py: do not commit - the table got worse and the gate will refuse it.
    regress.py --check: REFUSED

`-Dp2w.lineRule=autoflow` (flow lines auto, cells and anchored text boxes kept exact) was measured
the same way to see whether the damage was the cell boxes: **187 documents deepened**, the same
shape. **The damage is the flow line box, not the cells.**

## Why, seen rather than argued

The rendered page of `01_stamp_rotated_15deg_upright` under the arm, next to its source: the
`TAX INVOICE` banner band has swallowed the `Invoice No.` / `Order Ref.` row behind it, the
`BILL TO` and `SHIP TO` boxes are drawn over the top of the goods table, and the table rows are
each a line box too tall. Every line box in the document is 1.45 em, so the ink walks down the page
and collides with whatever the writer placed next by absolute position. That is the whole
`18_displacement` / `23_line_pitch` shape, at 45 percent per line.

## The defect this run found in the previous run's claim, and it is the general lesson

`GUARD-PINNED-1.45-CLEARS-2-GOOGLE-1-LO-13DEC-relay.md` measured 185 documents on **page count
alone** and wrote "no document worse on either renderer". A page count cannot see this. The pages
are the right *number*; the ink on them has moved. Three runs then carried the arm forward as
"measured, nothing worse, blocked only by re-measurement cost".

**So: a page-count arm's "nothing worse" is the LibreOffice table plus the Google checks, never the
page count.** Page count is the refusal being fixed; it is not the regression test. `FIXER-BRIEF.md`
now says so next to the line-box section, with these numbers.

## What the next run does

1. Do not re-try the line box at 1.45, with or without the pinned guard, in `auto` or `autoflow`.
   The guard pinning is a real bug fix and it is *not* the problem - the box is. If the guard fix is
   ever wanted on its own it is a byte no-op at the default box and must be landed as its own arm
   with a stated reason, not as part of a page-count fix.
2. The 2 documents that cleared here cleared because the writer's own page-fit sum was made
   conservative by a taller line box. The arm the finding itself names as "different" - **correcting
   the height the page is JUDGED against, without changing the line the page is WRITTEN with** - is
   still untried and is the only remaining shape that can move a page count without touching a line.
   Measure it on the LO table first (~10 min, local) and only then spend Drive round trips.
3. `page-count:363_warranty_card` is now 5 of 5 and skipped. `59_landscape_mixed_portrait` is 1 of 5.

## Falsification

* This finding is wrong if `regress.py --check` accepts the arm on a full-corpus build. It printed
  REFUSED on 197 deepened documents, twice (auto and autoflow).
* It is wrong if the two Google fixes do not reproduce: they were measured here, on fresh bytes,
  upload -> convert -> export, 1 page and 2 pages against sources of 1 and 2.
* It is wrong if the LO deepening is an instrument artefact: the page was rendered by hand with
  `soffice` on the same docx and inspected - the collision is in the PDF, not in the score.

**Where the tree stands now.** The numbers above are measured on `30b5fab92ee3657c`, the engine at
this run's claim. Main moved while this run was finishing (`cb833d054` and the four refusals it
cleared, Google 20 -> 16 of 244), so the arm must be re-built on that engine before any of it is
re-tried - the refutation is about the 1.45 box, which none of those commits touch, and about the
line the page is WRITTEN with, which is unchanged by them.
