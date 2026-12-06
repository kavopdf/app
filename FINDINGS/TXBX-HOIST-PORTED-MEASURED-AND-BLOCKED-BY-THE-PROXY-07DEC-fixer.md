# The text-box hoist is ported, it preserves every character, and it is NOT landable: 12 documents regress on the only instrument this sandbox has

**07 Dec 2026 · fixer slot 02:50 IST · 3 h 45 min · engine at HEAD `00af61aaa2cdc786` · NOTHING KEPT**

The port the 04 Dec census asked for was written, compiled, converted over the whole corpus and
measured on 243 of 243 documents. It does what the mechanism says it does - **the boxes go, every
source character stays** - and it **cannot be committed**, because 12 documents get worse on the
LibreOffice proxy and the gate refuses. The patch is stashed (`stash@{0}`, "textbox hoist attempt
07dec", 233 lines in `DocxWriter.java`), not deleted.

## What was built

`DocxWriter.anchorShape` hook: an upright box (`rotDeg == 0`, `vert == null`) hands its
`w:txbxContent` to `hoistTxbx()` and the shape is never written. The line's page position is the
box's own position plus the inner `w:p`'s own `w:before` / `w:line` / `w:ind`, so the placement is a
change of container, not a re-measurement. Lines are held in a 24 pt window and flushed in y order;
boxes on one baseline are joined by `flowRow()`'s absolute tab stops. Both emitters are the writer's
existing ones - no new placer.

## Four defects found by measuring, all fixed in the port

1. **Infinite recursion → JVM out of memory.** A line the flow cannot spend the gap for is
   *anchored*, and `anchorBox` writes a text box - the construct the hoist is removing. The hoist
   saw that box, hoisted it, and the anchor inside that write saw another. `65_two_col` died with
   `Failed to reserve memory for metaspace` in 60 s and wrote no file. Fixed with `Ctx.inHoist`:
   a box written from inside a hoist stays a box.
2. **A page written by `columnPage()` never flushed the held lines** - the early `return` skipped
   the page-end flush. Lost 103 characters on `newspaper-2col-fullwidth-headline` and 72 on
   `20_numbered_list_separate_column_txtpos`.
3. **Dropping a box whose text "is already in the flow" is wrong, twice over.** The whole builder is
   not the test (a box's own markup is in it), and the page is written TWICE by the budget guard, so
   on the second pass the first pass's text is still there and every such box was dropped - and the
   text went with the discarded pass. Measured: `80_gstin_pan_cin_ifsc_table` lost 14 characters
   ("Status: VERIFIED"), `65_two_col` lost 7 (the bar labels 120 and 90). The duplicate drop is
   removed: a duplicate costs `05_chars_extra` on 16 documents, a wrong drop costs
   `04_chars_missing`, the check this change exists to clear.
4. **A single glyph is a positioned mark, not a word** (equations are one box per symbol) and a
   layout-table cell is a column, not a flow. Both guards added.

## What the whole corpus says

    244 converted, 243 of 243 scored on the hoisted engine (15c3a826c70d5b82)
    characters: 6 documents still miss any, 98 characters - the SAME six and the same 98 as
                before the change (script-devanagari 38, eq-inline 23, 38_faux 18, eq-integral 10,
                eq-mixed 5, Prakashan 4). The hoist loses nothing.
    extras:     041122 + its fillable twin carry 2152 extra characters EACH - measured with the
                hoist off, the same 2152. Pre-existing, not this change.

    share@5 against HEAD:  better 3   same 225   worse 13

    WORSE                                       HEAD  ->  hoist
      legal-lineno-table-04                      0.00     15.18   (fixed to 0.90 by the inColumn guard)
      eq-display-02                              9.54     21.10
      11_stamp_with_signature_image              2.77     12.70
      eq-matrix-05                              25.79     34.38
      eq-inline-01                               6.16     13.04
      04_stamp_180deg_upside_down                0.00      5.08
      311_fir_police_form                        5.59      9.67
      03_stamp_vertical_90deg                   23.28     27.09
      69_two_col_legal_numbered_clauses          2.53      6.31
      05_round_company_seal_curved_text          0.19      2.60
      08_two_overlapping_stamps                  0.11      2.34
      331_pid_diagram                            0.00      0.68
      20_numbered_list_separate_column_txtpos    0.02      0.70

## The two things the next run must know

**1. The stamps must never be hoisted.** Five of the twelve are stamps. A stamp is a mark ON the
paper, drawn over the page's text; hoisting it into the flow makes it a line of the document and
pushes everything below it down. `anchorShape` is reached from BOTH `anchorBox` (a label in a
rectangle) and `stampBox` (a stamp), and the hook cannot tell them apart. The port needs a
`hoistable` flag threaded from the caller, false on the stamp path. That is the single change most
likely to turn 12 regressions into 7.

**2. The proxy is structurally the wrong instrument for this change, and that is not an excuse - it
is the reason the measurement must be Google's.** LibreOffice *honours* `wps:txbx`; Google drops it.
So this change can only ever look worse on the proxy and better in the renderer the user opens. The
gate reads the proxy, so the gate cannot pass it however right it is. The 04 Dec census measured the
same construction at **42/42 in Google** on `65_two_col_full_width_figure_caption` (35/42 without
it) - and on this port that document's proxy score is unchanged.

`tools/p2w-bench/probe.py` is the Google instrument and it is **unusable in this sandbox**: it
imports `sarvam_tools` for `GOOGLEDRIVE_CREATE_FILE` / `GOOGLEDRIVE_UPLOAD_FROM_URL`, and the
`sarvam_tools` visible to a bash process here exports `call_raw` only - no Drive operations. So the
Google verdict cannot be taken from inside the run. Either the Drive operations must be reachable
from the run's shell, or the 12 documents below must be measured by the baseline cron before anyone
judges this patch.

## Next run, in this order

1. `git apply FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch`, then thread the `hoistable` flag so
   stamps are excluded. (The 04 Dec run lost its patch with a subagent's sandbox; this one is in git.)
2. Re-convert and score the 12 named documents only - not the corpus - until none is worse on the
   proxy than its HEAD number in the table above.
3. Then the corpus: `corpus-slice.py`, `score-slice.py` to `remaining 0`, `rank.py`,
   `regress.py --stamp --only docx && regress.py --check`.
4. If any document is still worse on the proxy, measure THAT document in Google with `probe.py`
   before dropping the patch. A proxy regression on this change is expected by construction; a
   Google regression is not.
