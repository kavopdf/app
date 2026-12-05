# MASTER HANDOFF - read this first, then the files it names

Everything below is measured. Nothing here is a proposal. Written 05 Dec after a full session on the
`.txt` leg.

## DONE - do not redo, do not re-measure

**1. All 244 documents now have a `.txt`.** Coverage went 213 -> 236 -> 244 of 244.

    cause: ConvertAll does not run OCR; it reads `<name>.ocr.json` beside the PDF. No sidecar had
           ever been written for 8 scan documents, so the engine wrote a zero-byte file and
           reported images=0, which read as "no images" but meant "OCR never ran".
    fix:   pip install rapidocr_onnxruntime
           python3 tools/p2w-bench/ocr-sidecar.py <corpus>
    wired: tools/p2w-bench/pod-prep.sh now runs ocr-sidecar.py BEFORE corpus-slice.py, non-fatally.

**2. The commit gate cannot be bypassed any more.**

    `git commit --no-verify` silences pre-commit. It does NOT silence post-commit.
    tools/p2w-bench/postcommit-gate.sh runs regress.py --check after a commit lands and does
    `git reset --soft HEAD~1` on a regression. tools/install-gate.sh now installs the hooks BEFORE
    pod-prep.sh (pod-prep exceeded 300 s and the script died before writing the hook - that is how
    b8447c4 landed a t13 regression nobody saw).

**3. STATE-TXT.json was lying.** It said 227 clean; the truth is 219 clean + 8 not measured.
   Recomputed from RANKING-TXT.csv and it now carries a `not_measured` field.

**4. t16's false positives.** It fired on 21 documents; 11 were label-left/value-right forms, not
   interleaved columns. Now requires the narrower side to be PROSE. 21 -> 10.

**5. The corpus is 14.01% WORSE than the 15 Nov reference.** share5 mean 6.71 -> 7.65, verified from
   RANKING.csv vs RANKING-BASELINE.csv. Per-document diff against the baseline is a standing job.

**6. The position probe is VALIDATED.** tools/p2w-bench/txt-position.py - hand-checked 10 words on
   406_passport_mrz_page, 9 exact. Its 212-of-213 failure is real, not a ruler artefact.

**7. THE POSITION DEFECT IS THE RULER, NOT THE GAP.** Measured: the page advances 6.88 pt per
   character on its body lines while the writer's document cell is 3.60. The .txt packs characters
   at half the page width, so every word after the first drifts left. Three attempts at the gap and
   one at the indent all failed and all changed the width in a place the .txt reader does not use.

## READY TO LAND - the column fix

    FINDINGS/TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch          184 lines, applies clean
    FINDINGS/LAND-THIS-COLUMN-FIX-05DEC-agent.md                 step by step, with the numbers

Five independent defects, each justified by its own measurement: gutter rule, gap threshold,
G547 modal edge, G566 prose test, and an absolute floor of 10 right lines. Measured: journal-2col
9,57,9,57 -> 9,9,9,9,9,9,9,9; 66_two_col fixed; 09_stamp_font diff 0; 361_catalogue still a grid;
30-document regression better=0 same=29 worse=0.

**Land this first. It is finished and measured. What it needs is the full-corpus regression you have
and the 300 s tool window does not.**

## HALF DONE - #1 word placement, one more attempt

The design is proven by arithmetic. In `PdfToWord.textOf`, keep the line's indent on the document
grid and pad each glyph to `round((g.x - firstX) / TXT_CHARW)` before appending it.

    406_passport line 0, firstX=40.0, charW=3.60
    OF     x=98.5   (98.5-40)/3.60 = 16.25 -> pad 16, plus indent 11 = column 27   (expected 27)
    INDIA  x=117.3  (117.3-40)/3.60 = 21.5 -> pad 21, plus 11 = column 32          (expected 33)

It needs: a static `TXT_CHARW` set from the glyphs' dominant size x 0.6, a `float firstX` assigned at
the TOP of the glyph loop (not at the bottom - that was the bug that made the first attempt a no-op),
and one branch in the gap block. Six attempts here failed on line-index fragility while patching;
read the whole `textOf` body first and replace exact bytes, do not patch by line number.

    FINDINGS/TXT-WORD-PLACEMENT-IS-THE-RIGHT-FIX-05DEC-agent.md

## NOT STARTED - #3 drawn marks

`391_survey_questionnaire_grid` loses 8 ticked survey answers. Measured: 81 drawings on page 1,
and they cluster as eight 8x8 squares, eight 2x2 marks, eight 4x5 marks. Eight squares, eight ticks,
eight answers. The ticks are separate small paths, NOT a fill inside the square - that is why `fill`
is null on every checkbox rect and a "filled rect" detector found nothing.

    read the page drawings (PDFGraphicsStreamEngine is already imported at PdfToWord line 3)
    a mark under ~6x6 pt inside or beside a 6-12 pt square is a tick -> emit a tick glyph at its
    own column, on its row; do NOT emit anything for the unticked squares (24 boxes, 8 answers)
    FINDINGS/TXT-DRAWN-MARKS-TICKS-ARE-PATHS-05DEC-agent.md

## #4 comic labels - depends on #3

I earlier wrote that 400_comic's labels were "displaced". WRONG, and measured so: every label is
present and on its own baseline (RAVI x=82.9 y=267.4 -> line 24 col ~20; MEENA, SUPERVISOR likewise).
What is wrong is that a label and its speech sit on different lines. Fixing that needs the bubble
outline - the same drawn-path machinery as #3. Do not attempt it before #3.

## THE PATTERN TO CARRY FORWARD

Nine hypotheses were measured on the column defect and seven were wrong. What survived every
measurement was always the thing that had a number attached to it. Before changing anything:

    print the value you are about to change, on the document you are about to change it for
    assert the expected value BEFORE trusting any downstream effect

Three "fixes" in this session produced byte-identical output because the patched line was not the
live path. That is the trap.
