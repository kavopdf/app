# THE DOSE THAT CLEARS A GOOGLE REFUSAL IS THE DRIFT, NOT A SHAVE - AND THE ENGINE'S ONLY HEIGHT ARM IS BLIND TO ALL NINE REFUSED DOCUMENTS

16 Dec 2026, fixer slot 00:50 IST. Engine in the tree `7cef7b3b4a2da27c`, 244 of 244 measured.
STAGE A: Google refused 9 of 244, LibreOffice refused 0 of 244.

Every number below was produced by a tool in this run. Nothing is remembered.

---

## 1. What was measured, on the renderer the user opens

Five renders of `300_prescription_rx`, all through Drive this run (`gpage-local.py`, one unique
upload name per arm, each export kept on disk at `/scratch/work/gpage-local-<tag>.pdf`). The source
PDF is 1 page; the engine writes 1 page of flow; Google answers 2.

| arm | change to the .docx | Google pages | `Dr. Meera Krishnan` y | source y | drift |
|---|---|---:|---:|---:|---:|
| control | none | **2** | 778.9 | 699.8 | **+79.1 pt** |
| `s1580` | `w:before` 7754 → 6174 (the page's largest gap, −79 pt) | **1** | **699.9** | 699.8 | **+0.1 pt** |
| `noanch` | all 43 `<wp:anchor>` drawings stripped | 2 | 775.2 | 699.8 | +75.4 pt |
| `hruleD` | table 1 `trHeight hRule` `atLeast` → `exact` | 2 | 778.9 | 699.8 | +79.1 pt |
| `hruleE` | both tables `atLeast` → `exact` | 2 | 778.9 | 699.8 | +79.1 pt |

LibreOffice, same control .docx, rendered on this pod: **1 page**, `Dr. Meera Krishnan` at **734.9**
— a drift of **+35.1 pt**. So LO drifts too; Google drifts 44 pt further.

### What this settles

* **A shave is not automatically a displacement.** The previous run's report said "the page count
  is bought with the placement" and refused the arm on that basis. That is true of a dose LARGER
  than the drift. At the drift, the shave puts every block back on the coordinate the source PDF
  drew it at: 699.9 against 699.8, 711.4 against 711.0, 787.9 against 787.0. The shave is a
  **correction**, and it is the only payer measured to work on this row.
* **The 43 anchored drawings are not the cause.** Stripping every one of them moves the page by
  3.7 pt and leaves it at 2 pages. Refuted by measurement, not by argument.
* **Google ignores `w:trHeight`'s `hRule` entirely.** `atLeast` → `exact` on four rows, then on nine
  rows, produces a render identical to the control to 0.1 pt. There is no value of `hRule` that makes
  Google lay a row at its declared height, which is the same conclusion
  `FINDINGS/18-displacement-RULED-ROW-PITCH-IS-GOOGLE-ONLY-27NOV-fixer.md` reached from the other side.
* **The page the engine writes is 79.1 pt taller than the engine's model says it is.** The model
  printed `writtenTw=16664 budgetTw=16836` — 172 tw (8.6 pt) of *slack* — on a page Google overflows
  by 79 pt. The model's error is 9x its own fit reserve (`p2w.fitreserve`, 96 tw), so the guard that
  exists to stop exactly this never fires.

## 2. The engine's only height-correction arm cannot fire on any of the nine

`loAutoDeficitTw()` is the one term in the writer that charges a page for the height a renderer lays
above what the model charges it. It is gated twice:

1. `if (loDef[1] > 0)` — the page must carry a **floored fragment**, `w:line < 120`;
2. `loFaceEm(face)` must return a measured ratio, and the table carries **six** faces:
   `NotoSansDevanagari, NotoSerifTamil, NotoSans, Times New Roman, Liberation Serif, Liberation Sans`.

Measured this run, `w:ascii` over the nine refused `.docx`:

| document | faces it actually names | in the table? |
|---|---|---|
| 041122-Account_Opening_Form | Effra, Effra-Medium, Webdings | no |
| 300_prescription_rx | DejaVuSans, DejaVuSerif | no |
| 330_cad_drawing_sheet | DejaVuSans | no |
| Account_Opening_Form_Fillable_filled | Effra, Arial, ZapfDingbats, Effra-Medium | no |
| Prakashan_Print_Fidelity_Handbook | Noto-Sans, Noto-Serif, Noto-Sans-Devanagari, Noto-Nastaliq-Urdu | no |
| eq-matrix-05 | CM10, F34, F36, CMSY10 | no |
| itr-computation-with-slab-table | Arial | no |
| price-list-right-aligned-amounts | Arial, Times New Roman, Courier New | partly (Times New Roman only) |
| script-devanagari-heavy-08 | NotoSerifDevanagari, NotoSans | partly (NotoSans only) |

**Eight of the nine name no face the table carries.** The arm is `return`ed out for every one of them
before it computes a single twip. The code's own comment is right — "an unmeasured face is not a
guessed number" — so the defect is not the refusal to guess, it is that **the faces the corpus
actually uses were never measured.** A table of six faces over a corpus that names Effra, DejaVu,
Arial, CM10 and the Noto families is a detector that reads zero on every document it was built for.

`300_prescription_rx` also fails gate 1: its only `lineRule="auto"` paragraph above the natural box
is `w:line="477"` (1.99 lines, the `Rx` mark), which is not `< 120`. So even with DejaVuSans added,
that page's deficit would not be charged.

## 3. The model's `lineRule="auto"` reading is the arithmetic that produces the drift

`spacingTw()` sums `w:before` and `w:line` as **twips whatever `w:lineRule` says** — the function's
own doc comment at `DocxWriter.java:844` states this and states it is wrong for `auto`, where the
reader lays `line/240 × S(face,size)`.

`300_prescription_rx` carries 13 auto paragraphs. The two directions do not cancel:

* `w:line="240" auto` at `sz 13` (6.5 pt): the model charges 240 tw (12.0 pt); a reader lays one line
  of the face, ~151 tw (7.6 pt). The model **over**-charges 89 tw per such line, 11 of them.
* `w:line="477" auto` at the `Rx` size: the model charges 477 tw (23.85 pt); the reader lays
  1.9875 lines, ~1018 tw (50.9 pt). The model **under**-charges 541 tw on that one line.

The residue of the two is small, which is why correcting `spacingTw` alone will not clear this page —
and it is also why the model can print 8.6 pt of slack on a page that is 79 pt over. The honest
statement is the one `pending.py` already carries on these rows: *"the height the page is JUDGED
against under-counts Google by ~700-930 twips; correcting that is a different arm from rewriting the
page."* Today's number for `300_prescription_rx` is **1580 tw (79.1 pt)**, measured by finding the
shave that clears it, not estimated.

## 4. What this run did NOT do

No engine change was built. The change this evidence points at — measure DejaVuSans, Arial, Courier
New, the Noto-Serif and Noto-Devanagari faces on this pod, add them to `loFaceEm`, and lift gate 1
from "floored fragments only" to every auto line whose charge exceeds its `w:line` — touches the page
height of every document in the corpus. It needs a 244-document conversion, a full-corpus
`regress.py --check`, and a Google render of every document it moves. That is more than this slot
had left after the diagnosis, and an engine change nobody measured is the one thing OWNERSHIP §4b
forbids. It is written down here so the next run does not pay for this diagnosis again.

## 5. What would overturn this

* A `300_prescription_rx` arm at the same 1580 tw dose that renders 1 page **and** moves
  `Dr. Meera Krishnan` off 699.9 by more than 5 pt. Then the shave is not a correction on this page
  and the whole reading above is wrong.
* A face measured on this pod whose ratio, applied through `loAutoDeficitTw`, does not predict the
  drift this table measured for that document.

## 6. Files

* `/scratch/work/gpage-local-ctl16dec300.pdf` — control, 2 pages
* `/scratch/work/gpage-local-arm16dec300s1580.pdf` — 1 page, source positions restored
* `/scratch/work/gpage-local-arm16dec300noanch.pdf` — anchors stripped, 2 pages
* `/scratch/work/gpage-local-arm16dec300hruleD.pdf`, `...hruleE.pdf` — hRule exact, 2 pages
* `/scratch/work/lo1/300_prescription_rx.pdf` — LibreOffice, 1 page, drift +35.1 pt
* `/scratch/input/overflow-analysis.md` — per-element model audit of all nine (sub-agent, 1857
  top-level elements)

---

## 7. The faces, measured — and the engine change that was built, measured, and REVERTED

`tools/p2w-bench/probe-face-em.py` (written this run) builds two adjacent paragraphs per face at
`w:sz` 40 with `w:line="240" w:lineRule="auto"` and reads the pitch off the rendered words. It
reproduces the four entries of `loFaceEm()` it did not write, which is the only reason to trust the
entries it did:

| face | probe | `loFaceEm()` had |
|---|---:|---:|
| Liberation Sans | 1.1500 | 1.1509 |
| Liberation Serif | 1.1500 | 1.1517 |
| Times New Roman | 1.1500 | 1.1517 |
| Noto Sans | 1.3650 | 1.3636 |
| DejaVu Sans | 1.1650 | **absent** |
| DejaVu Serif | 1.1650 | **absent** |
| Arial (→ Liberation Sans) | 1.1500 | **absent** |
| Courier New (→ Liberation Mono) | 1.1300 | **absent** |
| Noto Serif | 1.3650 | **absent** |
| Noto Serif Devanagari | not measurable — the probe's marker did not render | 1.3036 (as `NotoSansDevanagari`) |

Effra and the CM10/F34/F36 faces are **not** measured and must not be added: they are not installed
on this pod, so their pitch is not a number this pod can produce.

The eight measured entries were added to `loFaceEm()`, the engine rebuilt, all 244 documents
converted, and the full corpus compared against the previous build. **Eight of the nine refused
documents came out byte-identical in `word/document.xml`** — the arm still could not fire on them,
because gate 1 (`w:line < 120`) excludes them and a face alone does not open that gate. One document
moved: `Prakashan_Print_Fidelity_Handbook`, one gap `w:before` 1348 → 327, a 1021 tw (51 pt) shave on
a page that already loses a surplus sheet and plateaus.

**`regress.py --check` REFUSED the change:**

    lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
    bank-statement-horizontal-rules-only: w:before-any 57 now, the mark has 56 for this document
    REFUSED. This commit would land a regression or an unmeasured engine.

The gate is right on both counts. The change moved a document that is not refused today, and the
LibreOffice leg has no result on the new engine — so nothing this run could say would prove that
document did not get worse. The engine was reverted, rebuilt, the corpus re-converted onto
`7cef7b3b4a2da27c`, and the tree committed with no engine change at all. **The measurement is the
deliverable; the engine change is the next run's, and it needs the LO leg re-measured (244 documents,
about 20 minutes) before it can land.**

