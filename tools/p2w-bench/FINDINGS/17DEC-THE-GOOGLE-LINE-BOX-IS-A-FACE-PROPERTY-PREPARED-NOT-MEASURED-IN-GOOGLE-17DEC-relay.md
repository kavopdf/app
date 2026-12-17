# The Google line box is a property of the FACE, not a constant of 1.18 em

**Run:** the 17 Dec relay (18:13-19:45 IST), holding the fixer slot from 18:50.
**Stage:** A. Google refuses 7 of 244 on page count; LibreOffice refuses 0 of 244.
**Landed:** nothing. No engine change, no document moved.

This finding records a prepared patch and the measurements that came with it. **Its decisive
measurement - the Google page count of the seven refused documents under the patch - was NOT run
by this run.** Read §4 before you use any number in it.

## 1. What the model does today, read from the code

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`:

| symbol | line | what it is |
|---|---:|---|
| `GOOGLE_LINE_EM = 1.18f` | 192 | the line box Google is assumed to lay, as a multiple of the font size |
| `googleLineExcessTw(float size)` | 6318 | `(max(4, size*1.18) - hairlinePt(size)) * TWIPS_PER_PT` |
| `ctx.googleExtraTw += googleLineExcessTw(size)` | 6010, 6974 | the two flow-line charge sites (`flowRow`, `flowFromBox`) |
| page test reading it | 2438 | `written + googleExtraTwSeen` against `pageBudgetTw` |

So the engine **already** charges `max(declared w:line, 1.18 em)` per flow line. The ranked rule 1
of `THE-SEVEN-GOOGLE-REFUSALS-MEASURED-PER-PAGE-17DEC-agent.md` ("the engine never charges what the
renderer charges") is therefore half wrong, and the correction matters: the model is not short by
`glyph box - w:line`; it is short by `face box - 1.18 em`, and only on a face that lays taller than
1.18 em.

Confirmed against the census's own arithmetic: `script-devanagari-heavy-08` is charged 247 tw per
11 pt flow line (12.35 pt) and the census measured ≈12.4 pt of drift per line. The per-line charge is
right for a Latin face and 1.18 em is simply too short for `NotoSerifDevanagari`, whose own
`(hhea.ascender - hhea.descender + hhea.lineGap)/unitsPerEm` is **1.5550**.

The LibreOffice arm has carried a face table (`loFaceEm`, line 961) since it was written. The Google
arm never had one. That asymmetry is the defect.

## 2. The patch

`PATCHES/17DEC-exact-line-face-box-PREPARED-NOT-MEASURED-IN-GOOGLE.patch` (131 lines).

* adds `googleFaceEm(String face)` - the face's own declared line box, read from the font file, for
  21 Noto faces; every face not listed, and every face at or under 1.18 em (LiberationSans 1.1499,
  LiberationSerif 1.1499, DejaVuSans 1.1641), falls back to `GOOGLE_LINE_EM` and is charged exactly
  what it was charged before;
* changes the charge to `max(GOOGLE_LINE_EM, googleFaceEm(face))`;
* `-Dp2w.googleface=0` reproduces the old model byte for byte, so the arm can be turned off.

It is keyed to a construct (an exact line box smaller than the run it holds) and to the face the run
names. It is keyed to no document.

## 3. What the engine does with it, and what it cannot do

`breakPage()` writes `<w:br w:type="page"/>` once per **source** page boundary, so the `.docx` always
carries `source_pages - 1` breaks and the engine fixes where each source page ends. The guard's own
break is compiled off (`BREAK_WHEN_UNFITTABLE = false`, line 552), so **the page-fill model cannot
add a page break.** What it controls is `ctx.squeeze` (the page rescale, live at f=0.85 on
`041122`), `ctx.autoPage`, and the gap shaves - i.e. it changes how tall the flow physically is on
the sheet, and therefore whether the *renderer* spills. Any arm on this class must be judged that way.

## 4. The numbers that came with it, and their status

| number | value | who measured it |
|---|---|---|
| emitted `word/document.xml` differs from HEAD on | **4 of 244** documents (`76_devanagari_table`, `77_arabic_rtl_document`, `script-kannada-05`, `script-mixed-indian-07`) | a sub-agent in its own clone; **not re-measured by this run** |
| page-count changes among those 4 | **0** | same |
| LibreOffice renders at source page count, both legs | **244 of 244** | same; the sub-agent first validated its instrument by reproducing `benchmarks/gverify-lo` 244/244 on the unpatched tree |
| `18_displacement` on the LO leg | 2 documents move, both better (`script-kannada-05` 1→0, `script-mixed-indian-07` 1→0) | same |
| `script-devanagari-heavy-08` modelled slack after the patch | 66.4 pt → **21.25 pt** (the census drift is 199.0 pt) | same |
| Google page count of the 7 refusals under the patch | **NOT MEASURED** | - |
| refusals cleared by this patch | **0 predicted, 0 measured** | - |

**The honest reading: this patch does not clear a refusal.** It halves `script-devanagari-heavy-08`'s
error and leaves it 21 pt short; the remaining debt on that document is the same rule applied to
**in-cell** lines (`cellGrow = 1729 tw = 86.5 pt`, `cellGrowPinnedTw = 0`, so the existing
`shaveTableGaps` arm never fires for it). On the other six the census shows the extra page is not a
flow-line debt at all: a `cantSplit` table growing +27 pt and a 15-anchor carrier (041122, Fillable),
two stacked 2-column tables +122 pt and a 22-anchor carrier (Prakashan), one page-anchored shape at
y 576.2 against a text-area bottom of 575.5 (330), 35 `wps:txbx` boxes Google flattens into the flow
(eq-matrix), ~45 `atLeast` rows drifting +26.2 pt against 20.1 pt of slack (itr).

So landing it would be a sixth engine change that moves no document - OWNERSHIP §4b forbids that.
It is kept as a patch, not as a commit, for the run that can pair it with the cell half and measure
all seven on Drive in the same slot.

## 5. What would overturn this

* One Google measurement showing a refusal cleared by this patch alone. Then it lands on its own
  numbers, not on the prediction.
* A measurement of the four changed documents on Drive showing a page moved. Then the blast radius
  is wider than the LO leg says.
* Proof that the in-cell half of the same rule (charge each cell line at the face box) does not
  reproduce the LO share5 1.70 → 93.31 regression the code records at line 2453. If that holds, the
  patch plus the cell half is the first arm on this class that touches all seven.

## 6. The two rows in the patch's face table to remove first

`NotoSans` and `NotoSerif` at 1.362 em are the generic fallback face's box, not a measured Google
behaviour, and they reach 9 documents. The script-specific faces are the justified half.
