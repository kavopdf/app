# Google ignores `lineRule="exact"`, and the box it honours instead costs 141 documents

**08 Dec 2026 · fixer slot 04:00 IST · repo `kavopdf/app` @ HEAD, engine `3670c2db2bda7252`**

Row 1 of `pending.py` is `regression:salary-slip-factory-wages` (share5 18.09 -> 35.15). Its Google
verdict in `benchmarks/gverify/` is `page_count_refused`, 2 pages where the source has 1, and page 2
holds nothing but the running-foot band. This run measured that overflow end to end and tried the one
construct the engine already ships for it. The construct is refuted by the corpus.

## 1. HEAD's .docx really is 2 pages in Google — 10 of 10

The tree at HEAD writes a hairline: `w:line="10" w:lineRule="exact"` (1.38 x size, `HAIRLINE_EM`).
Ten documents whose store verdict is `page_count_refused` were converted on HEAD, uploaded, converted
to a Google Doc, exported to PDF and counted:

| document | source pages | Google pages at HEAD |
|:--|--:|--:|
| `salary-slip-factory-wages` | 1 | **2** |
| `360_restaurant_menu` | 1 | **2** |
| `41_coloured_headings_white_bg` | 1 | **2** |
| `01_stamp_rotated_15deg_upright` | 1 | **2** |
| `03_stamp_vertical_90deg` | 1 | **2** |
| `07_stamp_over_table` | 1 | **2** |
| `table-with-no-header-row` | 1 | **2** |
| `electricity-bill` | 1 | **2** |
| `79_inr_indian_digit_grouping_table` | 1 | **2** |
| `56_table_indented_from_margin` | 1 | **2** |

**10 of 10.** The 191 `page_count_refused` rows in the store are not a stale stamp and not a
build-flag artefact: HEAD's own bytes reproduce the refusal in the renderer the user opens.

LibreOffice disagrees on the same files. A page census of the first 43 documents of the corpus at
HEAD (source PDF vs `soffice --convert-to pdf` of the engine's .docx) reads **42 identical, 1 one page
longer** (`041122-Account_Opening_Form`, 9 -> 10). So the overflow is invisible to the proxy — which
is what the charter says the proxy does.

## 2. The mechanism, confirmed by the export

Google's DOCX export of the refused document rewrites every paragraph to
`w:line="240" w:lineRule="auto"` — its single line height — while the file that was uploaded declared
`w:line="10" w:lineRule="exact"`. Google does not implement `exact`; it reads `w:line` as a fraction
of the face's line height and floors it at one line. So every flow line is laid out `r x size` tall
(~11.5 pt at 10 pt type) where the engine's page-fit ledger (`fitPage`, which advances by
`before + line`) charged 0.5 pt plus whatever `w:before` carried. The error is ~1.1 pt a line and it
accumulates: 97 lines on `salary-slip-factory-wages` is +108.48 pt, against a foot band with 20.28 pt
of headroom.

## 3. The engine's own auto construct fixes Google — and wrecks the corpus

`DocxWriter.spacing()` has an `auto` branch that writes `w:line="240" auto` and moves the remainder of
the pitch into `w:before`: `before' = before + line - 1.15 em`. That is the construct Google honours.
Measured in Google on six of the ten documents above (converted with `-Dp2w.lineRule=auto`):

| document | Google pages, exact | Google pages, auto |
|:--|--:|--:|
| `salary-slip-factory-wages` | 2 | **1** |
| `79_inr_indian_digit_grouping_table` | 2 | **1** |
| `360_restaurant_menu` | 2 | 2 |
| `table-with-no-header-row` | 2 | 2 |
| `electricity-bill` | 2 | 2 |
| `01_stamp_rotated_15deg_upright` | 2 | 2 |

Two of six fit. So the line box is **one** cause of the overflow and not the only one.

Then the full corpus was measured in LibreOffice with the auto build (`p2w.py --budget 250`,
243 of 243 scored, engine `6d176324f45dd684`), against the committed `benchmarks/RANKING.csv`:

| | documents |
|:--|--:|
| share5 **worse** | **141** |
| share5 better | 20 |
| unchanged | 82 |
| worse than the 15 Nov baseline | 150 |

Worst movers: `product-catalogue-code-left-price-right` 0.47 -> 94.79, `legal-pleading-us-01`
0.00 -> 91.54, `70_magazine_drop_cap_photo_caption` 1.16 -> 80.80,
`12_stamp_across_page_break` 0.04 -> 77.34.

The cause is arithmetic, not a bug in the branch. `before' = before + line - 1.15 em` is only a
preserving transform when `before >= 1.15 em - line`; where the leading is tighter than 1.15 em the
subtraction floors at zero (`autoFloorHits`) and the line grows to a full 1.15 em, ~1.5 pt per line on
tight body text. One page of that is a page of drift: the rendered page 1 of `product-catalogue` holds
4 973 ink pixels against the source's 33 904, because the content has moved to page 2.

**The construct is a trade, not a fix.** It cannot land: `regress.py` refuses 141 documents worse, and
the charter refuses a trade nobody authorised. Reverted; `DocxWriter.java` is byte-identical to HEAD
in this commit.

## 3a. The caveat on those 141, stated rather than buried

The corpus measured in section 3 was converted with `ConvertAll` (one JVM for the whole corpus), and
`GOOGLE-SAFE-MARK.json`'s own 20:22 re-base records that `ConvertAll` "carries state between the
documents in a shard" - it disagrees with `ConvertOne` on 19 documents by up to 6 `w:before-any`.
p2w re-converted 58 of the 244 with `ConvertOne` inside the run, so the table is 186 `ConvertAll` +
58 `ConvertOne` documents on the auto engine. The damage is not attributable to that: it is 141
documents moving by +0.3 to +94 share points, an order of magnitude larger than the leakage, and its
cause (the 1.15 em floor on tight leading) is arithmetic in `spacing()`, not a corpus artefact.
The exact magnitudes may shift by a point or two on a clean `ConvertOne` corpus; the sign will not.

## 4. What this proves, and what it costs the next run

1. `page_count_refused` is a real, reproducible defect at HEAD, worth 191 documents — the largest
   single block of work on the board, and every one of them is currently unscored.
2. It is **not** fixable by the line box alone. The exact hairline is right for Word and LibreOffice
   and wrong for Google; the compensated auto box is right for Google on some documents and wrong for
   LibreOffice on 141. One file has to serve both readers and the two disagree by `r_Google - r_LO`
   per line, which no single `w:line` value removes.
3. Four of the six sampled documents overflow for a reason the line box does not touch. The next
   attempt should start from what is on page 2 of `360_restaurant_menu` and `electricity-bill` at the
   auto construct, not from the ledger.
4. The next run must not re-derive any of this. The 141/20/82 table is the falsifier for the whole
   line-box family: any future proposal that emits `w:line="240" auto` on tight leading is this
   measurement again.

## Reproduce

```
bash tools/p2w-bench/corpus-fetch.sh                  # 244 PDFs
bash tools/p2w-bench/build-engine.sh
java -cp "out:libs/*" -Dp2w.assets=libs/aar/assets ConvertAll /scratch/work/p2w/corpus /scratch/work/out
python3 benchmarks/p2w.py --budget 250                # ~50 min on this pod, resumable
```
