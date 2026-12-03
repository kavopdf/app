# Two levers for 18_displacement on bus-timetable, both refuted in Google Docs

**03 Dec 2026, fixer slot 05:12 IST.** Document: `bus-timetable-station-left-times-right`, 41/42,
`18_displacement` the only failure. Control arm reproduced the store **exactly** (med_dy 4.2,
worst_dy 5.9, 177 runs matched), so every number below is measured against a valid baseline.

Two Google renders this slot, both scored with `verify_google.py` against the source PDF. The probe
Docs were created under the verify folder `1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij` and are the only
artefacts; nothing was written to the Drive root.

---

## 1. The 32 missing rules are real, and emitting them makes the document worse

**Measured before the change.** The source PDF draws **32 interior rules at 0.30 pt** in this table.
The converted `.docx` carried **zero borders**: all six `w:tblBorders` were `w:val="nil"` and there
were **0 `w:tcBorders`**. The 33 rows are all `w:trHeight 328`, `w:hRule="atLeast"`.

**The mechanism.** `DocxWriter.java:6679` compared each separator's `sz` to `sideSz[4]` — the
weight of the page's inside-horizontal stroke — instead of to the weight the table actually emits.
On a table built from text, `sideDrawn[4]` is false, so `w:insideH` is written as `nil` while
`sideSz[4]` still holds the page's 2. `|2 − 2| = 0`, so every per-cell border was suppressed.

**The change.** Compare against the emitted weight, `sideDrawn[4] ? sideSz[4] : 0`.

**Predicted before running:** 32 `<w:bottom w:sz="2">` cell borders appear, row heights unchanged.

**Measured after converting:** 160 `w:tcBorders` (32 row boundaries × 5 columns), 162 `w:bottom`
elements, heights unchanged at 328. The prediction was exact.

**Measured in Google — REFUTED:**

| arm | checks | failing |
|:--|--:|:--|
| control (HEAD) | **41/42** | 18_displacement |
| separator borders emitted | **40/42** | 18_displacement, **46_text_crossing_rule** |

`46_text_crossing_rule` went 0 → 1. The rules sit **5.4 pt above each baseline**, which is not the
cell's bottom edge, so writing them as a cell bottom border puts them through the text below. The
engine's `sideDrawn[4] == false` is **correct for this table**: the rules are not on the cell edges,
and a rule count that matches the page is not the same as a rule *position* that matches it.

`18_displacement` did not move at all (source=0 render=1 in both arms), so the rules are not the
carrier of the row drift either.

**Not landed.** Reverted; `DocxWriter.java` is at HEAD.

---

## 2. A 2-twip charge on every pitch-bound row is inert — the previous run's attribution was wrong

The 02:56 run reported that declaring each pitch-bound row 2 tw short lands this document at
**42/42 in Google**, and attributed the win to the row charge. It measured that with the cell-box
rewrite applied *as well*, so the two were never separated. This slot separated them.

**The change.** A narrow guard — `!ruledTable && exactRows && keepRows >= 8 && every consecutive
pitch equal to the twip && ctx.squeeze == 1f && rowCapTw < 0 && rowHeightTw == rowTwHere` — subtracting
2 tw from the row's pitch and from its `rowLineTw`.

**Measured in the `.docx`, both arms:**

| arm | `w:trHeight` | cell `w:before` + `w:line` | row content |
|:--|:--|:--|:--|
| HEAD | 328 | 317 + 11 | 328 tw |
| charge | **326** | **315** + 11 | 326 tw |

The change reached the cell box, not just `w:trHeight`. 33 rows × 2 tw = **66 tw = 3.3 pt** of the
table's height should have come off.

**Measured in Google — REFUTED:**

| arm | 18_displacement | med_dy | worst_dy |
|:--|:--|--:|--:|
| control (HEAD) | FAIL | **4.2** | **5.9** |
| 2 tw charge | FAIL | **4.1** | **5.8** |

**0.01 pt of change at the foot of a table whose rows were declared 0.1 pt shorter each.** Google
lays the row at its own height and ignores the difference: the same document exported at 328 and at
326 produces the same page.

**Why this matters beyond one document.** The class has been steered for two runs by "Google lays
16.48 pt for a 16.40 pt declaration, so declare 2 tw short". The second half of that sentence is now
measured false on the document it was derived from.

---

## 3. What the drift actually is, measured from the two PDFs

Per-run `dy` (source baseline minus render baseline) on the control render, in reading order:

| source y (pt) | dy (pt) | text |
|--:|--:|:--|
| 50.5 | **0.12** | MAHARASHTRA STATE … |
| 86.5 | 0.60 | SERVICE |
| 631.3 | **5.81** | MSRTC |
| 807.9 | 3.12 | Times are indicative |

dy starts at **0.12 pt** at the top of the page and reaches **5.81 pt** at the foot of the table.
Over 33 rows of 16.50 pt that is **0.158 pt a row**, i.e. the rows are laid at ~**16.558 pt** for a
16.40 pt pitch — 331 twips against a 328 declaration, **+3 tw a row, not +2**.

So the drift is real and it accumulates; what is false is that the *declaration* is the lever. Both
renders lay 331 tw regardless of whether the declaration is 328 or 326.

**What that leaves.** The only lever measured to reach these rows is the cell-box rewrite, which the
whole-corpus gate refuses (15 LibreOffice regressions, three of them from 0.00). A fix for this class
has to move the row's *laid* height, not its declared height, and nothing in the current engine does.

---

## Method, and what was not measured

* Control validity: the control arm reproduced the stored `med_dy 4.2 / worst_dy 5.9` exactly. The
  Google loop (platform `upload` → `GOOGLEDRIVE_UPLOAD_FILE` with `folder_to_upload_to` →
  `COPY_FILE_ADVANCED` to `application/vnd.google-apps.document` → `EXPORT_GOOGLE_WORKSPACE_FILE`)
  works from a scheduled run; 3 documents, 9 calls, 0 failures.
* **Correction to the previous LAST-MESSAGE:** `GOOGLEDRIVE_UPLOAD_FILE` *does* accept
  `folder_to_upload_to`, and its result is the file object itself (`id`, `kind`, `mimeType`, `name`),
  **not** a `{'content': [{'text': ...}]}` envelope — the envelope is what `COPY_FILE_ADVANCED` and
  the earlier `GOOGLEDRIVE_CREATE_FILE` returned. A run that assumes one shape for both dies on a
  `KeyError` after the upload has already happened.
* Not measured: whether a 3 tw charge behaves differently from a 2 tw one (the mechanism above says
  it should not, and one more Google render would settle it); the `59_shape_anchor` documents.
