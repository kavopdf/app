# The Indic join cannot land on the .docx, and the .txt-only weld that replaces it is REFUTED on 179 documents

**06 Dec 2026 · relay fixer slot 21:26 IST · engine at HEAD `ebbffd9f8191d9ca` · NOTHING LANDED**

## What was in hand

`tools/p2w-bench/FINDINGS/TXT-INDIC-CLUSTER-SPLIT-ATTEMPT2-PASSES-TXT-GATE-06DEC-fixer.patch` — attempt 2 of
the Indic cluster split, which passed the `.txt` gate on 06 Dec (0 worse, `script-tamil-01` rows 11 -> 12,
structure 33 -> 32) and was left unlanded because its author's slot ran out before the docx rescore.

The patch was applied, the engine compiled and the **whole corpus converted and scored on the patched
engine** — `f6f6002b87422bb1`, 244 converted, 243/243 scored in eleven `score-slice.py` slices, `rank.py`
published `RANKING.csv` with `verdict 'OK: no regressions against baseline'`.

## It does not pass the commit gate, and the number is the reason

    python3 tools/p2w-bench/regress.py --check
    REFUSED. docx: 2 REGRESSION(S)
      script-telugu-03   3.67 -> 3.74   share@5 up
      script-tamil-01    4.04 -> 5.24   share@5 up

`rank.py` said OK because it compares against `RANKING-BASELINE.csv`; the gate compares against the last
commit and refuses. The gate is right.

## The cause is the JOIN, not the space guard — measured, not inferred

The patch carries two independent parts: the `toLines` anchor measurement (which joins the two fragments
into one Para) and a `gAdvances` guard on the space test in `glyphText`. The 06 Dec finding suspected the
second one might be the docx mover. It is not:

| `script-tamil-01`, share5, LibreOffice leg, `probe.score_share5` with `p2w`'s own thresholds | |
|:--|--:|
| patch as written (`toLines` + `glyphText` guard) | **5.24** |
| patch with the `glyphText` guard reverted, `toLines` kept | **5.28** |

So the space guard slightly *helps* the docx and the join is the whole damage: welding the two Paras into
one moves the second fragment's glyphs from their own `left` (74.78) to the first fragment's (51.1), and
`share5` counts exactly that displacement. The join is correct in the .txt and wrong in the .docx, and both
come from one `PdfToWord.Result`.

## The .txt-only reimplementation, and why it fails too

If the join belongs to the .txt alone, it belongs in `TxtWriter`. `weldContinuation()` was written there —
a Para whose single line sits on the same baseline as the held Para's last line, starts to the right of it,
and is close enough to be the same line's next piece, is spliced into it. Saved as
`FINDINGS/TXT-WELD-CROSS-PARA-REFUTED-06DEC-relay.patch`. Two guards were measured:

| guard | `.txt` gate |
|:--|:--|
| ruler: `px` within `[end - 0.5c, end + 2c]`, `end = lineX + chars * charW` | **GATE FAILED, 181 regressed** |
| box: `\|p.left - held.right\| <= 1.0` on the Para's drawn box | **GATE FAILED, 179 regressed** |

Both improve one document and damage the corpus:

    IMPROVED: 1   eq-inline-01   rows 9 -> 10
    REGRESSED: 179
      01_stamp_rotated_15deg_upright         rows 37/38 -> 36/38 intact
      041122-Account_Opening_Form            rows 433/589 -> 431/589 intact
      04_stamp_180deg_upside_down            rows 23/24 -> 22/24 intact
      table-with-no-header-row               t02 population 161 -> 60 (fewer pairs can be judged)
      very-long-single-column-table          t02 verdict pass -> abstain

`script-tamil-01` does read right — `பள்ளி விழா அறிக்கை` on one line where HEAD writes `பள்` then
`   ளி விழா அறிக்கை` — and it is still a failure, because the premise is wrong: **two Paras on one
baseline are overwhelmingly the CELLS of a table row, not two halves of one word.** The Para's drawn box
is contiguous for a table row (the row's cells are drawn edge to edge), so box adjacency cannot tell a
split word from the next cell. That is the measurement this run adds.

## What the next run must not do

1. **Do not re-run the `toLines` join to land it on the docx.** 5.24 vs 4.04 on `script-tamil-01`, 5.28
   without the space guard. It is a docx regression by the instrument and the gate will refuse it again.
2. **Do not re-run the `TxtWriter` cross-para weld.** 179 of 244 documents regress; the patch is kept so
   nobody rebuilds it.

## What is left, and it is a design question, not a bug hunt

The fragments are two Paras **because `toLines` cut one line into two segments**, and the second segment's
`left` is the virama's ink position. The .txt has no x, so a .txt-only weld is safe in principle and the
only thing that defeated it is the inability to tell a split word from a cell — which the glyph stream
knows and the Para model has thrown away. So the honest options are:

* carry the fact into the model — mark a Para that came from a CUT SEGMENT of one line (a flag on `Para`,
  set in `toLines` where `segments.add(run)` happens), and let `TxtWriter` weld only those. The .docx would
  ignore the flag and keep its current geometry, so nothing on the docx leg can move, and the weld would
  fire on exactly the fragments this class is about instead of on every table row.
* or accept the docx cost as a Google-truth question: measure `script-tamil-01`'s Google render before and
  after the join. `share5` is a LibreOffice proxy; the charter's rule is Google. Nobody has measured this
  join in Google yet, and 1.2 share-points on one document may be a proxy artefact of the joined line's
  leading rather than something a reader sees.

The second is cheaper and it is the one that decides whether the class is worth anything: if Google shows
the joined line as better, the gate's docx refusal is a proxy that needs the reason, not a patch that needs
a rewrite.

## State left behind

Nothing committed to the engine. `benchmarks/RANKING.csv`, `benchmarks/STATE.json` and
`tools/p2w-bench/txt/ENGINE-STAMP.json` were restored to HEAD after the measurement — the table that was
published describes engine `f6f6002b87422bb1`, which is not the tree, and committing it would have been the
score-store defect this file's sibling finding already records. `regress.py --check` on the restored tree:
PASS, `docx: not re-measured - the tree is the engine the table was measured on`.
