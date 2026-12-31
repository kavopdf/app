# 300_prescription_rx — what the remaining +28.4 pt is made of, after attempt 88

Scope: read-only analysis of `kavopdf/app` at HEAD `cd90441`, the attempt-88 release asset
`p2w-att88-dvs-nolo-31dec/300_prescription_rx.docx`, the source PDF
`tools/engine-verify/real/pdfs/300_prescription_rx.pdf`, and the stored HEAD verdict
`benchmarks/gverify/300_prescription_rx.json`. No repository file was modified; no Google tool was
called.

**Every number below is labelled MEASURED (a stored render or a render made here) or MODELLED
(arithmetic on the .docx with a law the repo already measured, fitted to the measured HEAD dy).**

---

## 0. What the "+28.4 pt" is

* MEASURED, attempt-88 render: page 1's last text block sits at y **815.4** of 842; the source puts
  it at **787.0** → **+28.4**. Its ink bottom: **830.9** against the source's **802.5** → **+28.4**
  (`FINDINGS/18_dB-11-ATT88-DOCX-PREDICATES-300-REFUSAL-31DEC-agent.md`, table row 28 note).
  The 1 pt trailing anchor paragraph (p56, `w:line="1" w:lineRule="exact"`, holding the signature
  anchor `posOffset 8228200`) is pushed to page 2 → the page-count refusal.
* MEASURED, HEAD: `med_dy 65.5`, `n_out 49` of `runs_matched 50`, worst `102.47`
  (`benchmarks/gverify/300_prescription_rx.json`).
* The attempt-88 finding also quotes **28.4 as the post-construct `med_dy`**. That is a different
  quantity from the last-block drift. My model of the att88 .docx (below) puts the **table-2 rows
  at ~60 pt** and the **foot at 29.1 pt**, so the median over the 50 matched runs should still be
  the table (~60), not 28.4. **The +28.4 is the foot-of-page drift, and that is the number this
  report decomposes.** (Flagged, not resolved: the att88 `med_dy` itself was never stored in the
  repo — the store was restored when the attempt was reverted.)

### How the decomposition was obtained

1. **MEASURED** per-run Google dy at HEAD (the 40 `out_runs` in the stored record) — 9 distinct
   anchors: `tbl1 label 13.74`, `tbl1 value 15.21`, `Flat 402 15.74`, `Rx 20.37`,
   `tbl2 header 65.47`, `rows 66.47 / 67.47 / 68.47 / 69.47`, `Advice 68.92`,
   `bullets 69.55 / 70.07 / 70.59`.
2. **MEASURED** on this pod (LibreOffice render of the att88 .docx and of a reconstructed HEAD
   .docx): the att88 construct advances every one of the 12 affected paragraphs exactly the pitch;
   the table rows advance 17.00 pt; the 'Rx' line is laid by LibreOffice at
   (477/240)·1.225·26 = 63.3 pt, i.e. **LibreOffice over-charges the same line the same way Google
   does** (LO att88: Rx baseline 151.7 → tbl2 header 217.5 = 65.8 pt against a 29.5 pt source gap).
3. **MEASURED** paragraph spacing of the att88 .docx (unzip, `word/document.xml`). HEAD is the
   same document with the 12 attempt-88 paragraphs restored to the plain auto construct
   (`w:before = pitch − round(1.15·size·20)`, `w:line="240" w:lineRule="auto"`); that restoration is
   confirmed byte-for-byte against three stored builds that still carry HEAD's auto branch
   (`benchmarks/gv-auto/…`, `benchmarks/gverify-stage-12dec-bodgap/…`, release
   `p2w-exactbranch-29dec`): p1 `before=0`, p2 `46`, p48 `168`, p49 `96`, p50 `36`, `w:line="240"`.
4. A small Google layout model, whose only free parameters were fitted to the 9 measured HEAD
   anchors: **rms 0.59 pt, max error 1.08 pt**. It then predicts the att88 foot at **29.13** against
   the **28.4** actually measured — 0.7 pt out. The laws it uses are the repo's own measurements:
   * Google reads `w:lineRule="auto"` as a **multiple**: box = (w:line/240) · r · size, r = 1.215
     for DejaVuSans (measured here twice: the 8 pt bullets give 240/240 · 1.215 · 8 = 9.72 and the
     measured pitch is 1.8 + 9.72 = 11.52; the 26 pt 'Rx' line needs 477/240 · 1.215 · 26 = 62.79
     to reproduce the measured Rx→table jump of +45.10);
   * Google **ignores** `w:lineRule="exact"` and lays its own r·size box (attempt 64/67 comments);
   * an **empty** exact paragraph costs Google 1.87 + 1.73·L for a declaration of L pt
     (`FINDINGS/30DEC-18_DISPLACEMENT-ATT76-THE-TABLE-SPACER-PARAGRAPH-30DEC-fixer.md`);
   * a ruled row costs +1.00 pt a row (MEASURED directly: 65.47 → 66.47 → 67.47 → 68.47 → 69.47).

