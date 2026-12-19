# The foot band is pulled up by a growth the renderer never applies — root cause pinned to the twip on six documents, the fix measured (8 clean gained) and REVERTED (2 regressed)

**19 Dec 2026, fixer slot 17:27–19:00 UTC · engine `76ea28c21e01ef34` · full corpus, both renderers**

## Why this file exists

`18_displacement` is the whole job. Measured this run on the engine in the tree, over all 244:

    Google     : 13 of 244 pass every check offered; 217 fail 18_displacement; 49 fail it and NOTHING else
    LibreOffice: 62 of 244 pass every check offered; 147 fail 18_displacement; 50 fail it and NOTHING else

There is no second check within an order of magnitude of that. A class that is worth 46-50 clean
documents is the only thing worth a slot, and 99 of those documents fail it on one band of the page.

## The measurement: the foot band is out by exactly the charge the engine invented for it

`table-with-no-header-row`, one page, source A4. The body is placed to a median **0.5 pt**. The two
foot-band runs — `Vehicle log sheet · MH-12-KT-4471 · October 2026` and `Page 1 of 1` — are
**215.67 pt too high** in the LibreOffice store, and the Google store says the same thing in its own
numbers (**−186.89 pt** on the band against a body 11.1 pt low). Source y **816.4** of an 841.9 pt
sheet; render y **600.7**.

The document declares no footer part at all. The band is a body paragraph whose emitted gap is

    <w:spacing w:before="98" .../>           4.9 pt, where the page drew 225.5 pt

`-Dp2w.debugFlow=1 -Dp2w.debugBudget=1` on the tree engine, same document:

    BUDGET written=16310 flow=16590 extra=1003 pinned=228 cellGrow=4264 budget=16836
    FOOTERGAP grow=4264 gave=4264 auto=12216 budget=16836

`cellGrowTw` is 4264 twips = **213.2 pt**, and `FOOTERGAP` gave **all 4264 of it** out of the band's
gap. 213.2 pt against a measured 215.67 pt. That is not a trend, it is the same number.

The same trace on six more documents, against the foot band's own measured displacement in the
LibreOffice store:

| document | `FOOTERGAP grow` (tw) | twips / 20 | measured band dy (pt) |
|:--|--:|--:|--:|
| `table-with-no-header-row` | 4264 | 213.2 | 215.67 |
| `eway-bill` | 3794 | 189.7 | 194.57 |
| `insurance-policy-schedule` | 3496 | 174.8 | 180.97 |
| `320_balance_sheet_statutory` | 3507 | 175.4 | 175.68 |
| `351_omr_answer_sheet` | 1830 | 91.5 | 100.38 |
| `landscape-page-inside-portrait-document` | 1804 | 90.2 | 91.44 |
| `301_lab_report_panel` | 851 of 2492 | 42.6 | 57.98 |

Seven documents, one mechanism, and the residue in each is the ordinary 1–6 pt drift the body carries.

## Where the 4264 twips comes from, and why it is invented

`DocxWriter.table()` charges, per row, the max over its cells of

    cellLines * googleLineExcessTw(size)      = (1.18 em - hairlinePt(size)) * 20

`googleLineExcessTw` is the excess Google lays over a **hairline** — the arm calibrated on 08 Dec for
cells that declare a hairline with `w:lineRule="exact"`. This document's cells do not declare a
hairline. `table-with-no-header-row` emits, in every one of its 26 rows:

    <w:trHeight w:val="360" w:hRule="atLeast"/>
    <w:spacing w:before="62" w:line="175" w:lineRule="exact"/>

175 twips = 8.75 pt declared, against Google's own 1.18 em box of 8.73 pt at 7.4 pt type. **The
declaration is already the box.** The true growth on this table is zero, and the charge is 161 twips
per row × 26 rows = 4186, plus the wrapped-cell site, = 4264.

So the ledger that decides how much room the page has is inflated by 213 pt, `fitPage()` clamps the
band's gap against that inflated ledger (`room = budgetTw - flowTw`), and `FOOTERGAP` then pays the
invented 213 pt back out of the emitted gap. Two errors, one on top of the other, and the reader sees
the band 215 pt high.

## The fix, built and measured on the whole corpus

