# Row 1 salary-slip: the rung is the whole regression, and removing it takes the document 35.15 -> 0.73

**08 Dec 2026 · fixer slot 06:07 IST · repo `kavopdf/app` @ HEAD, engine `3ecb0bb99a1869dc`**

Row 1 of `pending.py` is `regression:salary-slip-factory-wages`, share5 18.09 (15 Nov) -> 35.15 (HEAD).
The prior run (commit 2856cbe14) proved the Google overflow is real and that the auto line box fixes
Google but costs 141 documents in the proxy. This run asked a different question: **is the LO
displacement a row-height defect, and which declaration causes it?**

## 1. The 15 Nov baseline reproduces exactly, and it is geometrically correct

Checked out `ead0d0e`'s engine (the commit `f6ab6874c` names as the only one that reproduces the 15 Nov
ranking), rebuilt, converted this document with `ConvertOne`, measured with `p2w.measure_doc`:

| engine | share5 | signature | max_pt | median dy (LO, text lines vs source) |
|:--|--:|:--|--:|--:|
| ead0d0e (15 Nov) | **18.09** | content-loss | 71.04 | **+1.0**, worst |dy| 3.7 |
| HEAD | **35.15** | displacement | 11.52 | **-4.0**, drifting to -8.5 at the foot |

The baseline reproduces 18.09 to the digit and its line geometry matches the source to within 3.7 pt.
So the 18.09 is not a measurement artefact: the document really was laid correctly on 15 Nov.

## 2. The one difference is the row rung

`diff ead0d0e HEAD DocxWriter.java` around the row loop isolates it. Both engines emit
`w:trHeight ... w:hRule="atLeast"` on the body rows; the difference is the declared value:

| | info table / Table 1 / Table 2 |
|:--|:--|
| ead0d0e | 360 / 380 tw (the page's own pitch, 18.0 / 19.0 pt) |
| HEAD | 350 / 370 tw (pitch minus `ROW_RUNG_UNDER_TW = 10`, i.e. 0.5 pt short) |

Source row pitch is 18.4 pt. HEAD declares 17.5 pt, so **every runged row is laid 0.5 pt short in
LibreOffice/Word**, and the shortfall accumulates: -8.4 pt by `Net wages payable`, -8.5 pt at
`S. Kulkarni`. That is the 35.15. The rung exists for Google (Google lays a declared trHeight one
15-twip bucket above the declaration), and it is free on a long table only because HEAD refuses it
past `ROW_RUNG_MAX_ROWS = 10` — this document's tables are all ten rows or fewer, so every one is runged.

## 3. Removing the rung on a 16-document sample: 6 better, 0 worse

Built HEAD with `ROW_RUNG_MAX_ROWS = 0` (rung refused on every table), converted 16 decisive documents
with `ConvertOne` and scored each with `p2w.measure_doc` against its `RANKING.csv` row:

| document | HEAD | rung off | delta |
|:--|--:|--:|--:|
| salary-slip-factory-wages | 35.15 | **0.73** | **-34.42** |
| 41_coloured_headings_white_bg | 14.14 | **0.00** | **-14.14** |
| 365_recipe_card | 13.84 | **0.02** | **-13.82** |
| 56_table_indented_from_margin | 7.82 | **0.00** | **-7.82** |
| marksheet-subject-left-marks-right | 10.71 | **2.88** | **-7.83** |
| electricity-bill | 6.32 | **1.33** | **-4.99** |
| 360_restaurant_menu, table-with-no-header-row, price-list-2col-dense-right-aligned, 68_journal_wide_table_spanning, bus-timetable-station-left-times-right, 79_inr_indian_digit_grouping_table, 73_marksheet_subject_marks_grade, very-long-single-column-table, price-list-right-aligned-amounts | — | — | **0.00** |

**WORSE 0, BETTER 6.** The nine unchanged documents all have tables longer than ten rows, on which HEAD
already refuses the rung — so the change is confined to the sub-tables the rung was firing on, and it
can only restore rows to their own pitch, never push them past it.

## 4. Google is the open question, stated

Every document the rung touches here is already `page_count_refused` (2 pages in Google at HEAD:
salary-slip, 41_coloured, 365_recipe, marksheet-subject, 56_table, electricity-bill). Removing the rung
declares each row 0.5 pt taller, so those rows lay ~0.75 pt taller in Google; on documents already two
pages that cannot lower the page count and does not raise it (page 2 holds only the foot band). What
this run did NOT do is measure Google page count on the 238 documents outside the sample, so the claim
"no document becomes three pages in Google" is bounded by the sample and is recorded as unproven.

## Reproduce

```
bash tools/p2w-bench/corpus-fetch.sh && bash tools/p2w-bench/build-engine.sh
# set ROW_RUNG_MAX_ROWS = 0 in DocxWriter.java, rebuild
java -Dp2w.assets=tools/engine-verify/libs/aar/assets -cp "tools/engine-verify/out:tools/engine-verify/libs/*" ConvertOne <pdf> <outdir>
python3 -c "import sys;sys.path.insert(0,'benchmarks');import p2w;print(p2w.measure_doc('<pdf>','<docx>')['share5'])"
```
