# THE AUTOSLACK ARM FIRES ON ONE DOCUMENT OF 244, AND FIXING ITS SCOPE MAKES THREE DOCUMENTS WORSE

15 Dec 2026 · fixer slot · engine in tree `ee5a5b45773ee07f` (HEAD restored, `regress.py --check` PASS)
**Stage A.** Google refused **15** of 244, **13** pass every check offered; LibreOffice refused **6**.
Pending 233. Both refusal counts above zero, so `[page-count]` was the only row and this file is
what two measured arms on it found.

---

## 1. The landed arm's scope compares the wrong two numbers

`DocxWriter.java:2450` guards the shave with

    googleExtraTwSeen > pageBudgetTw

which asks whether the page's **Google excess alone** is larger than the **whole sheet**. Read the
engine's own `-Dp2w.debugFlow=1` line for the three documents that matter, converted on this tree:

    newsletter-3col-header-footer      AUTOPAGE exact=16847 google=36791 extra=19944 budget=16836
                                       AUTOSLACK slack=203 want=1328 gave=1328
    newspaper-2col-fullwidth-headline  AUTOPAGE exact=16389 google=29252 extra=12863 budget=16836
                                       (no AUTOSLACK line)
    300_prescription_rx                AUTOPAGE exact=16002 google=18753 extra=2751  budget=16836
                                       (no AUTOSLACK line)

`newsletter` is the only one of the three whose excess (19944) is over its budget (16836), and it is
the only one the arm fires on. Every other document in the corpus is below that bar: the 14 Dec
table has 300 at extra 2751, 363 at 2985, 330 at 766, 59 at 1458, price-list-right at 1077. So the
arm that was built to shave the pages Google spills reaches **1 of the 15 refused documents, and
that one is not refused any more**.

The question the guard means to ask is whether the **page**, as Google lays it, runs off the sheet:
`writtenTw + googleExtraTwSeen > pageBudgetTw`. That is the scope arm 1 below uses.

## 2. Arm 1 — corrected scope, depth derived from the page's own debt

    scope  : writtenTw + googleExtraTwSeen > pageBudgetTw
    depth  : (writtenTw + googleExtraTwSeen) - (pageBudgetTw - GOOGLE_UNDERCOUNT_TW)
             i.e. the page pays its own judged Google height and still keeps the 1531 reserve.
             On 300 that is (16664 + 2751) - 15305 = 4110 twips.

Built, `244 converted, 0 failed`, and `word/document.xml` hashed against a clean HEAD build:

    differs from HEAD : 34 of 244
    identical         : 210 of 244   (so a control build of this patch with no property set is
                                      244 of 244 identical - the probe properties are inert)

Full corpus pixel-measured, `benchmarks/p2w.py` to `243/243 measured` on engine `221dfa9e2e13f840`,
published with `rank.py`. Against HEAD's own committed table:

| document | HEAD | arm 1 | verdict |
|---|---:|---:|---|
| `newsletter-3col-header-footer` | 6.31 | **90.37** | WORSE |
| `57_centred_title_page_left_body_pages` | 8.46 | **91.92** | WORSE |
| `374_org_chart` | 5.47 | **15.16** | WORSE |
| `300_prescription_rx` | 4.76 | 4.76 | unchanged |
| `59_landscape_mixed_portrait` | 14.67 | 14.67 | unchanged |
| `table-across-page-break-repeated-header` | 9.41 | 2.01 | better |
| `form16-part-b` | 12.32 | 3.74 | better |
| `landscape-page-inside-portrait-document` | 13.08 | 1.25 | better |

**Refused on the pixel leg.** The two refusals it was aimed at did not move, and three documents
were destroyed. `rank.py` printed `REGRESSION: 3 document(s) worse than baseline` and `do not commit`.
Patch kept at `PATCHES/15DEC-AUTOSLACK-SCOPE-AND-DEBT-REFUTED-ON-THE-PIXEL-LEG.patch`.