The excess belongs over the **declared** line box, not over a hairline:
`growth = max(0, googleBox - max(declared, hairline))`. Patch:
`PATCHES/19DEC-CELL-GROWTH-OVER-THE-DECLARED-LINE-8-CLEAN-2-REGRESSED.patch`.

Full corpus, one build, one conversion of all 244, LibreOffice re-measured for all 244 on the new
engine (`7cf3a397042d4f97`), compared document by document against the pre-run store:

    LibreOffice clean  62 -> 70   (+8)
    page counts changed  0 of 244
    BETTER  11 documents        WORSE  2 documents

    BETTER (check gained -> clean where the total is reached)
      351_omr_answer_sheet                 41/42 -> 42/42
      very-long-single-column-table        45/47 -> 47/47   (18_displacement + 44_header_footer)
      table-with-no-header-row             46/47 -> 47/47
      301_lab_report_panel                 46/47 -> 47/47
      320_balance_sheet_statutory          46/47 -> 47/47
      64_newspaper_uneven_columns_ad_boxes 41/42 -> 42/42
      16_right_aligned_amounts_txtpos      41/42 -> 42/42
      22_invoice_four_columns_txtpos       41/42 -> 42/42
      02_stamp_rotated_15deg_upleft        40/42 -> 41/42
      price-list-2col-dense-right-aligned  40/42 -> 41/42
      price-list-right-aligned-amounts     40/42 -> 41/42

    WORSE
      gst-invoice-3line-items              46/47 -> 45/47   +59_shape_anchor
      Prakashan_Print_Fidelity_Handbook    29/47 -> 28/47   +46_text_crossing_rule

**It is reverted, in this run, under OWNERSHIP §4d.** The user's rule of 19 Dec is absolute — no
regression of any type, no exception for a change that also improves something else — and this change
regresses two documents. The engine source is back at `76ea28c21e01ef34`, the corpus reconverted, and
the LibreOffice half re-measured: **0 of 244 verdicts differ from the pre-run store**, so the +8/−2
above is the change and not the instrument.

## Why the two regress — measured, not guessed

Both regressions are the same arm. `gst-invoice-3line-items` and `Prakashan` are pages the
**pinned-growth rewrite** at `DocxWriter.java:2657` already rewrites. The rewrite re-lays every line
box on the page, so a smaller cell charge changes its output:

    gst-invoice-3line-items   cellGrow 1971 -> 1807, pinned 942 -> 778, AUTOPAGE-FINAL spacing 14968 -> 14874
    Prakashan (page 5)        cellGrow 3918 -> 3754, pinned 418 -> 367

`59_shape_anchor` on `gst-invoice-3line-items` is the interesting one: the stored numbers are
**source 89, render 84, before ok=true, after ok=false**. The aggregate did not move — the verdict is
per page (`anchor_bad_pages`), so a 0.1 pt shift inside one page's budget flipped one page. That is a
real regression with an invisible signature, and it is the second time this class has been reported as
a number that does not describe the thing it is printed against.

A narrower form of the same rule — correct the charge only where the declaration already covers
Google's box, leave the hairline arm untouched everywhere else — was built and measured too. It keeps
5 of the 8 clean wins, drops 5, and makes `Prakashan` **worse** (29/47 -> 27/47, gaining
`01_page_count` and `55_orientation_mix`), because a discontinuous charge across one table is worse
than a uniformly wrong one. It is not saved as a patch: it is a worse shape of the same change.

## What the next attempt should be, and what would overturn this

The regression is confined to **pages the pinned-growth rewrite rewrites**. The clean, principled
scope is therefore not a twip constant but the page's own verdict:

> apply the corrected charge only on a page whose flow crosses the budget **because of** the invented
> charge — i.e. `writtenTw + extraOld > budget` and `writtenTw + extraNew <= budget` — and leave every
> page that overruns for any other reason written to its old bytes.

Every one of the 8 clean wins is such a page (`table-with-no-header-row`: written 16310 + extra 1003 =
17313 against 16836, and the invented 213 pt is the whole of the excess). `gst-invoice-3line-items`
crosses by 2075 twips and `Prakashan`'s page 5 by 0 — both overrun for reasons the correction does not
touch, so both stay byte-identical. That is the arm to build.