---

## 1. The accounting of the +28.4 pt

### 1a. The drift chain at the foot of the page, after attempt 88

Each line is the increment of the drift between two consecutive text blocks — that is, what the
block above it costs Google against the pitch the page drew. **MODELLED**, with the two MEASURED
values marked.

| # | block (paragraph / table row) | docx it is laid from | step (pt) | how it was obtained |
|---|---|---:|---:|---|
| — | page top → p1 `SHRIRAM MULTISPECIALITY HOSPITAL` (13 pt) | — | **+0.21** | MODELLED (page-top placement, fitted constant 4.01 pt against p1's own box) |
| 1 | p1 → p2 `14 Residency Road…` (7.5 pt) | att88 exact, `before=37 line=182` | **+1.63** | MODELLED |
| 2 | p2 → p3 `Dr. Meera Krishnan…` (9 pt) | `before=241 line=219` | **−0.46** | MODELLED |
| 3 | p3 → p4 `Reg. No. KMC…` (7 pt) | `before=50 line=170` | **+0.62** | MODELLED |
| 4 | p4 → **table 1, row 1** (`NAME…`, 7 pt) | row `trHeight 200 atLeast`; cell `before=35 line=165` | **+8.29** | MODELLED; of it **+3.38** is the empty flow spacer p5 (`before=219 line=95`: Google 10.95 + 1.87 + 1.73·4.75 = 21.04 for a 15.70 pt charge) and the rest is the table top |
| 5 | table 1 row 1 → row 2 (`ANANYA RAO…`, 8.5 pt) | row `trHeight 230`; cell `before=29 line=201` | **+1.32** | MODELLED (the measured HEAD step is +1.47) |
| 6 | table 1 row 2 → row 3 (`ADDRESS` / `WEIGHT`, 6 pt) | row `trHeight 170`; cell `before=28 line=142` **+ two hairline empty paragraphs `w:line="1"`** | **−2.55** | MODELLED |
| 7 | table 1 row 3 → row 4 (`Flat 402…`, 7.5 pt) | row `trHeight 170`; cell `before=0 line=162` **+ one hairline empty paragraph** | **+3.57** | MODELLED (the measured HEAD step is +4.53) |
| 8 | table 1 row 4 → **`Rx`** (26 pt, DejaVuSerif) | `before=0 w:line="477" w:lineRule="auto"` | **+3.93** | MODELLED (measured HEAD step +4.63) |
| 9 | `Rx` → **table 2, header row** (`# Medicine Strength Dosage Duration`) | `Rx` `w:line="477" auto`; empty spacer p22 `before=249 line=108`; row `trHeight 340` | **+43.89** | MODELLED; the measured HEAD step is **+45.10** (65.47 − 20.37) |
| 10 | table 2 header → `Advice:` | 5 rows × `trHeight 340` + the ruled-row excess | **+2.82** | MODELLED (contains the 4 measured **+1.00** row steps) |
| 11 | `Advice:` → bullet 1 | `before=156 line=207` | **+0.18** | MODELLED (the construct took the HEAD +0.63) |
| 12 | bullet 1 → bullet 2 → bullet 3 | `before=26 line=194` ×2 | **+0.02, +0.02** | MODELLED (the construct took the HEAD +0.52 and +0.52 — exactly the (1.215−1.15)·8 the attempt removed) |
| 13 | bullet 3 → `Dr. Meera Krishnan` signature block (p52) | `before=7047 line=194` | **−34.83** | MODELLED — the engine's own gap, solved on the exact model, deliberately absorbs 34.8 pt of the drift |
| 14 | p52 → p53 → p54 → p55 (footer) | `before=42/1362/22 line=158` | **+0.45, 0.00, 0.00** | MODELLED |
| | **sum = drift at the last text block** | | **+29.13 MODELLED** | **+28.4 MEASURED** (the 0.7 pt is the model's fit error) |

### 1b. What each construct is worth (counterfactuals on the same model)

| term | what Google lays vs what the engine declared | worth at the foot (pt) | evidence |
|---|---:|---:|---|
| **'Rx' 26 pt paragraph, `w:line="477" w:lineRule="auto"`** | (477/240) · 1.215 · 26 = **62.79 pt** for a **23.85 pt** pitch → **+38.94** over the declaration | **+31.20** | MODELLED; forced by the MEASURED HEAD step Rx 20.37 → table-2 header 65.47 (+45.10 over a 29.5 pt source gap), and independently by the LibreOffice render, which lays the same line at 63.3 pt |
| the 5 ruled rows of table 2 (`trHeight 340` = 17 pt, borders `sz=3`) | Google lays 18.00 pt a row | **+5.00** | MEASURED (the four increments 65.47→66.47→67.47→68.47→69.47) |
| the 3 hairline empty cell paragraphs `w:line="1"` (p15, p16 in row 3; p19 in row 4) | 1.87 + 1.73·0.05 = **1.96 pt** each for a 0.05 pt declaration; they push row 3 from 8.69 to 12.60 and row 4 from 9.11 to 11.07 | **+5.88** | MODELLED (row heights); the 1.87+1.73·L law is the repo's own measurement (attempt 76, 1.96 pt measured for a 0.05 pt declaration) |
| the two empty **flow** spacers p5 (`before=219 line=95`) and p22 (`before=249 line=108`) | 21.04 and 23.66 pt for 15.70 and 17.85 pt of charge | **+5.81 + 5.34 = +11.15** over-charge; **+3.38 and +3.86** recoverable by re-splitting | MODELLED, law as above |
| the header flow paragraphs p1–p4 | attempt 88 already removed the whole (1.215−1.15)·size error; what is left is box-placement, not drift | +1.79 | MODELLED |
| table 1's exact-branch cells (`line=165/201/142/162` against r·size 170/207/146/182) | Google lays r·size, not the hairline | +0.03 | MODELLED — the `trHeight atLeast` governs these rows, so the cell box is nearly free |
| the engine's `w:before="7047"` on p52 | 34.8 pt shorter than the source gap | **−34.83** | MODELLED |
| footer paragraphs p52–p55 | — | +0.45 | MODELLED |

### 1c. The single biggest term

**The 26 pt 'Rx' paragraph (body paragraph 21), written `w:before="0" w:line="477"
w:lineRule="auto"`.** The engine means a 477-twip (23.85 pt) line box; Google reads `w:line` under
`lineRule="auto"` as **1.9875 lines of its own face box** (1.215 em × 26 pt = 31.59 pt) and lays
**62.79 pt**. That is **+38.94 pt of line box**, of which **+31.20 pt** is carried into the drift at
the foot of the page — **more than the whole +28.4 residual**, and the reason the last 1 pt anchor
paragraph spills.

It is not a DejaVuSans-box problem and attempt 88 could not reach it: `boxExactAutoEm` caps the
widened scope at `WIDE_MAX_PT = 18f` and 26 pt is over it, so the paragraph fell through to the
plain auto branch; and even without the cap the box-exact construct is refused there, because the
pitch (23.85) is smaller than the face's box (31.59) so `nb = pitch − r_g·size` is negative and the
`nb >= 0` guard in `spacing()` rejects it. The engine then takes its **floor** path —
`lineOut = beforeTw + lineTw` with `w:lineRule="auto"` — which is what writes the multiple.

---

## 2. Which terms the engine can change without changing LibreOffice's layout

| term | pt | changeable LO-neutrally? | why |
|---|---:|:--:|---|
| 'Rx' 26 pt `w:line="477" auto` | 31.20 | **No** | LibreOffice reads `w:line` under `auto` as the same multiple it is: LO lays 63.3 pt today (measured here: LO att88 Rx 151.7 → table-2 header 217.5). Any write that makes Google lay 31.59 instead of 62.79 makes LO lay 23.85 instead of 63.3. The LO move is *towards* the source (the page draws 29.5 pt there), but it is a move. |
| table 2's 5 ruled rows (+1.00/row) | 5.00 | **No** | the row height is `trHeight 340 atLeast`; shrinking it to 320 moves LO's row by the same 1 pt. |
| the 3 hairline empty cell paragraphs | 5.88 | **Yes, in practice** | they are already `w:line="1"`; deleting them changes LO's row 3 from 8.60 to 8.69 (0.09 pt) and row 4 from 8.15 to 9.11 (0.96 pt), i.e. LO barely moves. |
| the two empty flow spacers p5, p22 | 3.38 + 3.86 | **Yes** | move the whole `want` out of `w:line` into `w:before` (`SPACER_SPEND_FRAC` 0.70 → 1.00, attempt 78): LO's advance is `before + line`, unchanged, while Google's 1.73·L term collapses to 1.73·0.05. Measured on 303 at attempt 76 probe C: table-header dy 14.96 → 9.86 (−5.10 pt) with LibreOffice 47/47 unchanged. |
| table 1's exact-branch cells | 0.03 | **Yes** | the cell arm (`cellBoxSpacing`) writes `before' + line' = before + line`, LO-invariant; it simply does not fire here (`lineTw 165 > 0.5 · boxTw 170`). |
| header flow paragraphs p1–p4, bullets | 1.79 | **Yes** | already on the box-exact construct (attempt 88), which is LO-neutral by construction (`before' + line' = before + line`). |
| the engine's `w:before="7047"` on p52 | −34.83 | n/a | it is a compensation, not a term; it moves with the drift. |

So the residual splits **one big non-LO-neutral term (+31.2) that happens to exceed the whole
residual, and ~19 pt of small terms of which ~15 pt (spacers + hairline cell paragraphs) is
recoverable without moving LibreOffice.**

---

## 3. The proposed engine edit

**File** `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`
**Function** `spacing(int beforeTw, int lineTw, float size, boolean auto, boolean pageFirst, float boxExactEm)` — the AUTO branch's floor path.
**The expression** — today the floor writes the pitch into `w:line` and leaves the rule `auto`:

```java
        int lineOut = 240;
        if (b < 0) {
            lineOut = (int) Math.max(1L, (long) beforeTw + lineTw);
            b = 0;
            autoFloorHits++;
        }
        return "<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\""
                + b + "\" w:after=\"0\" w:line=\"" + lineOut + "\" w:lineRule=\"auto\"/>";
```

**Proposed:**

```java
        int lineOut = 240;
        // A FLOORED PITCH IS A LENGTH, NOT A MULTIPLE OF THE READER'S LINE HEIGHT.
        // w:line under lineRule="auto" is 1/240ths of the reader's own box, so a pitch written
        // there is multiplied by r*size (DejaVuSans 1.215 em): 300_prescription_rx's 26 pt "Rx"
        // is written w:line="477" for a 23.85 pt pitch and both readers lay 1.9875 * 31.59 =
        // 62.79 pt - +38.94 pt on one line, +31.2 pt of the drift at the foot of the page.
        // Under lineRule="exact" Google lays its own r*size box and LibreOffice honours w:line,
        // so the pitch is charged once, as the length it is. Guarded on pitch > 240 tw: below
        // one box the multiple is the smaller of the two and must be kept.
        String rule = (b < 0 && (long) beforeTw + lineTw > 240) ? "exact" : "auto";
        if (b < 0) {
            lineOut = (int) Math.max(1L, (long) beforeTw + lineTw);
            b = 0;
            autoFloorHits++;
        }
        return "<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\""
                + b + "\" w:after=\"0\" w:line=\"" + lineOut + "\" w:lineRule=\"" + rule + "\"/>";
```

**What it does on this document, MODELLED on the fitted layout model:** 'Rx' advances 62.79 → 31.59
pt, the drift at the foot falls **29.13 → −2.07** (measured residual 28.4 → about −2.8), the
table-2 header falls 60.46 → 29.27, and the 1 pt anchor paragraph returns to page 1, so the
page-count refusal that sank attempt 88 goes with it. The document does **not** become clean: the
table-2 rows still sit ~29 pt below where the page drew them, and that is the ruled-row term of
section 1b, which cannot be paid without moving LibreOffice.

**Blast radius.** The guard `b < 0 && beforeTw + lineTw > 240` selects only auto-branch paragraphs
whose pitch was floored *and* is longer than one 240-twip line — for a floored paragraph that means
type above ~10 pt. It must still be measured over the whole corpus (`corpus-convert.py --ensure`,
then the Google render loop) before it may land; nothing was built or measured here, per the
read-only brief.

---

## Open questions

* The attempt-88 `med_dy` for this document was never stored (the store was restored on revert).
  The +28.4 quoted in the finding and in agent B's table is the last-text-block drift
  (815.4 − 787.0 and 830.9 − 802.5). My model says the post-construct `med_dy` should still be the
  table-2 block at ~60 pt. I could not check which of the two the finding's "med_dy" line meant.
* HEAD's exact `w:before` values for p1 and p52 are reconstructed, not read: the 31 Dec HEAD .docx
  for this document is not in the repository and no HEAD release carries it (the `docxml` hash in
  the stored record, `9b67cc74…`, matches no asset I could fetch). The reconstruction was validated
  against three stored builds that still carry HEAD's auto branch, and against the 9 measured dy
  anchors (max error 1.08 pt).
* The model's parameters (auto ascent 0.95 em, exact baseline 0.75 of the box, a 0.40 pt per-line
  constant, a 4.01 pt page-top offset) are fitted to this one document's 9 measured anchors, not
  independently measured; they are good to ~1 pt here and are not proposed as corpus laws.
