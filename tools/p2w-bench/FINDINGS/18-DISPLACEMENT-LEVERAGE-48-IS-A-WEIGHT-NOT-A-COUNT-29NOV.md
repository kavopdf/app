# `classpick.py --leverage`'s 48.0 for 18_displacement is a WEIGHT, not 48 documents — the real ceiling on this engine is 6

**29 Nov 2026 · fixer slot 07:13 → · store `benchmarks/gverify/` (214 records), engine `f4ce54f257d15f1c`**

## What was wrong

`classpick.py --leverage` prints `18_displacement  48.0` under the header **"worth, in CLEAN documents"**.
That reads as 48 documents and it is not. `clean_leverage()` (`classpick.py:214-270`) sums `1.0/len(failed)`
over every document that fails the check, over all 214 store records, **with no engine filter**. Replicated
exactly this slot: 48.0.

Consequence: the number that has been steering class selection at 18_displacement is a fractional sum with no
engine filter, so it counts 109 documents measured on three different engines as if they were one engine's debt.

## The counts, measured from the store

| | documents |
|---|---:|
| records in `benchmarks/gverify/` | 214 |
| fail `18_displacement` | 109 |
| fail 18 and **nothing else** (become fully clean if 18 passes) | **20** |
| … of those, on the engine on disk (`f4ce54f2`) | **6** |
| … of those, on an older engine (`a05b20eb`) | 14 |

The six on the current engine: `16_right_aligned_amounts_txtpos`, `22_invoice_four_columns_txtpos`,
`303_discharge_summary`, `306_clinical_protocol_synopsis`, `30_mixed_font_sizes_one_baseline_txtpos`,
`320_balance_sheet_statutory`.

Restricted to the engine on disk the same sum is **10.2**, not 48. The prior inline investigation's "19
documents fail 18 alone; realistic remaining yield 1-6" was right, and 6 is the ceiling.

## What the check actually compares

`verify_google.py:6068-6126`: `dy = g.roy − s.roy` on the run's **baseline origin**. **Vertical only** — `dx`
is computed and reported, never scored. Tolerance per run `clamp(0.35*size, 1.5, 4.5)` pt. The **page** fails
when `n_out > max(2, ceil(0.05*n))`, or `n_out == n`, or `max(|dy|/tol) > 2.0`. Upright runs only.

## The law Google lays table rows by

Fitted on five worked instances measured in Google this slot (`320`, `306`, `16`, `22`, `303`):

```
laid = 0.75 * round(d / 0.75) + 0.75     (row carries a horizontal rule)
laid = 0.75 * round(d / 0.75)            (row carries none)
```

`d = 14.00 -> 15.00` (320 T1, 306 T2) · `d = 13.00 -> 13.50` (320 T2) · `d = 16.50 -> 17.25` (306 T1) ·
`d = 19.00 -> 18.75` (16, 22). Google re-quantises `w:trHeight` onto a 0.75 pt grid and charges one rung for
the rule. **14.00, 17.00 and 19.00 pt are not on that grid**, so no `w:trHeight` value produces the page's own
pitch — which is why this class has been bounded from both ends by measurement (`+0.25` fails 18, `-0.50`
passes 18 and fails 46 and 59).

## What is already refuted, so nobody re-proposes it

`hRule="exact"` (Google normalises to atLeast) · `w:before` as a row-height input · the `0.961` spacer
constant · `w:framePr`, `w:position`, `w:drawing`, embedded fonts, `docGrid` · `w:line … exact` as a height ·
AUTOFLOW 1.2207 · uniform-pitch snap · row-top baseline inversion · the trHeight dither · `w:pBdr` in the
cell paragraph (**LibreOffice only** — a gate conflict, not a Google measurement).

## The lever that is left

The **rule**. If a row's bottom rule is drawn from the row's own box rather than the page's table grid, a
shorter row moves its rule with its text and `46_text_crossing_rule` stops charging the shrink. That is the
repo's own named next step and it was never measured in Google. It is a multi-slot construct, not a one-line
change: it needs a per-row border construct, and `w:pBdr` in the cell paragraph already fails the LibreOffice
half of the gate.

## Why this matters for class selection

Do not take 18_displacement because a tool printed 48. On this engine it is worth **6**, and all six need the
rule construct. 60_text_column_right_edge, printed as 20.9, has **4** solo documents on this engine and its
four candidate constructs are all measured-dead in Google.
