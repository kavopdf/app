# The wrap charge clears one Google refusal and the gate refuses it — and the gate is right

**15 Dec 2026, fixer slot 01:54 IST · Stage A (Google refused 15, LibreOffice refused 6) ·
row taken: `page-count:59_landscape_mixed_portrait`, attempt 6 of the class**

Everything below is measured this run. Nothing is inferred from code.

Live numbers at the start, read from the tools and not from memory:

```
gverify.py --report   244 verified | 13 pass every check | 216 fail at least one | 15 refused
                      refused (page count): google 15 of 244, libreoffice 6 of 244
                      on the engine in the tree ee5a5b45773ee07f: 244 of 244 measured, both legs
pending.py            PENDING (232), 12 of them [page-count]
classpick.py          PENDING FIRST - 53 items closeable, no new class
```

---

## 1. `clipToPaper` is dead, and its own javadoc is wrong — measured, not read

The dead-gate audit (§4 below) ranked `PdfToWord.clipToPaper` first: declared at
`PdfToWord.java:3558`, `grep -rn clipToPaper app/src/main/java/` returns exactly that one line, and
its javadoc claims `itr-computation-with-slab-table` spills to a second sheet *because* the engine
reads the note and signature block the page draws at y 894–988 on an 841.9 pt sheet.

**That claim is refuted by measurement.** The live clip is `onPage` (`:3495`, called from
`glyphsOf` `:3525`), which drops anything more than one em outside the CropBox. On `itr` the
CropBox equals the MediaBox (595.28 × 841.89), the off-page lines sit at `getY` 858.95, 877.35,
899.15, 925.15, 979.15 and 988.15, and the converted `.docx` does **not** contain them:

```
'Add: interest'        OUT of itr-computation-with-slab-table.docx
'Net amount payable'   OUT
'R. Subramanian'       OUT
'Computation prepared' IN   <- but that is the in-page footer at y 816.38, not the note at 899.15
'Page 1 of 1'          IN   <- same footer line, y 816.38
```

`itr` is still refused in Google, and the clip is not why. Arming `clipToPaper` would only tighten
the slack from one em to 0.5 pt — and `onPage`'s own javadoc says the slack exists because *"a glyph
whose baseline is a fraction of a point outside the edge can still have ink inside it (a descender,
a rotated stamp)"*. **Do not arm it.** The javadoc's paragraph about `itr` is stale and should be
corrected by whoever next touches `PdfToWord.java`; a comment change moves the engine fingerprint
and costs a full re-measurement of both legs, so it was not done in this run.

## 2. The arm the 14 Dec relay named, built and measured

`cellWrapLines`' job was lifted to the row model as `cellLinesIn(cv, sz, availTw)`: the cell's line
count becomes `max(explicit breaks, wrapped lines)` instead of explicit breaks alone, at the CELL's
width (`spanTw - insetTw`), not the first column's. It feeds `rowGrowTw`, `rowContentTw`,
`rowPinnedExcessTw` and `lastRowContentTw` — the numbers that make the page's Google height honest.

Against a clean `--force` HEAD build: **19 of 244 bodies change.**

### The Google leg, measured live through Drive

Arm uploads and, for the cleared document, a HEAD control in the same batch. Every other document's
HEAD verdict is the store's, which is on the same engine (`ee5a5b45773ee07f`).

| document | source | HEAD in Google | arm in Google | verdict |
|:--|--:|--:|--:|:--|
| `59_landscape_mixed_portrait` | 2 | **3** (same-batch control) | **2** | **CLEARED** |
| `form16-part-b` | 2 | 2 | 2 | correct |
| `mutual-fund-statement` | 2 | 2 | 2 | correct |
| the other 16 changed | 1 | 1 | 1 | correct |

**Google refused 15 → 14. No document becomes refused that was not refused.** That is the first
refusal this class has moved since 10 Dec.

### The LibreOffice/pixel leg, and why it cannot land

`score-slice.py` to `DONE`, 243 of 243 documents scored on the arm engine, `rank.py` compared
against the published table:

```
rank.py: STATE.json engine 474c56497+dc544e8a7d, verdict 'REGRESSION: 1 document(s) worse'
        25_signature_block_underscores_txtpos 2.05 -> 22.62
```

One document, and the mechanism is measured rather than guessed. On that page the wrap charge is
**spurious**: the estimator charges a 4-character cell (`"2.40"`) two lines against a
3-character capacity, `cellGrow` rises, the page's gap payer gives the growth back out of the first
paragraph's `w:before` **1734 → 1599** (135 twips = 6.75 pt = 9 px) and every line on the sheet moves
up with it. The document's own diff is that one attribute:

