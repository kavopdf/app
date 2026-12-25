# 25 DEC (fourth run) — `defect-group-big:gate` attempt 9/10 recorded: the class fix as ONE arm (flow auto box + first-line ink ascent) is worse than either half

Fixer slot 20:5x IST (25 Dec). Stage B. Frozen row `defect-group-big:gate`, ledger **8 -> 9 of 10**.
Outcome: **reverted** — measured in Google on the 44 and refused.

## The lead

The 23 Dec finding named the class fix as two terms: "the engine's flow-line emitter (line=240 auto,
before = pitch − 1.149em) **plus** the ink ascent at the first-line site".

* attempt 6 measured the ink ascent alone: med_dy 15.8 → 6.2 on 415, no document gained, LO lost
  one check.
* attempt 7 / 9 measured the auto box alone (`-Dp2w.lineRule=autoflow`, attempt 9 adds
  `-Dp2w.autoTight=skip`): clean 0 → 8 of 44, 5 lost, `eq-matrix-05` refused.

Neither half had been measured WITH the other. That combination is this attempt.

## The change (property-gated, default OFF)

`DocxWriter.java`: `firstLineTopGap(baselineY, size, linePt) = FIRST_ASCENT ? baselineY − ASCENT*size
: baselineY − LINE_BASE*linePt` at the five first-line sites (6213, 6264, 6821, 7233, 7310);
`-Dp2w.firstAscent=1` turns it on. With the property absent the build is byte-identical to HEAD —
checked: `415_inline_images` word/document.xml `e553e5020504190b` from the patched build with no
props and from the corpus build, same hash.

Arm props: `P2W_PROPS="-Dp2w.lineRule=autoflow -Dp2w.firstAscent=1"`,
`variant-convert.py /scratch/work/variant/autoasc` → **244 of 244** converted, **235 of 244**
word/document.xml differ from the product (attempt 7's autoflow alone moved 181).

## Measured in Google (primary), the 44 solo-`18_displacement` documents

    gh release create p2w-autoasc44-25dec   (44 .docx from /scratch/work/variant/autoasc)
    python3 tools/p2w-bench/gcheck.py --tag p2w-autoasc44-25dec --suffix autoasc44-25dec \
        --stems-from /scratch/work/exact44.txt --jobs 4 --build-from /scratch/work/variant/autoasc

    -> measured 40 of 44, 4 refused-or-failed (page_count_refused):
       25_signature_block_underscores_txtpos, 320_balance_sheet_statutory,
       341_shipping_manifest, bus-timetable-station-left-times-right

| on the 40 scored, Google | HEAD (store) | arm |
|---|---:|---:|
| clean (every check offered passed) | 0 | **0** |
| documents that gained a check | — | 4 |
| documents that LOST a check | — | **16** |
| page-count refusals on the 44 | 0 | **4** |

The 16 that lost a check include 12 that are 1-check-away from clean at HEAD
(`29_dot_leaders_txtpos`, `303_discharge_summary`, `325_demat_holdings_statement`,
`342_packing_list`, `362_price_list_dense`, `370_offer_letter`, `374_org_chart`,
`61_two_col_abstract_spanning`, `73_marksheet_subject_marks_grade`,
`annual-review-2col-uneven-columns`, `gst-invoice-3line-items`,
`invoice-line-items-qty-rate-amount`, …) — each 1 → 2 or 1 → 3 failing checks.

## What it proves

**The two halves do not compose.** The autoflow arm alone (attempt 9) took the 44 from 0 clean to 8
clean with 5 losses and one refusal. Adding the ink ascent — the term that moved 415's med_dy from
15.8 to 6.2 on its own — takes the same 44 to **0 clean, 16 losses, 4 refusals**. The ascent shifts
the first line of every page up by `(LINE_BASE − ASCENT) · size` (0.12 em), and that shift is
larger than the tolerance on documents where the first line was already in it; the 8 that became
clean at attempt 9 lose the check again.

So the class fix is NOT attempt 6 + attempt 7. Do not build the sum again, and do not treat
`ASCENT*size` as a free correction on top of the auto construct.

## State at the end

DocxWriter restored (`git checkout`), engine rebuilt `1d44b3a95c7de533`, corpus reconverted
244/244 (1.8 min), `benchmarks/gverify*` restored to HEAD, `gverify.py --report`:
244 verified, **28 pass every check offered**, **0 refused**; LO 75. Row
`defect-group-big:gate` **9 of 10** — one attempt left. Snapshot still 14 open.

Note: `PAGE-FIT-DECISIONS.jsonl` carries the decisions the two conversions appended (both the arm
build and the HEAD rebuild) — kept as the record of what ran, not a claim about the arm.
