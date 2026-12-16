# Three page-count arms, measured on both legs, all three refuted

**17 Dec 2026, relay slot. Engine in the tree at the start and at the end: `cc26032089ec6e51`. No engine
change landed. `regress.py --check` PASS. Corpus restored byte-identical on 244 of 244.**

Stage A, so the only legal row was `00_page_count`. Three attempts, 98 / 99 / 100, each with a patch,
a build, a Google render of its own bytes and a LibreOffice measurement of the same documents.

## The seven, and where each attempt landed

    Google      : 7 refused of 244      LibreOffice : 0 refused of 244
    041122 9->12 · Fillable 9->12 · Prakashan 10->12
    330_cad 1->2 · eq-matrix-05 1->2 · itr-slab 1->2 · script-devanagari-heavy-08 1->2

| attempt | arm | documents changed | Google | LibreOffice | verdict |
|---|---|---:|---|---|---|
| 98 | non-Latin line box, scoped to letters above U+024F | 6 | `script-devanagari-heavy-08` 2→1 | share5 **1.69 → 93.31** | refuted |
| 99 | `-Dp2w.lineRule=auto` | 181 | `script-devanagari-heavy-08` 2→1, `eq-matrix-05` 2→1 | 1.69 → **93.21**, 23.87 → **32.62** | refuted |
| 100 | `-Dp2w.autoSlackTw=4000 -Dp2w.autoSlackAll=1` | 54 | `330_cad_drawing_sheet` 2→2 | 10.83 → **7.08** | no page count gained |

## 98 — the non-Latin line box

`googleLineExcessTw` charged a flat `GOOGLE_LINE_EM` 1.18 em on every flow line, a constant measured on
a Latin page. A substituted Indic face lays taller, so on those lines the page test read room where
Google read overflow. The arm selected 1.75 em for lines whose own text carries a letter above U+024F.

Control with the property absent: byte-identical on **244 of 244**. Arm: **6 of 244** changed (the first
scope, any codepoint above U+024F, moved 11 — five of them for one em-dash or one bullet).

Google, release `p2w-glineem-nonlatin-17dec`: `script-devanagari-heavy-08` **2 → 1, cleared**; the other
five unchanged; nothing worse. LibreOffice, `measure1.py`, same engine, only the property differs:
share5 **1.69 → 93.31**, median 0.96 → 38.40 pt, max 21.12 → 142.08. The control reproduces
`RANKING.csv` exactly at 1.69.

## 99 — `w:lineRule = auto`, re-measured on this engine

The repo's own 08 Dec note said this takes 8 of 10 refused documents from two pages to one and breaks
none of 4 that already pass, and it had not been re-measured since the engine moved four times. It is
still true on the Google half, and the pixel half is what closes it:

    Google   script-devanagari-heavy-08 2 -> 1  CLEARED
    Google   eq-matrix-05               2 -> 1  CLEARED
    Google   itr-slab 2->2 · 330_cad 2->2 · Prakashan 12->12 · 041122 12->12
    Google   Account_Opening_Form_Fillable_filled UNMEASURED (tool bridge dropped mid-leg)

    LO       script-devanagari-heavy-08  1.69 -> 93.21   (median 0.96 -> 38.88)
    LO       eq-matrix-05               23.87 -> 32.62

181 of 244 documents change. Two page counts for 91.5 points of ink on one document and 8.8 on the
other.

`Fillable` is recorded **unmeasured**, not clean: `GOOGLEDRIVE_COPY_FILE_ADVANCED` returned
`The tool bridge is unreachable from this sandbox`. A stem with no page number is a document whose
refusal status is unknown, and this finding counts it that way.

## 100 — the wider autoSlack boundary, and the half nobody had measured

The 14 Dec finding ran `autoSlackTw=4000` with `autoSlackAll=1` by hand, measured the Google side, and
recorded that it moved 50 of 244 documents of which only two were refusals. It never measured the pixel
leg. Measured now on the tree engine:

    54 of 244 changed, and only ONE of the seven refusals is among them: 330_cad_drawing_sheet
    Google   330_cad_drawing_sheet 2 -> 2   NOT CLEARED
    LO       330_cad_drawing_sheet 10.83 -> 7.08  (median 5.76 -> 2.88)  IMPROVED

So the probe is not an arm for the seven that remain. It was an arm for `300_prescription_rx` and
`59_landscape_mixed_portrait`, which left the refusal list when the unpaid-cell-growth arm landed on
16 Dec. Recorded so the next run does not spend a slot re-measuring it, and kept as a datum: this is
the only one of the three whose pixel sign is positive.

## What the three together say

All three arms buy a Google page count by re-laying the page, and every page they re-lay loses its ink.
Two of them (`98`, `99`) reach the same document — `script-devanagari-heavy-08` — and take it from
share5 1.69 to ~93 by two different routes. That is not two failures of two ideas: it is one mechanism
observed twice. The page is laid correctly and Google lays it 2717 twips longer than the model charges;
any arm that answers that by rewriting the page destroys the page.

**The shape that has not been tried, and now has three measurements behind it:** deliver the twips
WITHOUT re-laying. `SPILL-DOSE.json` says 20 pt removed from `w:before` clears
`script-devanagari-heavy-08`; the 15 Dec finding measured that dose at corpus scale and refuted it on
the pixel leg too (share5 1.69 → 47.36). So the shave is out as well, for the same reason: it spends
the `w:before` pool. What is left is a change to the model, not the page — charge Google's real line
box so the page test reads the truth — and `98` is exactly that change, failing only because the truth
makes the engine rewrite. **The arm that has not been tried is a charge that makes the test read the
truth WITHOUT granting the rewrite permission it currently implies.**

## State left behind

Engine reverted (nothing to revert — no `.java` was changed in 99 or 100; `98` was reverted earlier in
this run), corpus reconverted on `cc26032089ec6e51`, **244 of 244 byte-identical to the measured
build**, `regress.py --check` **PASS**, `gverify.py --report` **244 of 244 current on both renderers,
13 clean in Google, 7 refused, 0 refused in LibreOffice**. Attempts 98, 99 and 100 recorded against
`00_page_count`, all three `reverted`, 0 of 244 moved.
