# THE BOX-DEPENDENT LINE CHARGE IS REFUTED IN GOOGLE: 16 REFUSALS BECOME 28 OF 30

**13 Dec 2026, relay slot (:10, claimed 12:18 IST) · STAGE A · engine in the tree `a8562a56bb5e7cb3`**

The three attempts recorded on 13 Dec (05:57, 06:26) measured the box-dependent line charge on the
**LibreOffice / ink** leg only. `attempt 3` reported *85 documents better, 4 worse, LibreOffice
refusals 7 → 3* and was reverted because the gate refuses a trade. Its own §5 said the missing piece
was a discriminator for the 4 losses.

**The missing piece is not a discriminator. The arm is wrong, and Google says so.**

## What was measured, and with which instrument

`PATCHES/13DEC-BOX-DEPENDENT-LINE-CHARGE-85-BETTER-4-WORSE.patch` applied to HEAD, engine rebuilt,
30 documents converted, both builds uploaded as releases and rendered through Google with
`gpage.py` — **a unique name per arm** (`--suffix relayhd1` / `relayvar1`), which is the only
instrument that can tell two builds apart after the 13 Dec `fs[0]` finding.

    HEAD bytes   : release p2w-relay-hd-13dec   (engine a8562a56bb5e7cb3, unmodified)
    variant bytes: release p2w-relay-var-13dec  (HEAD + the box-charge patch)
    set          : the 16 Google refusals + the 4 that lose + 10 controls that pass today

## The result — Google page count, source → HEAD → variant

    document                                  src   HEAD   variant
    041122-Account_Opening_Form                 9     12      14      WORSE
    Account_Opening_Form_Fillable_filled        9     12      14      WORSE
    Prakashan_Print_Fidelity_Handbook          10     13      19      WORSE
    newspaper-2col-fullwidth-headline           1      2       3      WORSE
    59_landscape_mixed_portrait                 2      3       4      WORSE
    64_newspaper_uneven_columns_ad_boxes        1      1       2      NEW REFUSAL
    370_offer_letter                            1      1       2      NEW REFUSAL
    legal-indian-court-03                       2      2       4      NEW REFUSAL
    script-tamil-01                             1      1       2      NEW REFUSAL
    78_mixed_english_devanagari_line            1      1       2      NEW REFUSAL
    product-catalogue-code-left-price-right     1      1       3      NEW REFUSAL
    table-of-contents-dot-leaders               1      1       2      NEW REFUSAL
    eq-display-02                               1      1       2      NEW REFUSAL
    12_stamp_across_page_break                  2      2       4      NEW REFUSAL
    checkbox-mixed-07                           1      1       2      NEW REFUSAL
    312_affidavit_stamp_paper                   1      1       2      NEW REFUSAL
    legal-pleading-us-02                        2      2       4      NEW REFUSAL

    refused in Google, HEAD    : 16 of 30
    refused in Google, variant : 28 of 30
    documents that pass today and the variant refuses : 12

Every one of the 16 unchanged rows (300, 330, 363, 401, bus-timetable, eq-matrix, itr, newsletter,
price-list ×2, script-devanagari, salary-slip, 39_small_caps) stays refused and unchanged.

## Why the two legs disagree, and which one is right

The variant charges `max(0, laid − declared)` where `laid = (L/240)·1.18·size`, so on a **hairline**
line at 11 pt (`L ≈ 16`) it charges **3 twips**. The constant form charges `1.18·size − hairline`,
**246 twips**, on every line.

Google's page counts across 30 documents say the 246 is the right order of magnitude and the 3 is
not: with the charge at 3 twips the page test `written + googleExtra > budget` almost never fires,
so the rewrite arm stops running, and the pages that were being rewritten and rescued at HEAD now
overflow. **The excess a page must be charged is a property of the line Google lays, not of the
`w:line` the writer declared** — a hairline `w:line` is a hint Google does not honour as a length,
which is the same fact the 11 Dec finding established for `lineRule="exact"`.

The LO/ink leg reads the other way because LibreOffice *does* honour the hairline: nothing overflows
there, so shrinking the charge only stops arms that were moving gaps LibreOffice never needed.

**Google is primary. This arm is refuted, and `attempt 2`'s claim that the constant form is "25×
Google's real growth" is refuted with it for page count.** Patch kept in `PATCHES/`, attempt recorded,
engine reverted to HEAD.

## Two corrections this measurement produced, both committed

1. **Three store page counts were overstated and are now corrected from a named render.**
   `041122` 14 → **12**, `Fillable` 14 → **12**, `Prakashan` **19 → 13**. The store held the
   *variant's* numbers under a HEAD-stamped row — 14/14/19 are exactly what the reverted arm renders.
   The other thirteen refusals agree with the fresh render to the page, which is what makes these
   three a defect rather than an instrument disagreement. Corrected with the new
   `tools/p2w-bench/pagecount-fix.py`, which writes `pages_previous` and `pages_measured_by` beside
   the number and refuses to write a count that would make a document pass. Refusal counts are
   unchanged: **Google 16, LibreOffice 7**.

2. **`Prakashan` is not the 2× inflation the earlier finding assumed.** 13 pages for 10, not 19 for
   10 — a 30 % inflation, the same order as `041122`/`Fillable` at 12 for 9. All three multi-sheet
   documents are one mechanism at one size, not one outlier.

## What the next run should do

The 16 Google refusals split by mechanism, and the split is now measured:

* **Three multi-sheet forms, +3 pages each** (`041122`, `Fillable`, `Prakashan`) — Google lays the
  same content 30 % taller and the surplus is not an empty sheet (LO renders all three at 10 for 9).
  The charge must go **up**, not down, on these pages; the constant form already under-charges them.
  `Prakashan` needs the table-row mechanism, not a line box.
* **Eleven single-page documents at 2 pages**, one page of surplus. `401_trifold_brochure`'s surplus
  sheet is EMPTY (`FINDINGS/401-SURPLUS-SHEET-IS-EMPTY-...`): a page-break defect, not height.
* **`59_landscape_mixed_portrait`** at 3 for 2 is the only +1 on a 2-page source.

Do **not** re-open the line charge. `googleLineExcessTw(size)` stays as it is.
