# The page's unpaid pinned cell growth is the one line over - and the rewrite must pay something

**11 Dec 2026, fixer run. Measured in the engine's own model and then through Drive, on the
documents it reaches.**

## What was known before this run

The page-count class was handed over with two facts, both from the 11 Dec relay:

* the surplus sheet on `370_offer_letter` carries **one line**, not a page: page 1 ends at
  y = 839.4 of 841.9, page 2 holds one block at y = 75.3;
* the engine already has the construct that answers Google's line box
  (`w:line="240" w:lineRule="auto"`, `-Dp2w.lineRule=auto`), and it is already **scoped to the
  page**: `ctx.autoPage` rewrites only a page whose own sum crosses the sheet once Google's line
  excess is charged (`googleExtraTw`).

So the question was not "which construct" but **"why does the page test say this page fits when
Google answers with two sheets"**.

## The measurement that answers it

A `-Dp2w.debugBudget=1` line was added at the page test (kept, gated, prints nothing by default).
On `370_offer_letter`:

    BUDGET written=11929 flow=12073 extra=4585 pinned=757 cellGrow=1701 budget=16836

| term | twips | pt |
|---|---:|---:|
| the page as written | 11929 | 596.5 |
| Google's flow line excess, already charged | 4585 | 229.3 |
| **pinned cell growth, NOT charged** | **757** | **37.9** |
| the sheet | 16836 | 841.8 |

`11929 + 4585 = 16514` - **322 twips of slack**, so the page was written as it stood.
`16514 + 757 = 17271` is **435 twips (21.75 pt) over the sheet**. That is the one line on page 2,
to the twip, from the engine's own arithmetic.

`cellGrowPinnedTw` is the part of a table's Google growth a row's own `w:trHeight` cannot absorb.
It is charged by the footer shave but **not by the page test**, so a page that overruns only
through its table is never rewritten.

## The change

Two clauses, both scoped so that no page that fits today moves:

1. **The test charges what the shave did not pay.** `cellUnpaidTw = cellPinnedTw - cellPaidTw` joins
   the rewrite condition. Zero whenever the shave paid in full or the page has no pinned growth
   (`0` on `324_loan_amortisation_schedule`'s 246 rows).
2. **A rewrite that does not raise the writer's own height is taken back.** The rewrite exists to
   make the model describe a page Google lays TALLER. If its own sum comes out *shorter* than the
   exact page it replaced, it moved bytes and paid no debt - so the exact page is restored. This
   fires only on pages the pinned term itself reached (`pinnedOnlyRewrite`), never on a page the
   pre-existing arm already rewrote.

## What each clause is measured on

Through Drive (`probe-docx.sh`), on the tree engine, page counts read off the exported PDF:

| document | exact | auto | model delta | Google before | Google after |
|---|---:|---:|---:|:--|:--|
| `370_offer_letter` | 11929 | 12022 | **+93** | 2 pages | **1** (45/47) |
| `344_customs_declaration` | 14971 | 15578 | **+607** | 2 pages | **1** (42/47) |
| `76_devanagari_table` | 12447 | 12265 | **-182** | 1 page, 44/47 - **already correct** | would be rewritten; costs it 12.47 -> 58.83 on the LO leg |

Clause 2 is what clause 1 needs: the three documents are not separable by any threshold on slack,
pinned growth or their ratio, but they are separable by **the sign of the model delta**. The one
that went backwards is the one that paid nothing.

`52_one_cm_margin_wide_body` also clears (1 page, source 1).

## Result on the primary renderer, all 26 refusals re-measured through Drive

    3 cleared     344_customs_declaration, 370_offer_letter, 52_one_cm_margin_wide_body
    23 still refused
    0 new          13 of 13 previously-clean documents still match their source page count

Google refusals on the tree engine: **26 -> 23**. The other 23 are not this mechanism - they
carry no table growth the row cannot absorb, so the test still reads "fits" and the construct
that would answer them is the flow line box, which this pipeline has measured and refused four
ways (see the 11 Dec reports).

## LibreOffice, full corpus, 243 scored

    rank.py        OK: no regressions against baseline
    regress.py     PASS - nothing got worse in both formats, google-safe no spread

One document moves: `344_customs_declaration` 0.98 -> 2.07. It is `page_count_refused` in Google,
so the debt ratchet judges it in the page-count class ("a document that drew the wrong number of
pages cannot be compared line by line, and it is a defect, not a pass") - the same rule the tree
already applies to four other rows. Its Google page count is now right and it scores 42/47.

## What would overturn this

A page where the pinned growth crosses the sheet, the rewrite raises the model height, and Google
still answers with the source page count - that page would be a rewrite that paid and did not help.
None of the 23 remaining refusals is one: they do not reach the test at all.
