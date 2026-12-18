# Prakashan's last surplus sheet is SECTION 06, not the colophon carrier

18 Dec 2026, `:50` fixer, Stage A. Measured, not reasoned.

`gverify.py --report` at the start of this run:

    Google refused: Prakashan_Print_Fidelity_Handbook   renders 11, source 10

`25fe506b0` ("a key/value block is one table, not two - Prakashan 12 -> 11 pages in Google") landed
since the 17 Dec probe, so the carrier-join arm that took this document 12 → 11 has already been
paid for by a different mechanism. This run asked the next question — *which* sheet is still
surplus — and the answer is not the one the findings say.

## What is on the surplus sheet

The HEAD corpus `.docx` was uploaded and rendered through `gpage-local.py`:

    pk_head_1826    11 pages    lastpage_ink_bottom=835.0pt

Page 11 is not a shapes-only sheet. It carries a full section:

    page 10  'PRAKASHAN PRESS · PRINT FIDELITY HANDBOOK   Process and specification   S E C T I O N 0 7'
    page 11  'PRAKASHAN PRESS · PRINT FIDELITY HANDBOOK   Forms, seals and colophon   S E C T I O N 0 8'

and the source has `SECTION 07` on page 9 and `SECTION 08` on page 10. So the render is one sheet
behind from somewhere before section 07, and page 11 is a real section with a real footer
(`8 / 10`), 1082 characters and 41 images.

The drift starts one section earlier. Render page 9 is **the tail of section 06**:

    6.1–16.1 pt   'Arabic · RTL   Urdu, Arabic   Noto Nastaliq Urdu, Noto Naskh Arabic'
    25.9–45.6 pt  'Cyrillic, Greek, Latin · LTR   Russian, Greek, French, German …'
    58.6–78.2 pt  'Leading is raised to 1.75 for the Indic cards and 2.1 for Nastaliq …'
    77.8–90.5 pt  '8 / 10   27 November 2026 · 11:42 IST'

`SECTION 06` (Multiscript setting, source page 8, 2525 characters) is the section that splits. The
colophon carrier the previous runs attacked is on page 11 of the *old* 12-page render; at HEAD it is
inside section 08's own sheet and is not the surplus.

## The model says that page fits, and Google does not

    -Dp2w.debugFlow=1 -Dp2w.debugBudget=1 on Prakashan, page 9:
      BUDGET written=20028 flow=16522 extra=6801 pinned=0 cellGrow=1278 budget=16836
      FLOW   page=9 flowTw=13330 budgetTw=16836 overTw=-3506 needTw=16522 writtenTw=16436 f=0.85

After the squeeze the writer believes the page occupies **16436 of 16836 twips — 20 pt of slack**.
Google puts about **95 pt** of it on the next sheet. The squeeze floor is `SQUEEZE_FLOOR = 0.85`
(`DocxWriter.java:534`) and the ladder needed `16836 / 20028 = 0.8406` to reach the budget, so the
squeeze stopped 0.0094 short of the number it was aiming at — and 0.85 was applied anyway, which is
*more* shrink than the page needed by the model and still not enough for the renderer.

This is the same shape as the 041122 row-height finding: **`extra=6801` twips (340 pt) of Google
line-box excess is charged, the page still overruns, and the remaining deficit is in a construct the
model does not measure.** The page is a multiscript table whose cells carry 1.75 em and 2.1 em
declared pitches; Google lays its own box per line, and the wrap count is what the model cannot see.

## What this changes for the next arm

* Do not spend another run on the trailing carrier for this document. It was worth one sheet on the
  12-page render and it is worth none at HEAD.
* The target is `SECTION 06`'s table: 9 language rows, 18 faces, cells at 1.75/2.1 em. The
  measurement to take first is the same one the deva finding asks for — count the lines Google
  lays per cell against the lines the model counted, on this page, and see whether the deficit is
  wrap debt (`ctx.wrapDebtTotalTw`) rather than pitch.
* `SQUEEZE_FLOOR` is not the lever. Lowering it to 0.84 would let the ladder reach the model's own
  budget on this page, and the model's own budget is 115 pt short of the render — the page would be
  written tighter and still spill.

## Reproduce

    python3 tools/p2w-bench/gpage-local.py --tag pk_head_<stamp> --s3key <uploaded key>
    /scratch/work/.p2w-jdk/jdk/bin/java -Dp2w.debugFlow=1 -Dp2w.debugBudget=1 \
        -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
        ConvertOne /scratch/work/p2w/corpus/Prakashan_Print_Fidelity_Handbook.pdf /tmp/out
