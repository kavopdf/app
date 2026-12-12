# THE 300 REGRESSION IS THE CELL BOX, NOT THE FLOW LINE — AND FLOW-ONLY `auto` COSTS LIBREOFFICE NOTHING

12 Dec 12:05–12:20 IST, fixer slot `4cc43b4` (claim 11:54), engine in the tree `30b5fab92ee3657c`.

This is the measurement the 12 Dec 04:24 finding
(`ONE-SHEET-AUTO-CLEARS-10-GOOGLE-REFUSALS-AND-COSTS-300-IN-LO-12DEC-fixer.md`) asked the next run
for. It narrows the one-sheet scope from "flow **and** cells" to "flow lines only", and it is the
first arm on this class that is measured to cost the LibreOffice leg **nothing at all**.

## What was measured, and how

Two engine flags already exist and were used as they stand — no engine edit, no rebuild:

    -Dp2w.lineRule=auto       LINE_MODE 1  -> autoFlowLines() true,  autoCellBoxes() false  (flow only)
    -Dp2w.lineRule=autoflow   LINE_MODE 2  -> both true                                      (flow + cells)
    (no flag)                 LINE_MODE 0  -> the exact hairline box, i.e. HEAD

The 23 documents that are refused on Google (20) or LibreOffice (7) today were converted three times
(`java -cp "$CP" ConvertAll <shard> <out>`, one shard of 23), each output rendered with
`soffice --headless --convert-to pdf`, and the page count read with PyMuPDF against the source PDF.

## The result — LibreOffice page counts, source / HEAD / auto / autoflow

    doc                                        src  HEAD  auto  autoflow
    041122-Account_Opening_Form                  9   10    10      10
    300_prescription_rx                          1    1     2       1     <-- autoflow is the 1->2
    320_balance_sheet_statutory                  1    1     1       1
    330_cad_drawing_sheet                        1    1     1       1
    341_shipping_manifest                        1    1     1       1
    360_restaurant_menu                          1    1     1       1
    363_warranty_card                            1    1     1       1
    390_wide_data_appendix                       1    1     1       1
    401_trifold_brochure                         1    1     1       1
    59_landscape_mixed_portrait                  2    2     2       2
    78_mixed_english_devanagari_line             1    2     2       2
    Account_Opening_Form_Fillable_filled         9   10    10      10
    Prakashan_Print_Fidelity_Handbook           10   10    11      11
    bus-timetable-station-left-times-right       1    1     1       1
    eq-matrix-05                                 1    1     1       1
    itr-computation-with-slab-table              1    1     1       1
    legal-indian-court-03                        2    3     3       3
    newsletter-3col-header-footer                1    2     2       2
    newspaper-2col-fullwidth-headline            1    2     2       2
    price-list-2col-dense-right-aligned          1    1     1       1
    price-list-right-aligned-amounts             1    1     1       1
    script-devanagari-heavy-08                   1    1     1       1
    script-tamil-01                              1    2     2       2

**`300_prescription_rx` is 1 page under `auto` and 2 pages under `autoflow`.** The 04:24 finding's
scoped build set `ONE_SHEET_AUTO` on *both* `autoFlowLines()` and `autoCellBoxes()`
(`PATCHES/12DEC-ONE-SHEET-AUTO-CLEARS-...patch`, hunk 1), so the LO regression it recorded is the
**cell box** arm, not the flow-line arm. The mechanism matches the finding's own read: 300's cells
carry a hairline `w:line` exact box, and only `autoCellBoxes()` replaces it with the 1.18 em auto box
and exposes the real overflow.

Second, independent: **every other one of the 22 documents is byte-for-page identical under `auto` to
HEAD on the LibreOffice leg** — including the two documents the flag is supposed to move in Google
(`320`, `363`). So the flow-line construct is free on the LO leg on this set, where the flow+cell
construct is not.

## The Google leg — one document confirmed end to end, through Drive

`320_balance_sheet_statutory` converted with `-Dp2w.lineRule=auto`, uploaded, copied as a Google Doc,
exported and analysed (`gmeasure.py --drive`, then `--analyze`):

    pages      source 1 -> Google 1   page count matches
    source  page 1  words 181  y  31.6 .. 783.6  (752.0 pt of content)
    Google  page 1  words 183  y  30.0 .. 825.8  (795.8 pt of content)

It is refused today (2 Google pages on HEAD). So the flow-only construct clears this refusal, as the
02:55 Drive run said the flow+cell construct did.

## What this means for the next run — the arm to build

Scope the construct to **single-sheet sources, flow lines only**:

    private static boolean ONE_SHEET_AUTO = false;                            // set in documentXml()
    ONE_SHEET_AUTO = result != null && result.pages.size() == 1;
    private static boolean autoFlowLines() { return LINE_MODE != 0 || ONE_SHEET_AUTO; }
    // autoCellBoxes() UNCHANGED - LINE_MODE == 2 only. This is the line that fixes 300.

That is the existing patch with **one token removed** (`|| ONE_SHEET_AUTO` dropped from
`autoCellBoxes()`). On the measurement above it keeps every LO page count where it is, drops the 300
regression, and still carries the Google wins the 02:55 run attributed to this class.

Two things the next run must do that this one could not:

1. **Re-measure the Google leg of the 7 still-refused single-sheet documents through Drive** on the
   scoped build — `320`, `363`, `390`, `bus-timetable`, `price-list-2col`, `price-list-right`,
   `script-devanagari-heavy-08`. The 02:55 numbers were taken on the flow+cell construct and on a
   23-document set that no longer matches today's 20.
2. **`59_landscape_mixed_portrait` is a 2-sheet source and clears under `auto` (3 -> 2 Google
   pages).** A strict `pages.size() == 1` predicate therefore leaves it refused. Do not widen the
   predicate to "<= 2 sheets" to catch it: that number is arbitrary. Measure what makes 59's breaks
   structural (a landscape/portrait section break) rather than content-driven, and scope on that.

## Why this run stopped here

The fixer slot was taken at 12:16 IST by a second fixer process (`4947635 claim: fixer takes the
slot`, right after `69ad354 release: fixer frees the slot` at 12:16:27). `round.py --claim-fixer`
then answered `fixer busy - last activity 0 min ago (stale after 45 min)`, so this run stood down
rather than run a second engine change against the corpus outside the slot.

**The cause of the lost claim is a real defect and it is in the pipeline, not in the document work:**
every `round.py --heartbeat` in this run printed

    beacon commit kept, push failed: ["error: failed to push some refs to 'https://github.com/kavopdf/app'"]

because `origin/main` had moved (a watchdog and a baseline run committed) and `--heartbeat` does not
rebase before it pushes. Origin therefore saw **no beat from this run between 11:54 and 12:16** while
the run was working, and the slot was reaped and re-claimed in that window. The beacon that exists to
prove a run is alive could not reach the branch it exists for. Fix `--heartbeat` to
`pull --rebase` (or to push only the beacon ref, which never conflicts) before it pushes
`ROUND.json` — otherwise every long run that measures for 20+ minutes without committing loses its
slot exactly when it is doing the work.