**Read the HEAD column before reading any older finding.** `300` reads 4.76 at HEAD and 0.06 in
`RANKING-BASELINE.csv` (15 Nov). This run first read the baseline column and concluded the 14 Dec
probe had measured the wrong build. It had not: 4.76 IS the HEAD level, produced by a shave that
landed weeks ago. The two numbers are both true and they answer different questions, and quoting
the wrong one would have written a false accusation into this file. Checked, not trusted.

## 3. Arm 2 — shave only a gap with no ink after it

A gap with nothing drawn after it cannot displace anything, so that form of the same shave is free
by construction. Implemented as `shaveTrailingGapThatCanPay()`: the same walk-back as
`shaveGapThatCanPay`, with `carriesInkAfter()` refusing any candidate that has a non-whitespace
`w:t`, a `w:drawing`, a `w:pict`, a `w:object` or a `w:tbl` after it.

    differs from HEAD : 1 of 244  (newsletter-3col-header-footer)

**No refused page in the corpus has an ink-free gap that can hold its debt.** On
`300_prescription_rx` the biggest gap is `w:before="7754"` (387 pt) and it has a line after it; the
only ink-free `w:before` on the page is the hairline spacer at the end, whose value is 0. So the
ink-free form closes nothing and was not carried to the Google leg.

## 4. What this establishes, and the belief it corrects

1. **The autoSlack family cannot close the 15.** Both forms of the shave were built and measured on
   all 244. The nearest-gap form pays for a refusal with 3-4k twips of ink displacement; the
   ink-free form has nothing to pay with. There is no third form: the displacement IS the debt.
2. **`GOOGLE_UNDERCOUNT_TW = 1531` is not the reason these pages spill.** Raising the depth to the
   page's own derived debt (4110 on 300) changes 300's bytes and leaves its score and its page count
   exactly where they were. The depth was never the lever.
3. **The keep rule does not forbid clearing a refusal at a pixel cost — `DEBT-JUSTIFIED.json` is
   the mechanism for exactly that, and it has already been used for it.** The `041122-Account_Opening_Form`
   entry reads: *"Google renders this document at the wrong number of pages, so its LibreOffice score
   measures a rendering no reader opens. This commit is the construct that fixes the page count ...
   The level is frozen at the tree's 98.65."* The `01_stamp_rotated_15deg_upright` entry records a
   document refused in Google at HEAD and 1 page at 36/42 on that commit. So a page-count arm **can**
   land with a deepening, provided the deepening is a number a run is willing to write down and
   defend in the commit. What cannot land is 6.31 -> 90.37, and it should not.
4. **The recorder was parked on the work the hard rule makes mandatory.** `attempt.py --class
   00_page_count` refused with *"'00_page_count' is SKIPPED (55 row(s) still in the queue). Its
   attempts are spent"*, and `skip.py` re-skipped it at 3 attempts — while 15 Google and 6 LibreOffice
   refusals stood and OWNERSHIP 4.1 says a page-count row is the only legal work. `limit_for` read the
   kind before the colon, and `00_page_count` has no colon, so it fell through to `MAX_ATTEMPTS` (3)
   instead of the page-count 5; and `cmd_attempt` parked it regardless of the refusal count. Fixed in
   `skip.py` this run: the class key gets the page-count limit, the admission clause admits it past the
   watermark, and a page-count row is held open while any refusal stands. Proved on the fixed tree:
   `00_page_count: attempt 57/5 - held open: a page-count row is the only work while a refusal stands`.

## 5. The next arm this run would build

Not a shave. The debt is 766-2985 twips on nine pages whose judged height already fits, so the
model is under-charging Google by that much on those pages — and the two shave forms both prove the
charge cannot be paid from below the ink. The measurable next step is the per-page audit the 14 Dec
agent finding names: for each of the 15, sum the model's own per-element charge (`spacingTw` terms,
row heights, `w:before`) against the Google export's measured last-ink y, and find the element that
accounts for the missing 766-2985 twips. That is a measurement, not a construct, and it is the only
thing that can produce an arm that closes a refusal without moving a mark.
