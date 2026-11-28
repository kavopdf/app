# THE ROW RUNG DELIVERS 4.6-6.7 pt OF PAGE FOR 10 TWIPS OF DECLARATION, AND NO CONSTANT FITS BOTH DOCUMENTS

Measured 28 Nov, Google Docs, six Drive renders in one slot, engine `a05b20eb05fe0fc8` (HEAD).
Scores are `verify_google.compare` on the exported PDF — the instrument that writes
`benchmarks/gverify/`, not a local proxy.

## Why this was tested

The 18_displacement subagent grouped the class into four shapes and named one engine change: make the
pitch rung conditional on the declaration being above the source pitch, because five documents ramp at a
constant per-row rate. Its cheapest refutation test was `ROW_RUNG_UNDER_TW = 0` on two of them. This is
that test, run in Google rather than LibreOffice.

## The measurement

`ROW_RUNG_UNDER_TW` at `app/.../DocxWriter.java:54`, applied at `:6601`. Two settings, same engine,
same source PDF, same export path, same verifier.

| document | rung = 10 (HEAD) | rung = 0 | what moved |
|:--|:--|:--|:--|
| `306_clinical_protocol_synopsis` | **41/42**, med_dy **-0.4**, worst **6.6**, 75 runs | **40/42**, med_dy **+6.3**, worst **56.3**, 75 runs | worse: med +6.7 pt, worst +49.7 pt, and 59_shape_anchor 0 -> 1 |
| `eway-bill` | **41/42**, med_dy **-2.7**, worst **4.7**, 129 runs | **41/42**, med_dy **+1.9**, worst **6.6**, 129 runs | median better by 0.8 pt, worst worse by 1.9 pt; still fails 18 |

Both documents fail 18_displacement at both settings. Neither is closed, and 306 loses a second check.

## What the two points say

Read as a line in the rung `r`:

    dy(306) = +6.3 - 0.67 * r      dy = 0 at r = 9.4   (HEAD is at 10, dy = -0.4)
    dy(eway) = +1.9 - 0.46 * r     dy = 0 at r = 4.1   (HEAD is at 10, dy = -2.7)

Ten twips of declaration is worth 4.6 pt of page on `eway-bill` and 6.7 pt on `306` - a 9x to 13x
amplification, because the rung is applied **per ruled row** and Google lays roughly 0.75 pt of row for
10 twips (the engine's own comment at `:6556` measured 1.5x the declaration's change; 7 ruled rows at
0.75 pt is 5.25 pt, which is the 4.6 pt observed).

**So the rung is a coarse instrument aimed at a fine correction, and its page-level effect is
proportional to the document's ruled-row count.** That is why no single constant fits: the optimum is
9.4 twips on one document and 4.1 on the other, and the ratio of the two optima (2.3) is close to the
ratio of the two amplifications (1.46) only if the row counts are close - they are not, which is the
whole point.

## Refuted, and the lead it leaves

- **Refuted:** "the rung fires on rows whose declaration already equals the source pitch, so making it
  conditional fixes the ramp." Removing the rung entirely makes 306 worse by 6.7 pt of median and costs
  it a check. The rung is load-bearing on the document the hypothesis was built from.
- **Also refuted, and this one cost nothing to catch before it was built:** "scale the rung by
  `1/pageRuledRowCount` so it delivers a constant number of points." A constant page correction cannot
  be right either, because the correction the two documents need is **not the same**: +6.3 pt on 306
  against +1.9 pt on `eway-bill`. A constant, a row-scaled constant, and a per-document constant are all
  the same shape of answer, and the two measurements say the answer is not a rung at all.
- **The lead:** the rung is a 9x-13x amplifier being used as a fine trim, which is why it can only ever
  be right on one document. The residual it is cancelling is created earlier - in the row's declaration
  against the source pitch - and the place to remove it is there, at the declaration, where one twip buys
  one twip. Until that is measured, the rung's 10 twips should be treated as a document-specific
  constant, not a construct.
- **Next run's first test, stated so it can fail:** declare each pitch-bound row at the source row pitch
  (`rowEdge[r+1] - rowEdge[r]`, already computed in this loop for `footRoom`) and set the rung to 0.
  Prediction: `306` med_dy returns to within 1 pt of 0 and `eway-bill` within 1 pt of 0 at the same
  setting, because both are then declaring the page's own pitch. Refutation: either document moves
  further from 0 than it is now, or a third document that is clean today stops being clean.

## The Google loop this run proved (the pipeline's stated blocker)

`BLOCKERS.md` 28 Nov 12:15 says no engine change on the .docx side can be measured in Google in the slot
it is built, because the upload call needs an `s3key` a fixer run cannot mint. It can. Six renders this
run, all `status: ok`, ~40 s each wall-clock for the Drive half:

    upload(path="/scratch/output/gv/<name>.docx",
           tool_slug="GOOGLEDRIVE_CREATE_FILE", toolkit="googledrive")   # platform tool -> s3key
    GOOGLEDRIVE_CREATE_FILE(name=..., mimeType="application/vnd.google-apps.document",
        file_to_upload={"name": "<name>.docx", "mimetype": <docx mime>, "s3key": s3["s3key"]},
        parents=["1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij"])                 # note: parents, not parent_folder_id
    GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=<doc id>, mimeType="application/pdf")
    # artifacts[0].workspace_path is the local PDF; score it with verify_google.compare

The parent run can mint the s3key; a delegated subagent cannot (`/scratch/output` is refused to it). The
loop is proven by cross-check, not by assertion: fresh renders of all three documents reproduce the
committed store to the digit - 306 med_dy -0.4 / worst 6.6 / 75 runs, eway-bill -2.7 / 4.7 / 129,
bus-timetable +4.2 / 5.9 / 177.

## `dy.py` and the check disagree, and the check is right

`dy.py` reported med -2.27 for `306_clinical_protocol_synopsis` where `18_displacement` reports -0.4 on
the same PDF. `dy.py` medians over every matched run; the check pairs per page. Do not quote a `dy.py`
median as the check's number.