What would overturn it: a document that clears the first test and still regresses; or a page-count
refusal anywhere, since this is the ledger that decides page fit and a refusal outranks a clean count.

## What was NOT touched

No detector was loosened, no document exempted, no row of `PROGRESS.md` rewritten, nothing deleted.
`regress.py --check` PASS on the full corpus at the end of the run, with the engine reverted.

---

## The scoped arm was built in the same run, and it is REFUSED too — it leaks a `w:before-any`

The scope named above was implemented and measured end to end on this run's own pod (244 of 244
converted, LibreOffice re-measured on the new engine `90a573e2539b7b20`, compared document by
document against the store at HEAD):

    LibreOffice clean  62 -> 67     6 documents better, 0 documents worse on any of the 42 checks
    238 of 244 documents unchanged on every check

    table-with-no-header-row             46/47 -> 47/47
    very-long-single-column-table        45/47 -> 47/47
    301_lab_report_panel                 46/47 -> 47/47
    320_balance_sheet_statutory          46/47 -> 47/47
    351_omr_answer_sheet                 41/42 -> 42/42
    02_stamp_rotated_15deg_upleft        40/42 -> 41/42

`gst-invoice-3line-items` emits **byte-identical `word/document.xml` to HEAD** under the scope — its
crossing is 2075 twips against a correction of 1807, so it is out of scope by construction — and
`Prakashan` no longer gains `46_text_crossing_rule`. The two regressions of the unscoped form are gone.

**And it is still not landable, for a reason the check table cannot see.** `regress.py --check` prints
**REFUSED** on the `google-safe` ratchet: five documents gain one `w:before-any` each —

    314_tender_rfp_boq 81->82 · 325_demat_holdings_statement 80->81 · 326_itr_computation 69->70
    333_datasheet_spec_tables 139->140 · 381_incident_report_timeline 62->63

None of the five moves on any of the 42 checks in either renderer, and that is exactly why this is
worth writing down: the scope admits pages to the pinned-growth rewrite, the rewrite emits the auto
construct, and the auto construct carries `w:before-any`. `regress.py --check` passes at HEAD, so the
five rises are the change and not a stale mark. A construct Google does not honour spreading to five
pages outranks six documents gaining a check — non-negotiable 4 — and the arm comes out.

### The narrowing that does NOT exist, measured — this corrects the paragraph below it

The obvious next narrowing — "let the corrected charge un-clamp the gap but not decide whether the
page is rewritten" — **cannot work, and the trace says why.** On `table-with-no-header-row` the flow
ledger is **16590 twips before the change and 16590 after it**: the correction does not move `flowTw`
at all, so it never touches `fitPage()`'s gap clamp. What it moves is the **page-fit verdict**:

    before:  FOOTERGAP grow=4264 gave=4264   -> no rewrite; the band's gap is shaved 213 pt
    after:   FOOTERGAP does not fire         -> AUTOPAGE rewrite; spacing 16310 -> 11078

Every one of the six wins comes through the **auto rewrite**, and the auto rewrite is the thing that
emits `w:before-any`. The wins and the leak are one mechanism, not two decisions sharing a charge. So
this family cannot be paid without either (a) making the rewrite stop emitting `w:before-any`, or
(b) making the auto construct something Google honours — both larger changes than this class, and both
of which must be measured on the Google leg before they land.

The honest state of this arm: **a proven root cause, a fix that pays 6-8 documents, and a construct
leak the hard rule refuses.** Do not rebuild the scoped form; it has been measured.

### The narrowing I first wrote down, and why it is wrong

The scope must be tightened one level further: a page may keep the corrected charge only where the
rewrite it admits **does not** emit `w:before-any` — i.e. the corrected charge may un-clamp the foot
band's gap (which is what the six wins need) but must not be what decides *whether the page is
rewritten at all*. The six wins all come from the gap no longer being clamped; the five leaks all come
from a page being rewritten that was not. Those are two different decisions sharing one charge, and
separating them is the arm to build. **Measured false — see the section above.**

Also still unmeasured, and it must be measured before anything lands: the Google leg on the new
engine. 228 of 244 Google rows were current this run and none were re-rendered on it.
