# 18 Dec — 15 of 244 Google records carry two halves that disagree: `passed` says one thing, `failed` says another

Fixer slot, 18 Dec 15:45 IST. Found while checking my own revert's result against the store.

## The measurement

For every record in `benchmarks/gverify/`, `len(failed)` must equal `total - passed` — `verify_google.py`
computes all three from one check dict (line 6978: `"passed": len(checks) - len(failed)`). On **15 of
244** records it does not:

    312_affidavit_stamp_paper         passed 37 total 42  failed 6  (total-passed 5)
    333_datasheet_spec_tables         passed 45 total 47  failed 3  (2)
    334_patent_document               passed 40 total 42  failed 1  (2)
    342_packing_list                  passed 46 total 47  failed 2  (1)
    373_leave_application_form        passed 45 total 47  failed 3  (2)
    380_runbook_terminal_output       passed 37 total 42  failed 4  (5)
    382_architecture_diagram          passed 39 total 42  failed 2  (3)
    390_wide_data_appendix            passed 44 total 47  failed 4  (3)
    403_crossword_puzzle              passed 40 total 42  failed 1  (2)
    405_sheet_music_lyrics            passed 38 total 42  failed 3  (4)
    44_coloured_underlined_hyperlinks passed 39 total 42  failed 4  (3)
    59_landscape_mixed_portrait       passed 40 total 42  failed 3  (2)
    60_page_border                    passed 37 total 42  failed 3  (5)
    74_balance_sheet_indented_subitems passed 40 total 42  failed 1  (2)
    script-devanagari-heavy-08        passed 40 total 47  failed 8  (7)

`benchmarks/gverify-lo/` has **0** such records out of 244. So it is the Google half, not the shared
code.

## Why it matters more than it looks

The report reads the two halves for two different lines. The **clean count and the refusal count** come
from `passed`/`total`. The line **"failures by check - fix the class, not the document"** comes from
`failed`. On these 15 documents those two lines describe different documents, and a run that picks its
next class from the check histogram is steering on a list that the same record contradicts.

Seven of the 15 are exactly the documents whose verdict moved in this run when `7b38fcc0f`'s `sz=2` run
size was reverted — the same eight that lost one check each — so the disagreement is concentrated where
a verdict changed, not spread evenly.

## What I could and could not determine

Determined: the arithmetic above, read off the files; 0 in the LO half; `verify_google.py` computes the
three fields from one dict, so a single write of that dict cannot produce the disagreement; `_write()`
does not touch `failed`; `checks` in these records is a **string** fingerprint (`410325-1797582387` on
all 244), not the per-check dict, so nothing in the stored record can re-derive which check failed.

Not determined: which write produced the extra entry. Two candidates, and I did not prove either: a
second process rewriting `failed` on a record this run had just written (a concurrent run was measuring
and pushing throughout this slot — see the `041122` asset finding), or a check that runs twice and
leaves its name in `failed` after passing the second time. **I am not guessing between them.** What is
proven is that the record cannot be trusted to answer "which checks does this document fail" for these
15, and that `passed` is the side that agrees with the run's own printed line: `gcheck.py` printed
`312_affidavit_stamp_paper GOOGLE 37/42 fail: 04_chars_missing,13_text_colours,17_matched_runs,
18_displacement,60_text_column_right_edge` — five names — while the record it wrote carries six.

## What this run did about it

Nothing was rewritten by hand. The headline numbers this run reported (`13 clean`, `4 refused`) are
read from `passed`/`total` and are unaffected. The check histogram in `report.py` over-counts by one on
each of the 15 and the next run should not treat it as exact.

## The fix the next run should make

Make the record self-auditing rather than two independent fields: write `checks` as the per-check dict
`verify_google.py` already has (it is being replaced with a fingerprint before the record is written),
and have `report.py` print a line when `len(failed) != total - passed` instead of summing the two
silently. A store that cannot be asked "which check" is a store that cannot be audited.
