# Face rename, measured on 12 documents in Google by an independent sub-agent

**Agent:** `face-01`, deployed 04:59, landed 05:32 (04 Dec 2026, fixer slot 04:59). **Question:** does
declaring `Verdana` where the engine declares `DejaVuSerif`/`DejaVuSans` make ANY corpus document worse
in Google? **Answer: yes, seven of them, and none gain.**

The candidate was built and compiled in the agent's own clone, every document converted by `ConvertOne`
and scored through `probe-docx.sh` (publish → Drive → export → `verify_google.py`). 11 complete
before/after pairs.

| document | before | after | share@5px |
|:--|:--|:--|--:|
| 302_radiology_report | 41/42, 60 | 41/42, **53** | 93.02 → 98.42 |
| 313_power_of_attorney | 41/42, 60 | 41/42, **53** | 83.41 → 94.54 |
| 316_contract_with_schedules | 46/47, 60 | 46/47, **53** | 84.35 → 95.41 |
| 321_auditors_report | 41/42, 60 | 41/42, **53** | 83.19 → 95.53 |
| 370_offer_letter | 46/47, 60 | 46/47, **53** | 85.53 → 94.82 |
| 304_package_insert_small_print | **42/42** | 41/42, **53** | 96.82 → 96.82 |
| 315_gazette_notification | **42/42** | 41/42, **53** | 88.00 → 96.73 |
| 334_patent_document | **42/42** | 41/42, **53** | 90.06 → 99.05 |
| 361_product_catalogue_grid | **42/42** | 41/42, **53** | 98.65 → 98.65 |
| 320_balance_sheet_statutory | 46/47, 18 | 45/47, 18 + **53** | 91.08 → 91.27 |
| 390_wide_data_appendix | 44/47, 47/59/66 | 43/47, 47/**53**/59/66 | 98.57 → 98.57 |
| 324_loan_amortisation_schedule | 44/47, 18/27/59 | 43/47, 18/27/**53**/59 | 99.81 → 99.81 |
| 353_admit_card | 41/47 | not reached | 98.41 |

**Risk set, and why it is the right one.** All 244 corpus PDFs were scanned with PyMuPDF, weighted by
characters per span: 67 are ≥50% DejaVu. Of those, 24 pass `60_text_column_right_edge` in the committed
Google store — the only documents the rename can hurt, since a document already failing 60 cannot lose it
again. Seven of the 24 were measured, plus all five of the 60-blocked set.

**The regressions are in check 53's name reading, not in the picture.** The 150 dpi grayscale pixels of
both Google exports were hashed: `304`, `361` and `390` are **pixel-identical** before and after, and `324`
differs. `verify_google.py:2171` says why: *"The .docx side is NOT grouped - a name is taken for what it
says."* Declaring Verdana where DejaVu Serif was drawn is a 53 failure whatever Google draws.

**The .docx diff is the two intended lines.** After stripping `w:ascii`/`w:hAnsi`/`w:cs` values, before and
after `word/document.xml` are byte-identical and the zip member lists are identical. `DejaVuSansMono` was
left alone (no metric twin), so `380_runbook_terminal_output` and `392_statistical_console_output` are
unaffected by construction.

**Replication of the previous run's numbers:** 313 82.66 → 94.32 becomes 83.41 → 94.54 here; 321 83.18 →
95.17 becomes 83.19 → 95.53. The effect is real and page-wide; it is check 53 that refuses it.

**Not measured:** the other 17 DejaVu-dominant documents that pass 60 (all seven measured regressed
identically, so the expectation is all 17 would); LibreOffice, at all — it is a proxy and would not have
been evidence either way.
