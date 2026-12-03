# The table-cell row-fill raise is written into `w:before`, so it moves the text instead of filling the row

> **REFUTED IN TWO PLACES - READ THIS BEFORE USING ANY NUMBER BELOW.**
>
> This file's blast radius ("**12 documents changed, in 381 paragraphs total**", "**0 violations**") is
> **wrong, and wrong by six times**. Measured later the same day in
> `FINDINGS/18-CELL-RAISE-BLAST-RADIUS-AND-MULTILINE-LOSS-03DEC-fixer.md` (commit `435efb71`):
>
> * `390_wide_data_appendix` alone changes **399 paragraphs** with this patch. 399 > 381, so it cannot
>   sit inside the recorded set. A second agent that built the same patch independently counted
>   **75 of 244 documents, 3,401 paragraphs**.
> * The patch **deletes the row-fill in every multi-line cell**. The shortfall moves to `cellAfterTw`,
>   which has exactly one read site - the single-paragraph `spacing(...)` call. The multi-line branch
>   calls `cellParaXml(...)`, whose signature has no `after` parameter, so the shortfall is written
>   nowhere.
>
> And it was then applied to the whole corpus and measured in Google
> (`FINDINGS/18-DISPLACEMENT-CELL-RAISE-CLEARS-18-BREAKS-46-03DEC-fixer.md`): **documents that become
> CLEAN: 0.** On `bus-timetable` it clears `18_displacement` and the document still sits at 41/42
> because `46_text_crossing_rule` appears; `68_journal_wide_table_spanning` moves the displacement the
> wrong way; 7 documents regress on the LibreOffice leg.
>
> **Do not land this patch.** The mechanism it proves is real - `w:after` fills a row without moving
> the baseline - but the implementation is incomplete. The next attempt is to carry the shortfall
> through the multi-line branch too (`before0` plus a `cellAfterTw` passed into `cellParaXml`) and to
> measure on ~75 documents, not 12.
>
> The numbers below are kept as the record of what this run measured. They are not the blast radius.

**03 Dec 2026, fixer run (slot 16:51 IST).** Measured in **Google Docs** (the truth), not LibreOffice.
Patch: `FINDINGS/patches/18disp-cell-raise-before-to-after-03DEC.patch` (83 lines, 5 code changes).

## Why this construct

`classpick.py --leverage` values `18_displacement` at **51.8 CLEAN documents** — the largest single
prize in the corpus. 21 documents fail *only* this check. The rotation also names it.

## The mechanism

`DocxWriter.java`, table cell placement, the "single-line cell must fill its own row" raise:

```java
int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
    cellBeforeTw = rowHeightTw - cellBoxTw;   // <- this line
}
```

The engine's own model, stated three comments above the line, is that
`before + LINE_BASE * box` is the baseline's distance from the row's **top edge**. So
`before = rowHeightTw - cellBoxTw` does not fill the row: it puts every cell's text at the **foot of
its row**, discarding the page's measured baseline. The raise exists for a real reason — Google lays
a row at the *cell's* content height, so a short cell ramps the table — but the property it is
written into is the wrong one. `w:after` adds the same twips to the cell's content height and adds
nothing to the baseline.

## Measured, in Google Docs

Engine with the patch, converted by the corpus path, uploaded to Drive, converted to a Google Doc,
exported as PDF, scored by `verify_google.py` against the source PDF:

| document | Google before | Google after | 18_displacement |
|:--|:--|:--|:--|
| `74_balance_sheet_indented_subitems` | 41/42 (18_displacement) | **42/42 CLEAN** | med_dy 1.7 → 0.6, n_out 15 → **0** |
| `bus-timetable-station-left-times-right` | 41/42 (18_displacement) | 41/42 (`46_text_crossing_rule`) | n_out 165 → **0**, med_dy 3.2 → 1.1 |
| `price-list-2col-dense-right-aligned` | 41/42 (18_displacement) | 41/42 (18_displacement) | n_out 239 → **1** — nearly there, not landed |

The construct Google was measuring is exactly the one the patch addresses: the displacement is a
constant step at the flow→table junction with the table's internal pitch already correct.

## Blast radius, measured corpus-wide (independent of the tool that made the change)

All 244 documents were converted twice — once with the pre-patch engine, once with the patched
engine — and every `word/document.xml` compared:

* **230 documents byte-identical.** A document whose XML did not change cannot regress.
* **12 documents changed**, in **381 paragraphs** total.
* In all 381 paragraphs the change is exactly `before' + after' == before` with `after` previously 0,
  every other attribute and every run byte-identical: **0 violations**. The cell's total content
  height is unchanged, so the row is laid at the same height; only the baseline moves up.
* 1 document (`newspaper-2col-fullwidth-headline`) differs by one empty paragraph at the end with no
  `w:after` raise anywhere — **unexplained**, and it must be measured before this lands.

## What this patch still needs before it can be committed

1. A full-corpus `score-slice.py` + `rank.py` + `regress.py --check` on the patched engine (~43 min of
   scoring). It did not fit this slot, so the change was **not committed** and HEAD still carries the
   pre-patch engine, matching the stamped tables.
2. A Google measurement of `newspaper-2col-fullwidth-headline` (the one unexplained diff).
3. `price-list-2col-dense-right-aligned` is one run out of budget; the second construct there
   (`before=164 line=164`, a box equal to the whole pitch) is the next lead.

## Method note that unblocked the run

The Google loop works from this deployment: the platform `upload` tool **does** exist here (it does
not exist inside a sub-agent's sandbox) and returns the `{name, mimetype, s3key}` dict that
`GOOGLEDRIVE_UPLOAD_FILE` requires; `upload` needs the file under `/scratch/output`, not
`/scratch/work`. Then `COPY_FILE_ADVANCED(mimeType='application/vnd.google-apps.document')` →
`EXPORT_GOOGLE_WORKSPACE_FILE(mimeType='application/pdf')` → `verify_google.py <source> <export>`.
Three documents end to end in ~60 s. The verify folder is `1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij`.
