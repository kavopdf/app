# 17 Dec — the trailing shape-carrier paragraph costs exactly one sheet, and the three multi-sheet refusals are NOT one mechanism

Probe run in the 17 Dec fixer slot, Stage A (`00_page_count`), recorded as attempt 109.

## The probe

A pure `.docx` edit on the HEAD bytes — no engine change, no conversion:

* take the document's last top-level block, which is the shape-carrier paragraph `flushShapes`
  appends after the page's last block (`DocxWriter.java:3593`, def `:5174`);
* move its runs into the last text-bearing paragraph before it, and delete the carrier paragraph;
* export through Drive and count pages.

Loss check first, because a page count is worth nothing if text went with it:

    document                            HEAD text  anchors  paras | JOIN text  anchors  paras
    041122-Account_Opening_Form            50368     2653    1273 |   50368     2653    1272
    Account_Opening_Form_Fillable_filled   50454     2656    1307 |   50454     2656    1306
    Prakashan_Print_Fidelity_Handbook      22629      502     905 |   22629      502     904

Same characters, same anchors, exactly one paragraph fewer in each. The edit is lossless.

## The measurement (Google, through Drive, same export tool)

| document | source sheets | HEAD | carrier joined | |
|:--|--:|--:|--:|:--|
| `Prakashan_Print_Fidelity_Handbook` | 10 | 12 | **11** | one sheet is the carrier; still 1 over |
| `041122-Account_Opening_Form` | 9 | 12 | 12 | **no change** |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 | 12 | **no change** |

## What that proves, and what it corrects

1. **The trailing carrier paragraph is worth exactly one sheet where it costs one.** On `Prakashan`
   the join removes a sheet with no text lost — the mechanism the previous run named is real there.
2. **It is not the mechanism on `041122` / `Fillable`.** Their surplus pages carry 143 and 125 words
   of real content (`PAGE-COUNT-REFUSALS.json`), so they are a genuine reflow, not a carrier. The
   previous run's "the three multi-sheet forms are one mechanism and it is not a shave" is wrong on
   two of the three, and a rule aimed at the carrier would leave both at 12 sheets.
3. **Worth 0 of the 7 refusals on its own.** 11 != 10, and the other two do not move. It is a probe
   that narrows the target, not a patch.
4. The engine rule this would become is not narrow: **76 of 244** documents end with such a carrier
   paragraph (counted this run, top-level blocks only), so it must be scoped to the page that has no
   room — and on `Prakashan` the page has no room while the engine's own model says it does.

## Reproduce

    # the probe script, 40 lines, on the HEAD bytes in /scratch/work/out_head_docx/
    # move the last top-level paragraph's runs into the last text-bearing paragraph, drop the carrier
    # then: upload -> GOOGLEDRIVE_CREATE_FILE(mimeType=application/vnd.google-apps.document) -> export PDF
    python3 tools/p2w-bench/gverify.py --report | head -4     # the refusal count this is judged against
