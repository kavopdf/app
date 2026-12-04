# The 68-item regression list is measured in the proxy, and the proxy disagrees with Google

04 Dec 2026, fixer slot 14:24 IST. Engine `ffc0602ac3221d26` (HEAD).

## What was measured

`pending.py` lists 68 regressions, all derived from `share5` against `benchmarks/RANKING-BASELINE.csv`
(15 Nov). `share5` is a LibreOffice measurement. The charter says Google is the truth, and
`benchmarks/DOCS-RANKING-GOOGLE.md` showed 18 of those 68 carry a Google verdict from a *different*
engine - i.e. nobody knew whether the regression was real where the user opens the document.

Four of those 18 were measured in Google this slot: the document converted by HEAD's engine was
uploaded, converted to a Google Doc, exported to PDF and scored by `gverify.py --collect`.

| document | LibreOffice share5 (15 Nov -> HEAD) | Google, this engine |
|:--|--:|:--|
| `electricity-bill` | 16.24 -> 36.78 (**+20.54**) | **47/47 CLEAN** |
| `mutual-fund-statement` | 12.05 -> 27.80 (+15.75) | 42/47 - 18_displacement, 25_invisible_text, 27_text_off_page, 59_shape_anchor, 66_table_cell_width |
| `very-long-single-column-table` | 6.87 -> 38.84 (+31.97) | 43/47 - 04_chars_missing, 18_displacement, 27_text_off_page, 44_header_footer |
| `table-across-page-break-repeated-header` | 9.41 -> 33.52 (+24.11) | 42/47 - 04_chars_missing, 18_displacement, 27_text_off_page, 44_header_footer, 60_text_column_right_edge |

## The finding

**A share5 rise of 20.5 points in LibreOffice is compatible with 47/47 in Google.** `electricity-bill`
is the clearest case: the regression list calls it one of the ten worst documents in the corpus, and
the renderer the user opens scores it clean on every check. It is now clean on THIS engine for the
first time - it previously sat in the "on another engine, verdict not this engine's" bucket.

So `pending.py`'s 68 is not 68 damaged documents. It is 68 LibreOffice share5 rises, of which:
- 5 were already **CLEAN in Google** on this engine (`table-with-no-header-row` - the list's #1 item
  at +45.97 - `salary-slip-factory-wages`, `36_embedded_subset_font`, `370_offer_letter`,
  `302_radiology_report`);
- 18 were on **another engine** with no verdict; 4 now measured, 1 clean, 3 genuinely failing;
- 27 fail at least one Google check and are real work.

`table-with-no-header-row` at share5 46.58 and `electricity-bill` at 36.78 both being 47/47 in Google
means the list must be read through the Google store before any run "restores" one of them. A run that
reverts an engine construct to bring share5 back to the 15 Nov value would be trading a Google-clean
document for a proxy number - the exact trade `regress.py` exists to refuse.

## The engine cause is known and is NOT to be reverted

`8fb4f503` (27 Nov, `ROW_RUNG_UNDER_TW = 10` at `DocxWriter.java:54`, gated at `:6608-6626`) is what
moved share5 on the table half of the corpus. It is live in HEAD. A rung=0 experiment (`8df6f4d1`)
measured **4 better, 63 worse, 146 unchanged**, and the Google census `5b43ff71` shows a sign split
(43 too tall / 33 too short / 46 within +/-2 pt). `electricity-bill` at 47/47 is a third independent
vote that the rung is not damage in Google.

## The falsifier

Re-measure `electricity-bill` on the 15 Nov engine (`ead0d0ef`) in Google. If it is also 47/47, the
document was never damaged and the share5 rise is entirely a proxy artifact. If it is worse there,
the rung repaired it and the baseline row is backwards.

## What this changes

`pending.py` orders its 68 by share5 delta. That order puts a Google-clean document first. The list
needs a Google column before it can be worked in order: a row that is clean in Google is closed with
that measurement, not "restored".
