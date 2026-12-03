# 18_displacement / row pitch — `ROW_RUNG_UNDER_TW = 10 -> 0` is REJECTED by the Google store

**Run:** 03 Dec 2026, fixer slot 23:59 IST. **Engine in tree:** `e2e92d44fae74de4`.
**Outcome: lead, 0 documents moved, nothing committed to `app/`.**

## Why this was worth testing

`classpick.py --leverage` prices `18_displacement` at the largest lever in the corpus, and the
dominant shape is `18_displacement` alone (21 documents) plus three shapes that pair it with
`59_shape_anchor` (14), `60_text_column_right_edge` (8) and `27_text_off_page` (3). One construct
would clear a large share of the corpus's remaining debt.

## What was measured

A sub-agent instrumented the engine and reproduced the committed LibreOffice records exactly
(306: -4.3/4.7; 71: +3.3/28.5; table-with-no-header-row: -5.0/101.5), then ran the 21 solo-18
documents through `verify_google.compare` on the LibreOffice render, before and after one line:

    DocxWriter.java:54   ROW_RUNG_UNDER_TW   10 -> 0

Measured row pitch, y-clustered, four documents: `18.400 -> 17.900` pt. That is exactly
**-0.500 pt per row (-10 twips)**. The page top is anchored (`dy_top` is -0.01..+0.05 pt on all 21),
so the error accumulates monotonically down the page: drift -4.94 to -11.44 pt against a
clamp(0.35*size, 1.5, 4.5) pt tolerance.

LibreOffice result, 21 documents: check 18 passes **9 -> 15**, whole-document clean improves,
six documents going 46/47 -> 47/47. On the 40 Google-clean documents, 0 regressed.

That looks like a win. It is not one.

## The independent check that kills it

The LibreOffice render is a proxy. `benchmarks/gverify/*.json` is the committed **Google** store,
and every one of those six documents is stamped with the engine in this tree
(`e2e92d44fae74de4`), so its Google displacement is measured, not predicted:

| document | Google pass | Google `med_dy` | Google `worst_dy` | LO says after patch |
|:--|:--|--:|--:|:--|
| 306_clinical_protocol_synopsis | 46/47 | **-0.4** | 6.6 | 47/47 |
| eway-bill | 46/47 | **-2.7** | 4.7 | 47/47 |
| landscape-page-inside-portrait-document | 46/47 | **-1.6** | 3.1 | 47/47 |
| marksheet-university-consolidated | 46/47 | **-0.6** | 2.6 | 47/47 |
| table-with-no-header-row | 46/47 | **+0.7** | 4.0 | 47/47 |
| two-tables-stacked-with-no-gap | 46/47 | **-1.2** | 2.9 | 47/47 |

`dy = render - source`. Five of the six are already **negative** in Google, i.e. Google's row pitch
is already slightly too short. A further -0.500 pt per row moves every row below the first up by
another 0.5 pt per preceding row, so `dy` goes more negative, not less.

The arithmetic is decisive on its own: the largest current Google error among these six is
2.7 pt (`eway-bill`). Six preceding table rows at -0.500 pt is -3.0 pt. Every one of these
documents has far more than six table rows. The change converts six sub-tolerance Google failures
into six large ones.

## Corroboration already in the tree

- `w:trHeight` is inert in Google: 10 variants measured 28 Nov.
- Google amplifies a `trHeight` change ~1.5x (`DocxWriter.java:6563`, measured on mobile-bill).
- HEAD's rung is **0.13 pt/row too tall in Google** and **0.50 pt/row too short in LibreOffice**.

One `.docx` feeds both renderers. No single value of `ROW_RUNG_UNDER_TW` can serve both, because
the two renderers disagree in opposite directions on the same attribute. This is a two-renderer
conflict, not an arithmetic bug in the writer.

## Second, independent reason to refuse the blanket change

The change is not even monotone in LibreOffice. `table-inside-two-column-page` gets **worse**:
worst 87.5 -> 90.5 pt, drift -87.46 -> -90.46. A blanket row change trades one document down to
buy six up, which non-negotiable 3 forbids regardless of the Google leg.

## What the next run should do instead

Check 18's row-pitch subset is closed to `trHeight`. The live part of the shape is (b): a
**within-row baseline offset with the pitch already exact** —

- `bus-timetable-station-left-times-right`: +3.20 pt on 165 of 177 runs, pitch 16.4 (source 16.4)
- `price-list-2col-dense-right-aligned`: +4.40 pt, 239 runs out, pitch 16.4

A constant offset inside the row, with pitch correct, is a vertical-alignment or cell-margin
construct, not a pitch construct — it does not touch `trHeight`, so it does not inherit the
amplification. Both documents also carry a positive `med_dy` in Google (4.2 and 5.8), so the
Google and LibreOffice legs agree on the sign, which is the precondition that the row-pitch
subset never met.

Shape (c), `table-inside-two-column-page` footer at -87.47 pt, is absolute furniture and is a
separate mechanism; it should not be carried by any table-pitch change.

## Files

`work-agent-displacement/` in the run sandbox held the measurement set; the numbers reproduced
here are the ones in `engine_ab.csv` and `regress40.csv`, re-read against `benchmarks/gverify/`.
The patch is recorded as `row-rung-0.patch` and is **deliberately not applied**.

## The census that closes the approach, not just the patch

Read from `benchmarks/gverify/*.json`, restricted to the 122 documents stamped with this tree's
engine (`e2e92d44fae74de4`) that still fail `18_displacement`:

| Google `med_dy` | documents | what a pitch cut does |
|:--|--:|:--|
| > +2.0 pt (too tall) | **43** | helps |
| < -2.0 pt (too short) | **33** | makes worse |
| within +-2.0 pt (pitch already right) | **46** | no effect; the defect is elsewhere |

The sign is split 43 against 33. **Any single global change to row pitch trades one half of the
population against the other.** That is why the LibreOffice render looked like a win: LibreOffice
is short on nearly every document, so a change that shortens every row helps almost everywhere in
the proxy and splits the truth. The 46 documents inside +-2.0 pt are the ones the row-pitch theory
never explained in the first place - their pitch is already correct and check 18 still fails, which
means their displacement comes from a different construct (within-row baseline, absolute furniture,
or run matching).

Where the positive tail actually is, for the next run - these are the documents a *targeted*
pitch reduction could legitimately help, and they are not the six this patch touched:

    600_reviewed_invoice_with_annotations   +37.6 med  (6 checks failing, 38/44)
    checkbox-acroform-08                    +33.7 med  (4 failing, 38/42)
    601_fillable_admission_form             +25.9 med  (5 failing, 37/42)
    77_arabic_rtl_document                  +11.1 med  (7 failing, 40/47)
    bank-statement-horizontal-rules-only     +9.3 med  (2 failing, 40/42)
    script-tamil-01                          +9.3 med  (11 failing, 36/47)

Note the shape of that list: annotations, AcroForm fields, RTL, Tamil script, multi-check
documents. Every one of them fails four or more checks, so a pitch change on them cannot make a
document clean on its own - it can only move a number. `table-inside-two-column-page` (+8.0 med)
is the one single-check document in the positive tail, and it is the one the patch made worse.
