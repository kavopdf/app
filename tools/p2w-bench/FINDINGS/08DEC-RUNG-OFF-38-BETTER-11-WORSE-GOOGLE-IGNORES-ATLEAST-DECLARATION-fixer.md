# The rung is 38 documents better and 11 worse, and Google was measured ignoring the `hRule="atLeast"` declaration it is paid for

**08 Dec 2026 · fixer · branch `fixer/rung-atleast-08dec` · whole corpus, 244 converted / 243 scored**

## What was measured in Google first, because it decides the whole thing

`DocxWriter:7175` shortens a pitch-bound row's `w:trHeight` by `ROW_RUNG_UNDER_TW` (10 tw) before it is
written with `hRule="atLeast"` (line 7305). The justification is `laidTw`: Google lays a declared
height at `(round(declared_pt / 0.75) + 1) * 0.75`, so a row declared one rung under lands on the
page's own pitch.

That law was measured on `hRule="exact"` rows. On an `atLeast` row it does not hold, and the test is
three arms of ONE document through Drive - upload, convert to a Google Doc, export the PDF:

| arm | every row's `w:trHeight` | exported baselines | first | last |
|:--|:--|--:|--:|--:|
| A | 290 / 280 tw | 38 | 19.96 | 711.47 |
| B | 300 / 290 tw (+10) | 38 | 19.96 | 711.47 |
| C | 390 / 380 tw (+100) | 38 | 19.96 | 711.47 |

**A, B and C are identical to the hundredth.** A hundred twips is two buckets of the staircase, and it
moved nothing. The table's rows sit at a 20.52 pt pitch in all three arms, against a declaration of
14.5 pt - Google lays this row at its own content height and ignores the declaration entirely.

So on an `atLeast` row the rung is a declaration LibreOffice honours (0.5 pt short per row, accumulating
to the foot of the table - measured -4.02 pt on `326_itr_computation`) and Google ignores. It is a
one-legged construct, and the leg it pays for is the one that does not exist.

**Reconciling with the 27 Nov measurement on `mobile-bill`** (declared 360 lays 19.15 pt, 350 lays
18.40): both are true under one rule - Google lays the row at `max(its own content height, the
declaration)`. `mobile-bill`'s content is shorter than its declaration, so the declaration binds there;
`326_itr_computation`'s content is 20.52 pt against a 14.5 pt declaration, so it never binds.

## The change, and the whole corpus

`DocxWriter:7175` - the rung is not taken:

```java
if (false && pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW
        && keepRows <= ROW_RUNG_MAX_ROWS) rowHeightTw -= ROW_RUNG_UNDER_TW;
```

Built, converted 244/244 (1.3 min, 6 workers), scored 243/243, published with `rank.py`.

| against HEAD | |
|:--|--:|
| documents better | **38** |
| documents worse | **11** |
| unchanged | 194 |
| page counts changed | **0** |

The gains, and they are large:

| document | HEAD | rung off |
|:--|--:|--:|
| `salary-slip-factory-wages` | 35.15 | **0.73** |
| `marksheet-university-consolidated` | 27.14 | **0.64** |
| `mobile-bill` | 20.22 | **1.55** |
| `41_coloured_headings_white_bg` | 14.14 | **0.00** |
| `365_recipe_card` | 13.84 | **0.02** |
| `marksheet-subject-left-marks-right` | 10.71 | **2.88** |
| `56_table_indented_from_margin` | 7.82 | **0.00** |
| `admit-card` | 9.31 | **1.89** |
| `10_stamp_as_image` | 5.90 | **0.00** |
| `311_fir_police_form` | 5.59 | **0.00** |

The eleven it costs:

| document | HEAD | rung off |
|:--|--:|--:|
| `itr-computation-with-slab-table` | 17.08 | 39.87 |
| `71_invoice_space_aligned_no_rules` | 14.32 | 25.27 |
| `table-inside-two-column-page` | 30.72 | 35.87 |
| `03_stamp_vertical_90deg` | 23.28 | 26.15 |
| `406_passport_mrz_page` | 2.03 | 3.45 |
| `text-held-twice-shadow-text` | 29.15 | 30.29 |
| `29_dot_leaders_txtpos` | 0.00 | 0.89 |
| `64_newspaper_uneven_columns_ad_boxes` | 3.00 | 3.46 |
| `40_devanagari_shaping_font` | 10.09 | 10.48 |
| `script-gujarati-04` | 0.05 | 0.38 |
| `77_arabic_rtl_document` | 11.57 | 11.89 |

`regress.py --check`: **REFUSED**, one document moves the debt (`script-gujarati-04` 0.05 -> 0.38).
Nothing landed. The patch is on `fixer/rung-atleast-08dec` with the table it measured.

## The narrowing that was tried and did not work

Gating the rung on the tree's own repair test - `rungRepairs(rowHeightTw, pitchTwHere)`, which takes the
rung only where the declaration lays TALLER than the page's pitch - was built and measured on four
documents:

| document | HEAD | rung off | gated on `rungRepairs` |
|:--|--:|--:|--:|
| `326_itr_computation` | 2.38 | 1.36 | 2.38 |
| `mobile-bill` | 20.22 | 1.55 | 6.39 |
| `itr-computation-with-slab-table` | 17.08 | 39.87 | **45.85** |
| `71_invoice_space_aligned_no_rules` | 14.32 | 25.27 | 14.32 |

It restores the two it was meant to protect and keeps neither of the two it was meant to win, and it
makes `itr-computation-with-slab-table` worse than either arm. `rungRepairs` tests the DECLARATION
against the pitch, and the measurement above says the declaration is not what Google lays, so the test
is asking the wrong question. **Do not retry this guard.**

## What the next run should do with this

1. The discriminator is not the declaration and not the row count - all eleven regressions keep their
   page count, so the rung is a PLACEMENT correction on them, not a page-fit one. Read the eleven's
   row geometry against the thirty-eight's: `itr-computation-with-slab-table` and
   `71_invoice_space_aligned_no_rules` are the two worth the first hour, because they are the two the
   removal costs most.
2. `mobile-bill` is the counter-example that proves the rule: it is the document the rung was measured
   on, it is 20.22 at HEAD, and removing the rung takes it to 1.55. The rung's own founding document
   is better without it, which is the strongest single argument that the rung should go and the eleven
   should be repaired individually.
3. Re-run `rank.py` before trusting any number here: the corpus is currently converted on the HEAD
   engine (the patched table is on the branch, not in the tree).