---

## 8. The face addition was ALREADY refuted on 15 Dec — and this run reproduced it without knowing

`FINDINGS/00_page_count-LO-FAITHFUL-PAGE-TEST-CLOSES-TWO-OF-THE-THREE-LO-ONLY-REFUSALS-15DEC-fixer.md`
§4.3 records that an unmeasured face given a 1.30 default shaved
`bank-statement-horizontal-rules-only` 76.75 pt (Arial 6.5, 19 floored fragments) and
`350_question_paper` 72.05 pt (DejaVuSans 8.0, 18 floored fragments), **with their page counts
unchanged**, and that the arm was changed to return −1 for an unmeasured face *because of that
measurement*.

Those are the same two faces this run measured and added (Arial 1.1500, DejaVuSans 1.1650), and the
gate refused the change on the same document: `bank-statement-horizontal-rules-only: w:before-any 57
now, the mark has 56`. So the face addition is not merely unproven — **it is refuted**: the shave it
produces on that document buys no page, and the 15 Dec run already paid for finding that out. A
measured ratio instead of a guessed 1.30 changes the size of the shave, not the fact that it buys
nothing there.

What this run adds is narrower and still true: **the face table is not the binding gate.** Eight of
the nine refused documents came out byte-identical with the faces added, because gate 1
(`w:line < 120`) excluded them first. The faces are a prerequisite, not the fix.

