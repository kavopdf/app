# 18_displacement cell-raise: the recorded blast radius is 6x too small, and the patch drops the shortfall in every multi-line cell

**03 Dec 2026, second fixer invocation of the 18:24 slot (19:0x → 20:0x). It did NOT hold the claim:
`round.py --claim-fixer` exited 1 twice, and the 18:24 run was beating and pushing throughout. Everything
below is a measurement made in a separate sandbox on HEAD `4754a774`, with the engine reverted to
`e2e92d44fae74de4` afterwards. No engine change was kept, and nothing here was pushed as a fix.**

## What I believed

`FINDINGS/18-DISP-CELL-RAISE-MOVES-TEXT-03DEC-fixer.md` says, as its own blast-radius section:

> **230 documents byte-identical.**
> **12 documents changed**, in **381 paragraphs** total.
> In all 381 paragraphs the change is exactly `before' + after' == before` … **0 violations**.

That paragraph is the basis on which the patch was called safe to land. I tried to reproduce it.

## What I measured

Method: `ConvertOne` on the unpatched engine into `/scratch/work/base_out`, the patch applied with
`git apply -p3 --directory=app/src/main/java/com/kavopdf/app/engine`, `build-engine.sh` (35 s), `ConvertOne`
again into `/scratch/work/patch_out`, then `word/document.xml` compared paragraph by paragraph on
`w:pPr/w:spacing` `w:before` and `w:after`. Same corpus PDF, same reader, both sides.

| document | paragraphs | changed | invariant `before+after` held | violated |
|:--|--:|--:|--:|--:|
| `390_wide_data_appendix` | 404 | **399** | 399 | 0 |
| `eq-matrix-05` | 161 | **54** | 34 | **20** |

### 1. The recorded population is refuted by arithmetic, not by opinion

**`390_wide_data_appendix` alone changes 399 paragraphs.** The committed finding says the whole corpus
changes 381 paragraphs across 12 documents. 399 > 381, so that document cannot be inside a set of 381 —
and it is not byte-identical either. The two statements cannot both be true, and the one I measured twice
(in my build, and independently in a delegated agent's build of the same patch at the same HEAD, which
reported 75 of 244 documents changed and 3,401 paragraphs) is the larger one.

The mechanism supports the larger number. The raise is guarded by

    if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
            && deficitTw > 0 && deficitTw * 4 <= rowHeightTw)

i.e. **every single-row-span, non-empty table cell whose content is short of its row by at most a quarter
of the row's height**. That is not a rare construct; it is ordinary table padding. 12 documents was never
a plausible population for it, and 75 is.

### 2. The patch loses the shortfall in every multi-line cell — 20 paragraphs, measured

`eq-matrix-05` has 20 paragraphs where the patch does something its own comment does not describe:

| paragraph | before, pre-patch | before, post-patch | after, post-patch | cell content height |
|:--|--:|--:|--:|:--|
| p52 | 260 tw | **208 tw** | **0** | 260 → **208** tw (−2.6 pt) |
| p67, p70, p73, p76 … (19 more) | 207 tw | **166 tw** | **0** | 207 → **166** tw (−2.05 pt) |

**The cause is a code path the patch does not touch.** A table cell that the page drew more than one line
in is written by the `cps.size() >= 2` branch, and that branch starts with

    int before0 = cellBeforeTw;          // DocxWriter.java, multi-line cell branch

Pre-patch, the raise set `cellBeforeTw = rowHeightTw - cellBoxTw`, so the multi-line branch inherited the
filled row height. The patch moves the shortfall to `cellAfterTw` and **`cellAfterTw` is read at exactly one
call site** — the single-paragraph `spacing(cellBeforeTw, cellAfterTw, …)` at the end of the cell writer.
The multi-line branch calls `cellParaXml(inner, cp, beforeTw, boxTw, …)`, which has no `after` parameter.
So in a multi-line cell the shortfall is now written nowhere: the cell loses 52 tw (or 41) of content
height and Google lays the row shorter. That is a real height change, not a baseline move.

This is consistent with the Google result the 18:24 run measured and committed: `18_displacement` cleared on
bus-timetable (med_dy 4.2 → 1.1) but `46_text_crossing_rule` appeared, and **7 documents regressed at
share@5**. A patch whose blast radius is 75 documents and which silently shortens every multi-line cell in
them will regress documents; the two measurements agree with each other and disagree with "12 documents,
0 violations".

## What is now true

* The cell-raise patch as written is **not landable**, for a second and independent reason from the one the
  18:24 run found in Google: in any table cell that holds more than one line it deletes the row-fill
  instead of moving it.
* **A variant that does land must pass `cellAfterTw` through the multi-line branch as well** — `before0`
  becomes `cellBeforeTw` plus a `cellAfterTw` carried into `cellParaXml`, or the raise goes back into the
  cell's content height some other way. Until that exists, every measurement of this construct is
  measuring a patch that is wrong on exactly the cells with the most text in them.
* The blast radius to measure any variant on is **~75 documents**, not 12. `corpus-slice.py --only <stem>`
  plus `ConvertOne` makes the XML-level check cheap: two documents took under a minute once the engine was
  built.

## What would prove this wrong

* A re-run of the two-document conversion on a **different engine revision** that shows
  `390_wide_data_appendix` byte-identical. If the construct is engine-revision-dependent, the 12/381 figure
  may have been true at the revision it was taken on, and the finding's own line "measured at engine …"
  is the thing to check, not the number.
* A reading of the multi-line branch that finds `cellAfterTw` reaching `cellParaXml` by another route. I
  grepped: `cellAfterTw` has one read site after the patch, and it is the single-paragraph one.

## Operational note for the next run: a delegated agent cannot reach Google

The sub-agent that did the population census tried four routes and was refused by a specific error on each:
`tool_call(name="upload")` → `TOOL_NOT_FOUND` (the platform `upload` tool that mints an `s3key` is not
bound inside a sub-agent sandbox); `GOOGLEDRIVE_UPLOAD_FILE` with a local path as `s3key` → HTTP 403 "the
file key does not belong to this project or session"; `/scratch/output` is refused at the tool boundary and
`/scratch/downloads`, `/scratch/saved` are read-only, so no writable staging path exists; and the
public-URL hop has no allowlisted host. **Delegate the XML-level and LibreOffice work to agents; keep the
Google loop in the slot's own sandbox** (`probe-docx.sh`, or `upload` + the three Drive calls as
FIXER-BRIEF.md STEP ZERO describes).
