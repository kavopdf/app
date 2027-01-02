# 303_discharge_summary — decomposition of the ~+15 pt uniform vertical shift (18_displacement, Google)

**2 Jan 2027.** Read-only research. Nothing in `kavopdf/app` was modified, committed or pushed.
The only write was a new release tag carrying three probe `.docx` (see §6). No Drive file was deleted.

Inputs read: `/scratch/input/303_discharge_summary.docx` (the engine's output as rendered),
`/scratch/input/303_discharge_summary.pdf` (the source PDF), and a **real Google Docs render**
obtained through Drive (§6).

## 0. Answer

The shift is acquired at **one step**: the **empty spacer paragraph between the
`MEDICATION ON DISCHARGE` heading and the `w:tbl`** — body-level, no runs, `w:before="158"`,
`w:line="69"`, `w:lineRule="exact"`, paragraph mark `w:sz w:val="2"`.

The measured jump is **+6.909 pt**, and the single term that produces it is that paragraph's
`w:lineRule="exact"` line box: the docx declares **3.450 pt** for it (`69 tw / 20`) and Google
Docs lays **8.100 pt**. That is **+4.650 pt** of over-charge on top of the declared
`w:before` (7.900 pt, honoured 1:1). The remaining **+2.259 pt** of the 6.909 is Google's
baseline-in-line-box placement on the two lines that bound the gap, not a spacer term.

Everything below the table carries that step permanently: `dy` is **+15.012 pt** on all 20 table
runs and never returns. My render reproduces the stored verdict: **med_dy 15.012 (stored 15.0),
worst 15.702 (stored 15.65), n_out 37 of 45 runs, 1 page**.

---

## 1. Method for the render (the real one)

The supported route, ~4 Drive calls per file. For the baseline document I used the published
asset; for the three probes I published my own (§6).

```
up = GOOGLEDRIVE_UPLOAD_FROM_URL(source_url=<asset>, name="303_discharge_summary__probe_…",
                                 mime_type="application/vnd.google-apps.document",
                                 parent_folder_id="1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA")
c  = GOOGLEDRIVE_COPY_FILE_ADVANCED(fileId=up["id"], name="…__copy",
                                    mimeType="application/vnd.google-apps.document")
e  = GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=c["id"], mimeType="application/pdf")
```

Baselines are `page.get_text("dict") → blocks → lines → spans → span["origin"][1]`, read with
PyMuPDF on the exported PDF. Table rules are `page.get_drawings()` rects (stroke `width = 1.0`,
zero-height horizontal lines), which are exact coordinates and do not suffer the ±0.2 pt rounding
that the exported text baselines do.

Page geometry: source `595.276 × 841.890`, render `596 × 842` (Google's default A4 rounding);
both one page. No page-level normalisation was applied.

**Nothing failed.** No fallback to a declarative-only decomposition was needed.

---

## 2. Every source span and its matched Google-render span, in flow order

Flow order = sorted by (baseline y, x), which interleaves the three-column patient band. `dy =
render_baseline − source_baseline`, positive = the render sits LOW. `step` = `dy` minus the
previous run's `dy`. All 45 source spans matched a render span (text prefix + size ±1.2 pt);
the render's four zero-width `U+200B` Arial spans were discarded as non-runs.

| # | src y | render y | dy | step | size | font (source) | span text |
|---:|---:|---:|---:|---:|---:|---|---|
| 0 | 22.000 | 20.790 | −1.210 | — | 13.00 | DejaVuSans-Bold | DISCHARGE SUMMARY |
| 1 | 33.000 | 34.130 | +1.130 | +2.340 | 7.50 | DejaVuSans | Shriram Multispeciality Hospital \| IP No. IP/2024/04471 \| Admission 14… |
| 2 | 70.000 | 71.548 | +1.548 | +0.418 | 8.00 | DejaVuSans | PATIENT |
| 3 | 81.000 | 82.829 | +1.829 | +0.281 | 9.50 | DejaVuSans-Bold | ANANYA RAO, 34/F |
| 4 | 70.000 | 71.548 | +1.548 | −0.281 | 7.00 | DejaVuSans | WARD / BED |
| 5 | 80.000 | 82.829 | +2.829 | +1.281 | 8.50 | DejaVuSans | Medical ICU-2 / 07 |
| 6 | 70.000 | 71.548 | +1.548 | −1.281 | 7.00 | DejaVuSans | CONSULTANT |
| 7 | 80.000 | 82.829 | +2.829 | +1.281 | 8.50 | DejaVuSans | Dr. Meera Krishnan |
| 8 | 92.000 | 94.811 | +2.811 | −0.018 | 7.00 | DejaVuSans | DIAGNOSIS |
| 9 | 102.000 | 105.126 | +3.126 | +0.315 | 8.50 | DejaVuSans | Acute exacerbation of bronchial asthma with lower respiratory tract in… |
| 10 | 120.000 | 123.898 | +3.898 | +0.772 | 7.00 | DejaVuSans-Bold | PRESENTING COMPLAINTS |
| 11 | 132.000 | 135.828 | +3.828 | −0.070 | 8.50 | DejaVuSerif | Breathlessness and dry cough for four days, fever for two days. No che… |
| 12 | 151.475 | 156.306 | +4.831 | +1.003 | 7.00 | DejaVuSans-Bold | COURSE IN HOSPITAL |
| 13 | 163.475 | 168.235 | +4.760 | −0.070 | 8.50 | DejaVuSerif | Treated with nebulised salbutamol and ipratropium, intravenous steroid… |
| 14 | 174.950 | 180.185 | +5.235 | +0.475 | 8.50 | DejaVuSerif | for the first 24 hours. Symptoms improved by day three; oxygen discont… |
| 15 | 194.425 | 200.663 | +6.238 | +1.003 | 7.00 | DejaVuSans-Bold | INVESTIGATIONS |
| 16 | 206.425 | 212.593 | +6.168 | −0.070 | 8.50 | DejaVuSerif | Chest X-ray: bilateral perihilar opacities. CBC: total count 12,400 wi… |
| 17 | 225.900 | 233.070 | +7.170 | +1.003 | 7.00 | DejaVuSans-Bold | CONDITION AT DISCHARGE |
| 18 | 237.900 | 245.000 | +7.100 | −0.070 | 8.50 | DejaVuSerif | Afebrile, saturation 98 per cent on room air, peak flow 78 per cent of… |
| **19** | **261.375** | **269.478** | **+8.103** | **+1.003** | 7.00 | DejaVuSans-Bold | **MEDICATION ON DISCHARGE** |
| **20** | **283.875** | **298.887** | **+15.012** | **+6.909** | 8.00 | DejaVuSans-Bold | **Medicine** |
| 21 | 283.875 | 298.887 | +15.012 | 0.000 | 8.00 | DejaVuSans-Bold | Dose |
| 22 | 283.875 | 298.887 | +15.012 | 0.000 | 8.00 | DejaVuSans-Bold | Frequency |
| 23 | 283.875 | 298.887 | +15.012 | 0.000 | 8.00 | DejaVuSans-Bold | Duration |
| 24 | 298.875 | 313.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | Formoterol + Budesonide inhaler |
| 25 | 298.875 | 313.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | 6 mcg/200 mcg |
| 26 | 298.875 | 313.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | 2 puffs twice daily |
| 27 | 298.875 | 313.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | 30 days |
| 28 | 313.875 | 328.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | Tab. Montelukast + Levocetirizine |
| 29 | 313.875 | 328.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | 10/5 mg |
| 30 | 313.875 | 328.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | 0-0-1 |
| 31 | 313.875 | 328.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | 15 days |
| 32 | 328.875 | 343.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | Tab. Azithromycin |
| 33 | 328.875 | 343.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | 500 mg |
| 34 | 328.875 | 343.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | 1-0-0 |
| 35 | 328.875 | 343.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | 3 days |
| 36 | 343.875 | 358.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | Tab. Prednisolone |
| 37 | 343.875 | 358.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | 20 mg |
| 38 | 343.875 | 358.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | 1-0-0 tapering |
| 39 | 343.875 | 358.887 | +15.012 | 0.000 | 8.00 | DejaVuSans | 5 days |
| 40 | 364.375 | 378.481 | +14.106 | −0.905 | 7.00 | DejaVuSans-Bold | FOLLOW UP |
| 41 | 378.375 | 392.797 | +14.422 | +0.315 | 8.50 | DejaVuSans | Review in chest medicine OPD on 25-03-2024 with a peak flow diary. |
| 42 | 396.375 | 411.424 | +15.049 | +0.628 | 8.00 | DejaVuSans-Bold | WARNING SIGNS: return immediately if breathlessness worsens at rest, f… |
| 43 | 733.890 | 749.592 | +15.702 | +0.652 | 7.00 | DejaVuSans | Resident Medical Officer |
| 44 | 733.890 | 749.592 | +15.702 | 0.000 | 7.00 | DejaVuSans | Dr. Meera Krishnan, Consultant |

Derived from the same 45 pairs: median dy **+15.012**, worst **+15.702**, runs out of tolerance
(`clamp(0.35 × size, 1.5, 4.5)`) **37 of 45**. That is the stored verdict (med_dy +15.0,
worst_dy 15.65, n_out 37 of 45) reproduced on a fresh render.

**Note on the other >1 pt steps.** The first step above 1 pt is at run 0 → run 1 (+2.340), but it
does not accumulate: it is the pitch difference between the 13 pt title line and the 7.5 pt
subtitle line, and dy is back to +1.548 four runs later. The steps of **+1.003** at runs 12, 15,
17 and 19 are the per-line drift of the 7 pt `DejaVuSans-Bold` heading lines (Google's
Verdana-Bold line box minus the writer's). The steps of +1.281 at runs 5 and 7 are the source's
two lines at y = 80 and y = 81 being merged onto one Google line at y = 82.829. None of these is
the block shift. **The block shift is the single step of +6.909 at run 19 → run 20.**

---

## 3. The flow position, and what the docx declares between the two runs

Between run 19 (`MEDICATION ON DISCHARGE`, source baseline 261.375) and run 20 (`Medicine`,
source baseline 283.875) the docx declares exactly two things.

**(a) One body-level empty paragraph** — not inside any table, no `w:r`, no `w:t`:

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/>
  <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
             w:before="158" w:after="0" w:line="69" w:lineRule="exact"/>
  <w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>
```

`w:before` 158 tw = **7.900 pt**; `w:line` 69 tw under `w:lineRule="exact"` = **3.450 pt**;
paragraph-mark `w:sz` 2 half-points = 1 pt; declared total **11.350 pt**.

**(b) Then the `w:tbl`**, whose first row is `<w:trPr><w:trHeight w:val="290" w:hRule="atLeast"/>
<w:cantSplit/></w:trPr>` (290 tw = 14.500 pt), and whose cell paragraphs are all
`w:before="67" w:line="189" w:lineRule="exact"` (3.350 + 9.450 pt). The table style is
`KavoTable`; `w:tblCellMar` top is 0; `w:tblBorders` are `sz="3"` (0.375 pt).

The paragraph above the spacer, run 19's own, is a plain body paragraph with
`w:before="308" w:line="240" w:lineRule="auto"` — nothing special.

**The `w:trHeight` is not the carrier.** The table's row rules sit at pitch **15.000 pt** in the
source PDF and at **15.000 pt** in all four Google renders (§4) — identical, so the declared
`trHeight` is laid the same by both and contributes 0.000 pt to the shift. (The 15.000 pt pitch
equals 300 tw, not the declared 290 tw, in both renderers alike; whatever that +10 tw is, it is
the same on both sides and cancels.)

---

## 4. The arithmetic — a differential probe, not an inference

I rendered the same `.docx` four times through Google Docs, changing only the spacer paragraph,
and read the **table's top rule** (`page.get_drawings()`, stroke width 1.0, zero-height line —
exact coordinates). The rest of the file is byte-identical, so the difference between two renders
is exactly what the spacer is charged.

| render | spacer paragraph | table top rule y | charge of the spacer (Δ vs the no-spacer arm) |
|---|---|---:|---:|
| **A** | deleted entirely | 270.500 | — (control) |
| **B** | `w:line="240" w:lineRule="exact"` | 306.500 | **36.000 pt** |
| **C** | `w:line="240" w:lineRule="auto"` | 281.500 | **11.000 pt** |
| **baseline** | `w:line="69" w:lineRule="exact"` (as built) | 286.500 | **16.000 pt** |

Row pitch is 15.000 pt in all four. The heading baseline is 269.478 in all four (the spacer
cannot move what is above it), and every run below the table moves by the same amount as the
table's top rule (checked: footer baseline 733.795 in A → 749.592 in the baseline, Δ 15.797,
against a rule Δ of 16.000 — the 0.2 pt is the exported-baseline rounding, the rule coordinates
are exact).

**`w:before` is honoured 1:1.** All three spacer arms carry the same 7.900 pt constant:

* baseline: 16.000 − 7.900 = **8.100 pt** of line box for a **3.450 pt** declaration → **2.348×**
* B: 36.000 − 7.900 = **28.100 pt** for a **12.000 pt** declaration → **2.342×**
* C (auto): 11.000 − 7.900 = **3.100 pt** for a `w:line="240"` single line

So Google's law for this paragraph is: **charge = `w:before` + 2.34 × (`w:line` / 20)** under
`w:lineRule="exact"`, and **`w:before` + 3.10 × (`w:line` / 240)** under `w:lineRule="auto"`.
The `w:sz w:val="2"` paragraph mark does not enter it — 2.34× is measured at two different
`w:line` values (69 and 240 tw) with the same mark.

### The jump, reconciled to the point

**Declared for the spacer: 7.900 + 3.450 = 11.350 pt. Google lays: 7.900 + 8.100 = 16.000 pt.
Over-charge = 16.000 − 11.350 = +4.650 pt.**

The jump between the two matched baselines is 6.909 pt, so:

```
jump                                    +6.909 pt
  spacer paragraph, w:lineRule="exact"  +4.650 pt   (16.000 laid − 11.350 declared)
  baseline-in-line-box, bounding lines  +2.259 pt   (remainder)
```

The 2.259 pt is measured, not assumed. It is the placement of a baseline inside Google's own
line box rather than the writer's:

* the heading line above — source `MEDICATION ON DISCHARGE` baseline 261.375 to the table's top
  rule 273.375 = **12.000 pt**; in arm A (no spacer) 269.478 → 270.500 = **1.022 pt**. The
  difference is Google putting the baseline 1.022 pt above the bottom of its box where the
  writer's model puts it 0.650 pt above (12.000 − 11.350) → **+0.372 pt**;
* the first table row — source first-row baseline 283.875 is **10.500 pt** below the top rule
  (283.875 − 273.375); the render's 298.887 is **12.387 pt** below it (298.887 − 286.500) →
  **+1.887 pt**. That is the cell paragraph's own `w:line="189" w:lineRule="exact"` being
  ignored and replaced by Google's `r_face × 8 pt` box, exactly as the parent's note records.

`4.650 + 0.372 + 1.887 = 6.909`. (The source's top border is a 0.4 pt stroke whose rect starts at
273.375, so its centreline is 273.575; using that convention the 0.372 becomes 0.172 and the
row term becomes 1.887, summing to 6.909 against 6.709 — i.e. the reconciliation carries a
±0.2 pt uncertainty from the source border's stroke width. The 16.000 pt spacer charge and the
4.650 pt excess do not: those are a difference of two identically-measured width-1.0 strokes.)

### What the 4.650 pt is, in one line

**Google Docs does not implement `w:lineRule="exact"`: it lays the empty paragraph's own line
box at 2.34 × the declared `w:line` (8.100 pt for the declared 3.450 pt), and charges
`w:before` 1:1 on top.** Prior work in `tools/p2w-bench/FINDINGS/` states the same law as law A,
`max(2.65 pt, 2.29 × declared)` (`01JAN-CHARGES-TERM-CENSUS-45-SOLO-01JAN-agent.md`, attributed
to `DocxWriter.java:10688-10690` and `31DEC-…-ATT94-SPACER-EXACT-LINE-IS-2.29X-NOT-21.6PCT-31DEC-fixer.md`).
My two-point measurement here is **2.348× at L = 69 tw and 2.342× at L = 240 tw** — the same law,
2 % apart.

This is *not* the "~12.65 pt" figure in the parent's brief. On this document the empty exact-line
paragraph is charged **8.100 pt**, not 12.65 pt, and it scales with `w:line` (2.34×), not with
the 11 pt docDefaults. I measured it directly rather than relying on the earlier note.

---

## 5. Does the same term appear in the other 43 documents that fail 18_displacement alone?

**Yes — the construct is the commonest one in the class, and 303 is an ordinary member of it
except for its `w:line` value.** I did not redo the census; this is read from prior work in
`tools/p2w-bench/FINDINGS/`:

* `30DEC-SPACER-CENSUS-50-SOLO-18.csv` — of the 50 solo-`18_displacement` documents, **43 carry
  an empty spacer paragraph with `lineRule="exact"` and a `rpr_sz_halfpt="2"` mark**; 7 do not.
  `303_discharge_summary` is the only one of the 43 whose `line_twips` is **69**; the others are
  1, 21, 24, 39, 48, 75, 114, 129, 449. Its `w:before` is 158 tw, mid-range (48–1047 across the
  class).
* `01JAN-CHARGES-TERM-CENSUS-45-SOLO-01JAN-agent.md` — **85 body-level empty exact-line
  paragraphs across the 45 documents, 69 of them immediately before a `w:tbl`.** That census
  also records that 303's stored `docxml` hash does not match any engine state it could rebuild,
  so its row there is the tree's bytes.
* **But the term does not explain the class on its own.** The same census's best single term
  (`cum_spacerA`, the law-A spacer charge above the median paragraph) has Pearson r = **0.345**,
  Spearman ρ = **0.530** on a med_dy sd of 7.41, and the OLS fit
  `med_dy = 0.335 × cum_spacerA + 6.967` leaves a residual sd of **6.95 pt** — "**there is a
  ~+7 pt offset that no declared exact-line charge in the .docx accounts for**". Eight documents
  carry zero body-spacer charge and still read med_dy from −4.2 to +15.0.
* `18_d303-residual-01-303-RESIDUAL-AFTER-ARM-IS-THE-SPACER-INTO-TABLE-01JAN-agent.md` reaches
  the same conclusion for 303 specifically on its own earlier render: "**+7.002 pt of the
  +9.530 pt worst dy sits at ONE step**: from `MEDICATION ON DISCHARGE` across the empty spacer
  paragraph (para 16, `w:before=158 w:line=69 exact`, a 1 pt paragraph mark) into the table's
  first cell row (para 17, `w:before=67 w:line=189 exact`). Declared 24.15 pt against the
  source's 22.50 pt gap; Google lays 29.50 pt." That file also records why neither spacer arm
  fires on 303: its gap is **227 tw**, under `SPACER_FOLD_MIN_TW = 301`.

So: the construct is present in 43 of the 50 solo-18 documents and is a real carrier, but on the
class as a whole it is only part of the displacement. On 303 it is the dominant term at this
step (4.650 of the 6.909 pt jump, and 4.650 of the ~15 pt block shift), the rest being the
per-line baseline-in-box drift that accumulates above and inside the table.

---

## 6. What I did that wrote to the outside world

* Created a release tag **`p2w-explore-02jan-303decomp`** on `kavopdf/app` and uploaded three
  probe `.docx`: `303_probeA_nospacer.docx`, `303_probeB_line240.docx`,
  `303_probeC_auto.docx`. Each is `/scratch/input/303_discharge_summary.docx` with exactly one
  edit to `word/document.xml`:
  A — the spacer paragraph deleted; B — `w:line="69"` → `w:line="240"` (rule unchanged);
  C — `w:line="69" w:lineRule="exact"` → `w:line="240" w:lineRule="auto"`.
  No file in the repository tree was touched; the release is a new tag, not a commit.
* Six Google Drive files were created and **not deleted** (repo rule): the baseline
  `303_discharge_summary__probe_02jan_explore_303` and its copy, plus one document and one copy
  per probe, all in folder `1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA`.
* `git clone --depth 1 https://github.com/kavopdf/app` to `/scratch/work/CS`, read only.

---

## 7. The construct that would remove it

The term **is** docx-visible, and the construct is the `w:line="69" w:lineRule="exact"` on the
empty pre-table spacer emitted at **`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:10709-10714`**
(the `else if (spendTw > 0)` branch, `foldBefore` / `foldLine` with the `w:sz w:val="2"` mark):
declaring the same 227 tw as `w:before="200" w:line="27" w:lineRule="auto"` — i.e. routing it
through the ATTEMPT 114 auto arm at `DocxWriter.java:10696-10706` with
`SPACER_AUTO_LINE_TW = 27` — would put 10.000 pt in the `w:before` Google honours 1:1 and leave
27 tw in a line Google charges about 0.35 pt (measured `f_auto(240) = 3.100 pt`, scaled
linearly; one measurement, extrapolated), for a total of about **10.35 pt against today's
16.000 pt — removing about 5.65 of the 6.909 pt jump** while `before + line` still equals the gap
to the twip so Word and LibreOffice see the identical page. That arm is currently closed to 303
by its own document scope (`spacerAutoOk` requires the first-pass bytes to contain no
`<w:drawing` and no `<w:pict`; 303 has three `<w:drawing>` shape anchors for the header band),
and the cheaper alternative — the ATTEMPT 91 fold arm that puts the whole gap in `w:before` with
a 1 tw hairline — is closed by `SPACER_FOLD_MIN_TW = 301` against 303's 227 tw; the remaining
**2.259 pt** of the jump is not a spacer declaration at all and would need the two bounding
paragraphs' own line boxes (the cell paragraph's `w:line="189" w:lineRule="exact"` at
`DocxWriter.java` cell emission, and Google's baseline-in-box placement on the 7 pt heading) to
be re-declared, so a spacer-only change clears 4.650–5.65 pt of the 6.909 pt step and 4.65–5.65
of the ~15 pt block shift, not all of it.