## 9. The one thing that has never been tried

Lifting `out[1] > 0` in `loAutoDeficitTw` — charging every `lineRule="auto"` line whose charge exceeds
its `w:line`, instead of only floored fragments — **has no attempt anywhere in this repository.**
Searched by a sub-agent this run across `FINDINGS/` (767 files), `HYPOTHESES.md`, `ATTEMPTS.json` and
`PROGRESS.md`; a repo-wide grep for `loDef`, `out[1]` and `line < 120` reaches only the engine and the
15 Dec finding that introduced the gate. The two neighbours that were tried (14 Dec: document-wide
floored rewrite, Google 15 documents worse on share@5; 15 Dec: the 6-document narrowing, Google
refusals 15 → 21) were both reverted, and neither lifted the gate.

The LibreOffice leg that blocked this run's change is cheap: `gverify.py --lo-stale` over 244
documents is recorded as **~6 min** in
`FINDINGS/11DEC-THE-FLOORED-AUTO-BOX-IS-WRITTEN-IN-THE-WRONG-UNIT-3-LO-REFUSALS-MEASURED-NOT-LANDED-relay.md`
and as "about 20 minutes" in this repository's own report text; the two figures disagree and the
6-minute one names the tool and the flag. Either way it is affordable, and paying it is what this run
did not do.

