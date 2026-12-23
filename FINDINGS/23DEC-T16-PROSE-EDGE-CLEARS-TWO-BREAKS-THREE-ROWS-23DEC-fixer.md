# The t16 prose-edge patch clears two documents and breaks three rows. It does not land.

**23 Dec 2026 · fixer slot 09:59 IST · engine `64b0ff96fafdab9b` (HEAD) · frozen row
`defect-group:txt-structure` · attempt 1 of 6**

## What the row was holding

`findings-group.py --key txt-structure` → 1 item, 1 patch:
`FINDINGS/TXT-T16-MODAL-EDGE-PROSE-06DEC-agent.patch`. The patch lowers the modal-left-edge
fraction in `TxtWriter.pageOrderByColumn` from 0.8 to 0.5 **when the right side is prose**
(`rightIsProse`, which already existed and was already called two lines later), because a prose
column has a first-line indent and therefore many left edges. Its own note names two documents:
`315_gazette_notification` and `magazine-2col-pullquote-spanning`.

## Measured, before and after

`git apply` clean. Engine rebuilt (`build-engine.sh`: "engine built - ConvertAll ready (8s)").
Whole corpus converted (244 of 244, 0 failed, three chunks) and the .txt gate run:

    python3 tools/p2w-bench/txt-gate/gate_compare.py --baseline baseline.json \
            --run /scratch/work/gate-run/run.json
    GATE: FAIL   (244 documents compared against 244 in the baseline)

| | HEAD | patched |
|:--|:--|:--|
| `315_gazette_notification` t15/t16/t17/t18 | t16_columns **FAIL** | **PASS** (longest alternation 5, below 8) |
| `magazine-2col-pullquote-spanning` t15–t18 | t16_columns **FAIL** | **PASS** (longest alternation 2) |
| `315_gazette_notification` rows intact | 12 / 21 | **8 / 21** |
| `62_two_col_newsletter_pull_quote` rows intact | 28 / 31 | **26 / 31** |
| `magazine-2col-pullquote-spanning` rows intact | 29 / 35 | **27 / 35** |
| `400_comic_page_speech_bubbles` rows intact | 14 | **15** |

The rows that become broken, named by the gate:

    315_gazette_notification   p0 y72.0   PUBLISHED BY AUTHORITY No. 142] NEW DELHI, MONDAY, ...
                               p0 y92.0   (1) (2) (3)
                               p0 y171.2  further to amend the Warehousing months", the words ...
                               p0 y721.9  [No. 4/2/2024-WDRA] RAJESH KUMAR, Jt. Secy.
    62_two_col_newsletter_pull_quote  p0 y44.0 / y805.9   the running head and the foot line
    magazine-2col-pullquote-spanning  p0 y418.5 / y813.5

## Verdict

**Three documents get worse and one gets better.** The t16 clears are real, but a clear bought with
broken rows is a trade, and nobody authorised the trade. The engine is reverted to HEAD and rebuilt
(`build-engine.sh` → "engine built"), so the tree is the engine the tables were measured on.

What the measurement says about the next attempt on this class: the two clears come from the edge
test, and the three breaks are all **running heads, foot lines and stamp lines** — single lines that
sit at a different x from the column they belong to, and that the column order then moves to the end
of its column. So the next angle on t16 is not the edge fraction; it is the furniture, and the
existing `hoistLastPara` / furniture handling is where to look. That is a different arm, not a
different dose of this one.

## Recorded

`skip.py --attempt defect-group:txt-structure` → attempt 1 of 6, outcome `reverted`, with the numbers
above in `ATTEMPTS.json`.
