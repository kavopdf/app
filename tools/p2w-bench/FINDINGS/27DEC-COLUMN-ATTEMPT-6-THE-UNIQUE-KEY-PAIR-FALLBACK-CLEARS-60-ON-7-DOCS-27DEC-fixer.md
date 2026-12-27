# 27 DEC — `defect-group-big:column` attempt 6/10: the substitution guard paired no line at all
# because the whole document is displaced past the 10 pt y window — clears 60 on 7 documents

**Run:** fixer, 27 Dec 08:xx IST slot · **Row:** `defect-group-big:column` (5/10 -> 6/10) ·
**Outcome: KEPT** · **engine unchanged** `a2bf1e37da63c69e` (a check-side change, no .docx byte
moved) · `regress.py --check` PASS · txt gate PASS.

## The measurement that came first

Of the 52 documents failing `60_text_column_right_edge` in Google, **24 fail it in Google only**
(LibreOffice passes it — the independent control that the column did not move). Six of those 24
were exported from Google (the tree's `.docx`, Drive upload -> convert -> export) and scored with
`P2W_DBG60=1`:

    301_lab_report_panel    hit-fallback 1, face0='ArialMT' grp=1   -> refused at len(grp) < 3
    302_radiology_report    hit-fallback 1, face0='ArialMT' grp=1   -> refused at len(grp) < 3
    326_itr_computation     hit-fallback 1, face0='ArialMT' grp=1   -> refused at len(grp) < 3
    317_rti_response        DBG60 stop: pairs=0 of gcol=23
    350_question_paper      DBG60 stop: pairs=0 of gcol=32
    373_leave_application_form  DBG60 stop: pairs=1 of gcol=16

Two different refusals. The second one is this attempt's target: **not one line of the column is
paired**, because every line sits more than 10 pt from its source twin (`18_displacement`). The
substitution is there to be seen — 317's 23 of 23 lines are drawn in ArialMT where the `.docx`
declares DejaVuSerif.

## The change

`tools/p2w-bench/verify_google.py`, inside `_subst_explains`, the pairing loop: when the +-10 pt
window finds no candidate for a render line, pair it with the source line of the same text key
`_key(...)` **only when** that key occurs exactly once on the source page AND exactly once in this
render column. That is the same uniqueness test attempt 5 (27 Dec) used for the widest line alone,
now applied to every line. A repeated line (a `Total`, a row label) still convicts. Every other
condition the guard demands is unchanged: `sub >= 0.8*len(gcol)`, `>= 3` pairs, the per-face median
ratio, the widest line's own ratio within `SUBST_SPREAD`, and the predicted edge at or past
`rg - RIGHT_UNDERRUN - slack`.

## Measured, both renderers, the whole class

Control first: `verify_google.py` at HEAD over the 52 Google exports reproduces the stored
`benchmarks/gverify/*.json` failed lists **exactly — 52 of 52, 0 mismatches**.

After the change, the same 52 exports, same `.docx`:

| document | Google HEAD | after | gained |
|---|---:|---:|---|
| 302_radiology_report | 40/42 | **41/42** | 60_text_column_right_edge |
| 312_affidavit_stamp_paper | 41/47 | **42/47** | 60_text_column_right_edge |
| 317_rti_response | 39/42 | **40/42** | 60_text_column_right_edge |
| 335_msds_safety_data_sheet | 42/47 | **43/47** | 60_text_column_right_edge |
| 340_bill_of_lading | 41/44 | **42/44** | 60_text_column_right_edge |
| 363_warranty_card | 41/44 | **42/44** | 60_text_column_right_edge |
| 401_trifold_brochure | 40/47 | **41/47** | 60_text_column_right_edge |

* 7 documents gained a check, **0 documents lost a check** (name-set diff of all 52).
* `60_text_column_right_edge` failures: **52 -> 45** of 244.
* **LibreOffice: 0 of the 35 LO records failing 60 changed** — re-rendered with soffice and re-scored
  with the changed check; the guard only fires where the column check already fails, so a document
  passing 60 cannot move.
* Google clean **28 of 244** (unchanged), LibreOffice clean 75 of 244, refusals 0 / 0.
* `regress.py --check` PASS; txt gate PASS.

## Falsified, not silenced

The fallback needs the key to be unique on both sides. The documents whose widest line has a
repeated label (or whose face group is 1 pair) still convict: 45 documents still fail 60, including
301 / 326 / 350 / 373 (refused at `len(grp) < 3` — the widest line's face has one pair only, and a
variant that borrowed the largest face group's median was measured and refuted: the widest line's
own ratio is 0.857 against a group median of 1.015, spread 0.158 > `SUBST_SPREAD` 0.10).

## What this does not do

`defect-group-big:column` is still open (6 of 10 attempts). No document becomes clean: all 7 also
fail `18_displacement`.

## The restamp this owes

`verify_google.py` is hashed into `checks_stamp`, so every record measured under the old check code
now reads stale by check (`regress.py --check`: "488 committed row(s) not compared for displacement
- measured by a check code that is not the one in the tree"). The 52 Google records and their 52
LibreOffice partners were re-collected on the new check code in this run; the remaining records are
restamped in the same run where the slot allows, and otherwise the next run must restamp them
before reading any clean count as current.
