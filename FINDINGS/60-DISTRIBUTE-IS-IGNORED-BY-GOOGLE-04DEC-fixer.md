# `w:jc="distribute"` is IGNORED by Google Docs - measured 4/4 in the truth renderer

**04 Dec 2026, fixer run. Engine `6c932780c45671c4` in the tree at measurement time.**

## What was believed

`60_text_column_right_edge` was believed to be a face-metric artefact with no engine fix (01 Dec
finding), or a second charge of the vertical construct. An agent found a third possibility and a
patch for it: the engine writes `w:ind w:left` and leaves the paragraph's right boundary at the
**paper edge** (595.28 pt) on every body line, and pays the page's justification shortfall back as
run-level `w:spacing` - which Google ignores. The proposal was to state the right edge the page
actually drew, as `w:ind w:right` + `w:jc="distribute"`.

## What was measured

On the **local** instrument (LibreOffice, `soffice --headless` + `verify_google.py --docx`), the
patch worked, and worked well - on four of the five documents that fail `60` alone:

| document | arm | before (max x1, pt) | after |
|:--|:--|--:|--:|
| `313_power_of_attorney` | face substituted | 450.98 (fails) | 540.07 (**passes**) |
| `321_auditors_report` | face substituted | 442.00 (fails) | 540.12 (**passes**) |
| `316_contract_with_schedules` | face substituted | 509.24 (fails) | 540.26 (**passes**) |
| `370_offer_letter` | face substituted | 478.22 (fails) | 539.55 (**passes**) |

`302_radiology_report` was unchanged and correctly so - its body block is ragged right, so the page
stated no edge to declare.

**That table is LibreOffice, and LibreOffice is the proxy the user never opens.**

## The truth renderer says no

The four patched `.docx` were uploaded, converted and exported by Google Docs (3 calls per document,
`GOOGLEDRIVE_CREATE_FILE` -> `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`), and each export was scored
against its source PDF with `verify_google.py --docx <patched.docx>`:

| document | store (baseline, Google) | patched, Google | 
|:--|:--|:--|
| `313_power_of_attorney` | 41/42, fails `60` | **41/42, fails `60`** |
| `316_contract_with_schedules` | 46/47, fails `60` | **46/47, fails `60`** |
| `321_auditors_report` | 41/42, fails `60` | **41/42, fails `60`** |
| `370_offer_letter` | 46/47, fails `60` | **46/47, fails `60`** |

Four documents, three shapes (a stamped deed, a contract with schedules, an audit report, an offer
letter with a salary table). Identical passed count, identical failure set, every time.

The patched `.docx` do carry the construct - `grep -c 'w:jc w:val="distribute"'` gives 7, 4, 10 and 1
paragraphs respectively - so this is not a build that failed to apply. **The construct reached the
output and Google ignored it.** That is category 2 of the four-category test in `FIXER-BRIEF.md`.

## What is now true

**Google Docs imports a `w:jc="distribute"` paragraph as plain left alignment.** The right edge
stays wherever the reader's resolved face puts it, exactly as before the patch.

This is the sharpest instance of the trap non-negotiable 1 exists for: a patch that moved four
documents from FAIL to PASS in LibreOffice moved **zero** in Google. A run that had trusted the
proxy would have shipped an engine change, claimed 4 documents, and been wrong about all four.

`google_safe.py` now carries the construct in `IGNORED`, so the gate refuses any future commit that
spreads it. The current corpus contains **0** instances across 243 `.docx`, so the entry costs
nothing today and closes the hole.

## What this does NOT settle

`60_text_column_right_edge` is still open on all five solo documents. What is now excluded is one
whole family of fixes: **any** approach that states the right edge through a paragraph-level
justification construct. The remaining question is narrower and is where the next run should start:

- Google honours `w:ind w:right` on its own (it is not on the ignored list) but without a
  justification it only changes where a line *may* break, not where a short line *ends*. So the
  shortfall has to be paid in a construct Google reads: not `w:spacing` (ignored), not `w:jc`
  (now measured ignored). The candidates are **per-run `w:sz` scaling**, an explicit **`w:tab`
  right-aligned tab stop at the drawn edge**, or **splitting the run at the shortfall and inserting
  a real `w:r` of thin spaces**. A right tab stop is the cheapest to test and is the one the engine
  already uses elsewhere for right-aligned numbers.
- The honest alternative, if all three fail: `60` is a face question and the fix is to make the
  reader resolve the source face (`53_embedded_faces`), not to move the edge.

**What would prove this finding wrong:** a Google round trip of a `w:jc="distribute"` paragraph
that *does* land its right edge at the declared `w:ind w:right`. The four documents above are the
test; none of them did.

## Cost paid on the way

The first patch version had no slack and cut the last glyph: `26_text_overlap` fired on 313 (4
wrapped lines) and 321 (8). A 2 pt `EDGE_SLACK_TW` removed it. That is category 3 - the construct
reached the output, the renderer honoured it, and the number was wrong - and it was measured in the
proxy, which is the only place it ever worked.
