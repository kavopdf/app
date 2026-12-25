# defect-group-big:field attempt 3/10 — TXT-P3-JUSTIFIED loses 20 Google checks, 1 clean document and 1 .txt check

26 Dec 2026, fixer (owner of the pipeline). Stage B, frozen row `defect-group-big:field`.

## The arm

`FINDINGS/TXT-P3-JUSTIFIED.patch` (68 lines, `PdfToWord.toLines`): the justified word-gap split —
a `wordGaps` list and an all-equal-word-gap rule beside the 6 pt outlier floor. It applied cleanly to
HEAD and had never been measured (the 25 Dec next-arm audit named it as the row's one unmeasured
applying patch).

Built engine `45fb7a6384d091a3`, corpus converted 244/244 in 3.9 min.
`word/document.xml` vs the manifest: **26 of 244 moved**; `.txt`: **28 of 244 differ**.

## Google — measured on all 26 (0 refused)

`gcheck.py --tag p2w-txtp3just-26dec`, suffix `txtp3-26dec` (16) then `txtp3b-26dec` (10), 26 of 26 scored.

    6 checks GAINED, 20 LOST, ONE GOOGLE-CLEAN DOCUMENT LOST

| document | HEAD | arm | gained | lost |
|---|---:|---:|---|---|
| checkbox-mixed-07 | 42/42 | 40/42 | — | 18_displacement, 47_margins |
| journal-2col-with-footnotes | 38/42 | 36/42 | 23_line_pitch | 04_chars_missing, 45_char_accuracy, 60_text_column_right_edge |
| checkbox-ticked-06 | 40/42 | 37/42 | — | 17_matched_runs, 43_within_10pt_x, 47_margins |
| 56_table_indented_from_margin | 40/42 | 38/42 | — | 17_matched_runs, 60_text_column_right_edge |
| marksheet-subject-left-marks-right | 46/47 | 44/47 | — | 43_within_10pt_x, 47_margins |
| mutual-fund-statement | 42/47 | 41/47 | — | 47_margins |
| one-page-rotated-180-degrees | 42/47 | 41/47 | — | 17_matched_runs |
| 343_air_waybill | 39/47 | 38/47 | — | 47_margins |
| 402_calendar_month_grid | 46/47 | 45/47 | — | 42_justification_edges |
| eq-display-02 | 35/42 | 34/42 | — | 26_text_overlap |
| 405_sheet_music_lyrics | 37/42 | 36/42 | 45_char_accuracy | 43_within_10pt_x, 47_margins |
| Prakashan_Print_Fidelity_Handbook | 29/47 | 29/47 | 26_text_overlap | 13_text_colours |
| Account_Opening_Form_Fillable_filled | 24/47 | 25/47 | 05_chars_extra | — |
| academic-paper-ieee-2col-abstract | 38/47 | 39/47 | 23_line_pitch | — |
| script-tamil-01 | 40/47 | 41/47 | 04_chars_missing | — |

## The .txt gate — one check lost

`restamp_txt.py --run` then `--report`: **0 newly clean, 1 newly failing** —
`newsletter-3col-header-footer` now fails `t08_line_order`. .txt clean stays 240 of 244.

## Verdict

NO DOCUMENT GETS WORSE forbids it (a clean document went unclean in Google, and a .txt check was
lost). Reverted: `PdfToWord.java`, the 51 store records and the txt score log restored from HEAD,
engine rebuilt at `108b18688a15b3fc`, corpus reconverted 244/244, `regress.py --check` PASS,
`txt_gate.py --gate` 240 of 244 clean, `gverify.py --report` 28 Google / 75 LibreOffice, refused 0/0.

Row is at 3 of 10 attempts. Do not rebuild this patch again.