---

## 10. The gate lift, measured without building it — it pays half the debt and clears nothing

The gate lift needs no engine build to be measured, because its whole effect on a page is one number:
the dose `loAutoDeficitTw` would report. Computed from `300_prescription_rx`'s own XML with the faces
this run measured:

| paragraph | `w:line` | `w:sz` | face | charge `max(line,120)/240 × em × size` | excess over `w:line` |
|---|---:|---:|---|---:|---:|
| 0 (hospital bar) | 240 auto | 26 | DejaVuSans | 303 | **63** |
| 20 (`Rx`) | 477 auto | 52 | DejaVuSerif | 1204 | **727** |
| the other 11 auto paragraphs | 240 auto | 13–18 | DejaVuSans | 151–210 | 0 |
| **total the gate lift would pay** | | | | | **790 tw = 39.5 pt** |

That dose was applied to the page's largest gap (`w:before` 7754 → 6964) and rendered by Google Docs:

| arm | change | Google pages | `Dr. Meera Krishnan` y |
|---|---|---:|---:|
| control | none | 2 | 778.9 |
| **`gatelift790`** | `w:before` 7754 → 6964 (the gate lift's exact dose) | **2** | **739.4** |
| `s1580` | `w:before` 7754 → 6174 (the measured drift) | **1** | **699.9** |

**The gate lift moves the page 39.5 pt up and leaves it at two pages.** Predicted 739.4, measured
739.4. It is a displacement with no gain: the arm can account for 790 of the 1580 tw the page is
actually over, so it pays half a debt and calls the page fitted. With every face measured, with the
gate lifted, `300_prescription_rx` would still be refused — and it would be refused with its
signature 39.5 pt off its source position instead of on it.

The third term the model would need is **not there either**: charging each table row for the height
its cell content is laid at (`max over cells of Σ before + laid line`, against `w:trHeight`) returns
**0 tw on this page** — every row's content is declared at or under its `trHeight` — while Google
visibly grows the table (its first row starts 11.6 pt below the source's, its second row 19.9 pt).
So the drift is a renderer property that no term available on the XML side predicts, and the honest
statement is: **the only payer measured to clear these pages is the page's own largest gap, dosed at
the drift, and the drift has to be measured per document rather than derived.**

One number worth the next run's attention, offered as a coincidence and not a claim: the measured
drift on this page is **exactly 2.0 ×** the arm's computed excess (1580 / 790). If that holds on the
other refused documents it is a rule; one document is not evidence of a ratio.

## 11. What the next run should do, in order

1. `gverify.py --lo-stale` over 244 (recorded as ~6 min, `FINDINGS/11DEC-...-relay.md`) so the LO leg
   is not blind, then land the measured faces — they are a prerequisite for any arm here.
2. Measure the drift on the remaining eight refused documents the way this run measured it on
   `300_prescription_rx`: bisect the largest gap until Google answers with the source page count, and
   read the shift of the last block. That is two to three Drive renders each, ~25 in total.
3. Only then decide whether the drift is a per-document measured dose (which the pipeline cannot run
   at corpus scale inside a slot) or whether the 2.0 ratio holds. **Do not build the gate lift on its
   own: this run measured what it does, and it does nothing.**