```
-<w:spacing ... w:before="1734" w:line="240" w:lineRule="auto"/>
+<w:spacing ... w:before="1599" w:line="240" w:lineRule="auto"/>
```

### The gate that would save it does not exist

`cellWrapLines`' own measured gate is 3.0× the cell's capacity, and applying the same gate to
`cellLinesIn` (through the same `p2w.wrapgate` property) makes the arm **byte-identical on 244 of
244** — it clears nothing. A sweep of the gate on the two documents that matter:

```
gate 1.0   59 CHANGED    25 CHANGED
gate 1.5   59 same       25 same
gate 2.0   59 same       25 same
gate 2.5   59 same       25 same
gate 3.0   59 same       25 same
```

There is no value that separates them: both charges live in the 1.0–1.5 band. This is the same wall
`THE-FLOORED-LINE-IS-WRITTEN-IN-THE-WRONG-UNIT` (14 Dec) and the `AUTOSLACK` gate (14 Dec) reached,
and it is the third construct in this family to clear one refusal by displacing a document. The
commit gate says a fix that damages one document is a trade and nobody authorised the trade. **The
arm is reverted and not landed.**

## 3. What this run leaves behind

* Tree back at `ee5a5b45773ee07f`. **0 of 244** bodies differ from the clean HEAD snapshot taken
  before the arm; `corpus-convert.py --status` WARM on the tree engine; `regress.py --check` **PASS**.
* `page-count:59_landscape_mixed_portrait` attempt 6 recorded, outcome `reverted`, with the numbers.
* The dead-gate audit from a sub-agent, committed as
  `FINDINGS/DEAD-GATES-AUDIT-20-MORE-BEYOND-THE-KNOWN-SIX-14DEC-explore.md`.

## 4. What the next run should do with this

1. **Do not rebuild the wrap-charge arm.** Its gain and its cost are in the same band, measured
   here on the full corpus and on both renderers.
2. **The 3.0 gate is the discriminator to beat.** Any arm that charges a cell more lines than the
   writer emitted must show, on `25_signature_block_underscores_txtpos`, that its charge does not
   reach the gap payer — because a 135-twip shave of the first paragraph is 22.62 share5.
3. **The refusal class splits three ways, and two of them are not height.** From the writer's own
   `-Dp2w.debugFlow=1` on all 15, the model has, in twips of room left on the judged page:

   ```
   300_prescription_rx                       11746 of 11904    158
   itr-computation-with-slab-table           16674 of 16836    162
   330_cad_drawing_sheet                     16465 of 16836    371
   eq-matrix-05                              16436 of 16836    400
   59_landscape_mixed_portrait  (page 1)      8915 of 11904   2989   <- arm; HEAD wrote 16313, OVER the paper
   401_trifold_brochure                      16313 of 16836    523
   price-list-2col-dense-right-aligned       16187 of 16836    649
   newspaper-2col-fullwidth-headline         15231 of 16836   1605
   bus-timetable-station-left-times-right    13935 of 16836   2901
   price-list-right-aligned-amounts          12791 of 16836   4045
   363_warranty_card                          6233 of 11904   5671
   ```

   Seven sit inside 650 twips and are the height class. `bus-timetable`, `price-list-right` and
   `363_warranty_card` have 2,900–5,700 twips of room and still spill: **for those the surplus
   sheet is not the page's height**, and no shave will pay it. Measure what the surplus sheet
   carries before arming on them — the 12 Dec finding's hard-page-break diagnosis for the
   multi-sheet documents is the shape to check.
4. `59_landscape_mixed_portrait` is the one document whose HEAD bytes are written **over their own
   paper** (16,313 twips against a 11,904-twip landscape sheet). That is a modelling error worth a
   run of its own, independent of this arm.

## 5. Numbers for the report

```
Google refused        15   (unchanged - the arm that cleared one was refused by the gate)
LibreOffice refused    6   (unchanged)
Google clean          13 of 244
patches in hand        0   (1 built, measured, reverted)
documents the arm moved         19 of 244
Google page counts measured on it  19 of 19, live through Drive
refusals it cleared             1  (59: 3 -> 2)
documents it damaged            1  (25_signature_block_underscores_txtpos 2.05 -> 22.62)
rows closed            0
attempts               1  (page-count:59_landscape_mixed_portrait, attempt 6, reverted)
```
