# ATTEMPT 122 — the residual after the pre-table spacer's exact line became an auto line is a STAIRCASE, not a block shift, and no declaration in word/document.xml carries it

**1 Jan 2027, agent run. Read-only.** Nothing committed, no engine code touched. Clone at HEAD
`84eaae32edcc7944`. The three arm records were read from the copies handed to this run
(`303_discharge_summary.arm.json`, `302_radiology_report.arm.json`, `342_packing_list.arm.json`);
the repo's own store is at HEAD and was not modified.

## 0. The answer in one paragraph

The arm replaced the pre-table spacer's exact line and it did exactly what the spacer law predicts
(**303: −5.50 pt, 302: −4.92 pt, against 4.45 pt predicted by the 2.29× charge alone plus the
measured 0.298 pt auto line**). What is left, med_dy 9.5 / 7.7, is **not a block shift at all**:
per-run dy is **monotone in the run's position on the page** — 2.75 pt at `DIAGNOSIS` (source y 92)
rising to 10.16 pt at `Resident Medical Officer` (source y 734) on 303, and 4.16 pt at the table
head (y 96) to 16.06 pt at the footnote (y 772) on 302. Its slope is the per-line **face-box
excess** `(FACE_EM − 1.15) × size` — Google lays DejaVuSans at 1.2153 em and DejaVuSerif at 1.2000
em where the engine's auto construct assumes 1.15 em (`w:line="240" w:lineRule="auto"` with
`w:before = pitch − 1.15·size`) — accumulated over the lines above each run. Regression of measured
dy on that accumulation: **slope 1.038 (303, above the table), 1.056 (303, below it), 1.094 (302),
R² 0.974 / 0.988 / 0.992.** No single declared vertical quantity equals the residual; the only one
that lands within 1 pt is the arm's own new `w:before` (10.00 pt on 303, 8.50 pt on 302), and the
shape of the data refutes it. **The residual is carried by a renderer metric (the per-face line
box), not by a declaration — but it is reachable by a per-paragraph `w:before`/`w:line` rewrite the
engine already contains and keeps out of scope on exactly these two documents.**

---

## 1. What I could measure, and how

| | how |
|---|---|
| per-run dy | the three arm JSON records (Google render, `displacement.out_runs`) |
| source baselines / source pitches | PyMuPDF `span.origin[1]` on the corpus PDFs |
| declared quantities | the built `.docx` at HEAD: `word/document.xml` + `word/styles.xml`, parsed with ElementTree |
| the corpus and the .docx | **built here**: `corpus-fetch.sh` (244/244), `jdk-fetch.sh`, `build-engine.sh` (8 s), then `ConvertAll` on the three PDFs into `/scratch/work/p2w/out/` — no shortcut, the full toolchain |
| Google itself | **not renderable in this sandbox** — every Google number below is either from the arm records or from the measured laws in `FINDINGS/` |

---

## 2. Q1 — the per-run dy is a STAIRCASE on both documents

`dy` = render baseline y − source baseline y; positive = the render sits LOW.

### 303_discharge_summary (arm: med_dy 9.5, worst 10.2, 45 runs matched, 37 out, budget 3)

| dy (pt) | size (pt) | tolerance (pt) | dy/tol | text |
|---:|---:|---:|---:|---|
| 2.75 | 7.0 | 2.45 | 1.12 | DIAGNOSIS |
| 3.07 | 8.5 | 2.97 | 1.03 | Acute exacerbation of bronchial asthma w |
| 3.77 | 8.5 | 2.97 | 1.27 | Breathlessness and dry cough for four da |
| 3.84 | 7.0 | 2.45 | 1.57 | PRESENTING COMPLAINTS |
| 4.71 | 8.5 | 2.97 | 1.58 | Treated with nebulised salbutamol and ip |
| 4.78 | 7.0 | 2.45 | 1.95 | COURSE IN HOSPITAL |
| 5.18 | 8.5 | 2.97 | 1.74 | for the first 24 hours. Symptoms improve |
| 6.11 | 8.5 | 2.97 | 2.05 | Chest X-ray: bilateral perihilar opaciti |
| 6.18 | 7.0 | 2.45 | 2.52 | INVESTIGATIONS |
| 7.04 | 8.5 | 2.97 | 2.37 | Afebrile, saturation 98 per cent on room |
| 7.11 | 7.0 | 2.45 | 2.90 | CONDITION AT DISCHARGE |
| 8.05 | 7.0 | 2.45 | 3.29 | MEDICATION ON DISCHARGE |
| 8.56 | 7.0 | 2.45 | 3.49 | FOLLOW UP |
| 8.88 | 8.5 | 2.97 | 2.98 | Review in chest medicine OPD on 25-03-20 |
| 9.47 | 8.0 | 2.80 | 3.38 | Medicine |
| 9.47 | 8.0 | 2.80 | 3.38 | Dose |
| 9.47 | 8.0 | 2.80 | 3.38 | Frequency |
| 9.47 | 8.0 | 2.80 | 3.38 | Duration |
| 9.47 | 8.0 | 2.80 | 3.38 | Formoterol + Budesonide inhaler |
| 9.47 | 8.0 | 2.80 | 3.38 | 6 mcg/200 mcg |
| 9.47 | 8.0 | 2.80 | 3.38 | 2 puffs twice daily |
| 9.47 | 8.0 | 2.80 | 3.38 | 30 days |
| 9.47 | 8.0 | 2.80 | 3.38 | Tab. Montelukast + Levocetirizine |
| 9.47 | 8.0 | 2.80 | 3.38 | 10/5 mg |
| 9.47 | 8.0 | 2.80 | 3.38 | 0-0-1 |
| 9.47 | 8.0 | 2.80 | 3.38 | 15 days |
| 9.47 | 8.0 | 2.80 | 3.38 | Tab. Azithromycin |
| 9.47 | 8.0 | 2.80 | 3.38 | 500 mg |
| 9.47 | 8.0 | 2.80 | 3.38 | 1-0-0 |
| 9.47 | 8.0 | 2.80 | 3.38 | 3 days |
| 9.47 | 8.0 | 2.80 | 3.38 | Tab. Prednisolone |
| 9.47 | 8.0 | 2.80 | 3.38 | 20 mg |
| 9.47 | 8.0 | 2.80 | 3.38 | 1-0-0 tapering |
| 9.47 | 8.0 | 2.80 | 3.38 | 5 days |
| 9.51 | 8.0 | 2.80 | 3.40 | WARNING SIGNS: return immediately if bre |
| 10.16 | 7.0 | 2.45 | 4.15 | Resident Medical Officer |
| 10.16 | 7.0 | 2.45 | 4.15 | Dr. Meera Krishnan, Consultant |

Shape: **staircase, strictly monotone in page position.** The 12 flow paragraphs above the table
walk 2.75 → 8.05 pt; the five table rows all sit at 9.47 pt (one row = one dy, the rows are
declared 15.00 pt apart in the source and 15.00 pt apart in the render); the four blocks below the
table resume at 8.56 → 10.16. Runs inside the same paragraph share one dy to 0.00 pt, so the
staircase is per-paragraph, not per-run.

* **smallest dy 2.75 pt** (`DIAGNOSIS`, size 7.0), **largest 10.16 pt** (`Resident Medical Officer`
  / `Dr. Meera Krishnan, Consultant`, size 7.0).
* **8 of 45 runs are inside tolerance**, and they are exactly the four header paragraphs: p0 (1
  run, 13.0 pt, tol 4.55), p1 (1 run, 7.5 pt, tol 2.63), p2 (3 runs, 8.0 pt, tol 2.80), p3 (3 runs,
  9.5 pt, tol 3.33) — 1+1+3+3 = 8. Their dy values are **not in the record** (only out-runs are
  stored); the model below puts them at 0.00–1.86 pt.
* **page fails**: n_out 37 against a budget of max(2, 5 % of 45) = 3; worst/tol = 10.16/2.45 = 4.15.

### 302_radiology_report (arm: med_dy 7.7, worst 16.1, 33 runs matched, 30 out, budget 2)

| dy (pt) | size (pt) | tolerance (pt) | dy/tol | text |
|---:|---:|---:|---:|---|
| 4.16 | 7.0 | 2.45 | 1.70 | PATIENT NAME |
| 4.16 | 7.0 | 2.45 | 1.70 | AGE / SEX |
| 4.16 | 7.0 | 2.45 | 1.70 | STUDY DATE |
| 4.16 | 7.0 | 2.45 | 1.70 | ACCESSION |
| 4.70 | 7.0 | 2.45 | 1.92 | REFERRING DOCTOR |
| 4.70 | 7.0 | 2.45 | 1.92 | SEQUENCE |
| 6.13 | 8.5 | 2.97 | 2.06 | ANANYA RAO |
| 6.13 | 8.5 | 2.97 | 2.06 | 34 / F |
| 6.13 | 8.5 | 2.97 | 2.06 | 18-03-2024 |
| 6.13 | 8.5 | 2.97 | 2.06 | RAD-2024-1187 |
| 6.66 | 8.5 | 2.97 | 2.24 | Dr. Meera Krishnan |
| 6.66 | 8.5 | 2.97 | 2.24 | T1, T2, FLAIR, DWI |
| 7.41 | 7.0 | 2.45 | 3.02 | CLINICAL INDICATION |
| 7.73 | 8.5 | 2.97 | 2.60 | Recurrent headache for three months, no  |
| 8.43 | 8.5 | 2.97 | 2.83 | Multiplanar multisequential imaging of t |
| 8.50 | 7.0 | 2.45 | 3.47 | TECHNIQUE |
| 9.37 | 8.5 | 2.97 | 3.15 | The cerebral parenchyma shows normal gre |
| 9.44 | 7.0 | 2.45 | 3.85 | FINDINGS |
| 9.84 | 8.5 | 2.97 | 3.31 | system is normal in size and configurati |
| 10.32 | 8.5 | 2.97 | 3.47 | cerebellum and brainstem are unremarkabl |
| 10.79 | 8.5 | 2.97 | 3.63 | in the left maxillary sinus. |
| 11.79 | 7.0 | 2.45 | 4.81 | IMPRESSION |
| 12.11 | 8.5 | 2.97 | 4.07 | 1. No acute intracranial abnormality. |
| 12.69 | 8.5 | 2.97 | 4.27 | 2. Left maxillary sinusitis. |
| 13.27 | 8.5 | 2.97 | 4.46 | 3. Partially empty sella - incidental. |
| 13.97 | 8.5 | 2.97 | 4.70 | Clinical correlation with ENT opinion fo |
| 14.04 | 7.0 | 2.45 | 5.73 | RECOMMENDATION |
| 14.85 | 8.0 | 2.80 | 5.30 | Dr. A. Bhat, MD, DNB (Radiodiagnosis) |
| 15.61 | 6.5 | 2.27 | 6.86 | Consultant Radiologist - Reg. KMC/28411/ |
| 16.06 | 6.5 | 2.27 | 7.06 | This report is based on the images provi |

Shape: **the same staircase.** 4.16 at the table head → 16.06 at the footnote. Smallest 4.16 pt,
largest 16.06 pt. **3 of 33 runs inside tolerance**, again exactly the three header paragraphs
(p0 12.0 pt, p1 7.5 pt, p2 11.0 pt) — their dy is not in the record.

### 342_packing_list (arm: med_dy 13.4, worst 18.6 — the document that LOST 59_shape_anchor)

| dy (pt) | size (pt) | tolerance (pt) | dy/tol | text |
|---:|---:|---:|---:|---|
| 7.21 | 7.0 | 2.45 | 2.94 | Carton nos. |
| 10.34 | 7.0 | 2.45 | 4.22 | MADE IN INDIA |
| 10.48 | 7.0 | 2.45 | 4.28 | PUNE -> BENGALURU |
| 10.72 | 7.5 | 2.62 | 4.08 | For Shreeji Logistics Pvt Ltd |
| 11.38 | 6.5 | 2.27 | 5.00 | Authorised signatory |
| 12.73 | 7.0 | 2.45 | 5.20 | material. |
| 12.87 | 7.0 | 2.45 | 5.25 | 1-40 |
| 12.87 | 7.0 | 2.45 | 5.25 | Corrugated carton 5-ply |
| 12.87 | 7.0 | 2.45 | 5.25 | 25 |
| 12.87 | 7.0 | 2.45 | 5.25 | 1,000 |
| 12.87 | 7.0 | 2.45 | 5.25 | 480.00 |
| 12.87 | 7.0 | 2.45 | 5.25 | 512.00 |
| 12.87 | 7.0 | 2.45 | 5.25 | 60x40x40 |
| 13.37 | 7.0 | 2.45 | 5.46 | 41-72 |
| 13.37 | 7.0 | 2.45 | 5.46 | Bubble wrap roll |
| 13.37 | 7.0 | 2.45 | 5.46 | 4 |
| 13.37 | 7.0 | 2.45 | 5.46 | 128 |
| 13.37 | 7.0 | 2.45 | 5.46 | 96.00 |
| 13.37 | 7.0 | 2.45 | 5.46 | 104.00 |
| 13.37 | 7.0 | 2.45 | 5.46 | 50x30x30 |
| 13.38 | 8.0 | 2.80 | 4.78 | Total: 108 cartons / 1,284 units / 1,080 |
| 13.87 | 7.0 | 2.45 | 5.66 | 73-96 |
| 13.87 | 7.0 | 2.45 | 5.66 | Stretch film roll |
| 13.87 | 7.0 | 2.45 | 5.66 | 6 |
| 13.87 | 7.0 | 2.45 | 5.66 | 144 |
| 13.87 | 7.0 | 2.45 | 5.66 | 216.00 |
| 13.87 | 7.0 | 2.45 | 5.66 | 228.00 |
| 13.87 | 7.0 | 2.45 | 5.66 | 45x45x25 |
| 14.05 | 7.0 | 2.45 | 5.73 | MARKS AND NUMBERS |
| 14.05 | 7.0 | 2.45 | 5.73 | DECLARATION |
| 14.19 | 7.0 | 2.45 | 5.79 | We hereby declare that the particulars g |
| 14.33 | 7.0 | 2.45 | 5.85 | SHJ/4471/1-108 |
| 14.37 | 7.0 | 2.45 | 5.87 | 97-108 |
| 14.37 | 7.0 | 2.45 | 5.87 | Pallet, wooden 1200x1000 |
| 14.37 | 7.0 | 2.45 | 5.87 | 1 |
| 14.37 | 7.0 | 2.45 | 5.87 | 12 |
| 14.37 | 7.0 | 2.45 | 5.87 | 288.00 |
| 14.37 | 7.0 | 2.45 | 5.87 | 300.00 |
| 14.37 | 7.0 | 2.45 | 5.87 | 120x100x15 |
| 14.54 | 7.0 | 2.45 | 5.93 | that the goods are of Indian origin. The |

**342 is the control that shows the two are different mechanisms.** Its dy is nearly flat
(regression on source y: slope **−0.0034**, R² **0.10**; 7.21 at the first row, 14.54 at y 241, and
the signature block at the bottom is 10.72 — *lower* than the middle), so 342 is a
roughly constant block shift with a large per-row scatter, and the spacer fold's 4.0 pt therefore
moved its flow text as a block relative to its 37 anchored shapes. That is why it lost
`59_shape_anchor` and 303/302 did not: 303 and 302 were **not** uniformly shifted, so the fold
changed nothing about their anchors' relationship to the surrounding text beyond the 2.7 pt the
spacer itself owed.

### The staircase is linear in the lines above, not in y

| regression | slope | intercept | R² | n |
|---|---:|---:|---:|---:|
| 303, 12 flow paragraphs above the table, dy vs Σ(face-box excess) | **1.038** | +0.008 | **0.974** | 12 |
| 303, 4 blocks below the table, same regressor | **1.056** | +1.244 | **0.988** | 4 |
| 302, 18 flow paragraphs below the table, same regressor | **1.094** | +0.699 | **0.992** | 18 |
| 303, dy vs source y | 0.0123 /pt | +4.45 | 0.534 | 37 |
| 302, dy vs source y | 0.0179 /pt | +4.78 | 0.753 | 30 |

The regressor is `Σ (FACE_EM(face_i) − 1.15) × size_i` over the paragraphs above the run, i.e. the
per-line difference between Google's measured line box and the 1.15 em the engine's auto construct
subtracts from `w:before` (`DocxWriter.java:322` `AUTO_LINE_EM`, `:861` `boxTw`). Per-paragraph
increments on 303: DejaVuSans 13.0 pt → +0.849, 9.5 → +0.620, 8.5 → +0.555, 8.0 → +0.522,
7.5 → +0.490, 7.0 → +0.457; DejaVuSerif 8.5 → +0.425. Those are the steps you see in the table
(2.75 → 3.07 → 3.84 → 3.77 → 4.78 → …). Slopes above 1.00 (1.04–1.09) say the real excess is
slightly larger than the 1.15-em model, which is what the source-pitch arithmetic shows: e.g. 302
p6 declares `before=6 tw` (0.30 pt) on a source pitch of 10.00 pt, i.e. a box of 9.70 pt = 1.141 em,
not 1.15 em, so Google's excess there is 0.63 pt and not 0.555 pt. The **form** is exact and the
**coefficient** is right to a few per cent; the model is a fit (resid. sd 0.07–0.26 pt), not a
per-run prediction.

---

## 3. Q2 — the build, so the numbers above are read off real bytes

```
bash tools/p2w-bench/corpus-fetch.sh     -> corpus: 244 PDFs, 244 scored, 0 missing
bash tools/p2w-bench/jdk-fetch.sh        -> java at /scratch/work/.p2w-jdk/jdk/bin/java
bash tools/p2w-bench/build-engine.sh     -> engine built, ConvertAll ready (8s)
ConvertAll (3 PDFs)                      -> 302/303/342 .docx in /scratch/work/p2w/out/
```
`303_discharge_summary pages=1 paragraphs=20 images=2`, `302_radiology_report pages=1
paragraphs=21 images=0`, `342_packing_list pages=1 paragraphs=14 images=0`.

Structural facts the arithmetic depends on (read from the built bytes):

* Both documents are **auto-dominant**: every flow paragraph is written
  `w:spacing … w:line="240" w:lineRule="auto"` with `w:before = pitch − 1.15·size`. No flow
  paragraph is written `lineRule="exact"` except the empty spacers.
* Both carry anchored shapes: 303 = **23** `<w:drawing>` (46 `wp:anchor` tags), 302 = **2**,
  342 = **37**.
* The one `w:lineRule="exact"` body paragraph is the pre-table spacer: 303 p16
  `before=158 line=69 exact sz=2`; 302 p3 `before=137 line=60 exact sz=2`. (303 also carries two
  trailing empty spacers `before=0 line=1 exact` at p22/p23 — below every run that is out, so they
  can move nothing above them.)

---

## 4. Q3 — every declared vertical quantity from the page top to the runs, and its Google charge

Laws applied (all measured in this repo, not assumed): a **text** line's exact box is floored at the
per-face em of the font size (`linebox.py` `FACE_EM`: DejaVuSans 1.2153, DejaVuSerif 1.2000); an
**empty sz=2** paragraph's exact line is charged `max(2.65 pt, 2.29 × declared)`
(`FINDINGS/31DEC-18_DISPLACEMENT-ATT94-SPACER-EXACT-LINE-IS-2.29X-NOT-21.6PCT-31DEC-fixer.md`);
`w:before` is honoured 1:1; `w:lineRule="auto"` with `w:line="240"` lays the reader's own single
line box (`r_face × w:sz`).

### 303_discharge_summary — page top → first out-run (`DIAGNOSIS`, source y 92)

| # | declared quantity | declared | Google charge | excess over the declaration |
|---|---|---:|---:|---:|
| 1 | `w:pgMar w:top` | 144 tw = 7.20 pt | 7.20 pt | 0 (and identical in LO — cancels in dy) |
| 2 | `Heading2` style `w:spacing before=240 after=60` (styles.xml) | 15.00 pt | **not charged** — the paragraph's own `w:before="0" w:after="0"` wins. The arm's own data proves it: the 8 in-tolerance runs are the first four paragraphs and they sit at dy < 2.6–4.6 pt, so no 15 pt offset exists anywhere on this page. This refutes `FINDINGS/31DEC-18_DISPLACEMENT-303-UNIFORM-SHIFT-31DEC-agent.md`, which read HEAD's med_dy 15.0 as that 15.00 pt. | — |
| 3 | p0 `w:line=240 auto`, sz 13.0 DejaVuSans | 1.15 × 13 = 14.950 | 1.2153 × 13 = **15.799** | **+0.849** |
| 4 | p1 sz 7.5 DejaVuSans | 8.625 | 9.115 | **+0.490** |
| 5 | p2 sz 8.0 DejaVuSans | 9.200 | 9.722 | **+0.522** |
| 6 | p3 sz 9.5 DejaVuSans | 10.925 | 11.545 | **+0.620** |
| — | *accumulated at `DIAGNOSIS` (p4's own line excluded)* | | | **2.481** (measured dy **2.75**) |
| 7 | p4…p15, twelve flow paragraphs, `w:line=240 auto` | 1.15·size | `FACE_EM`·size | **+0.425 … +0.555 each**; accumulated at p15 = **7.447** (measured 8.05) |
| 8 | **pre-table spacer** — HEAD: `before=158 (7.90) + line=69 exact (3.45)` = 11.35 pt | 11.35 pt | 7.90 + `max(2.65, 2.29 × 3.45 = 7.90)` = **15.80 pt** | **+4.45** |
| 8a | **pre-table spacer — the arm's form**: `before'=200 (10.00) + line'=27 auto` | 11.35 pt (LO lays 10.00 + 1.35) | 10.00 + **0.298** (the measured Google charge of a 27-tw auto line, ATT119) = **10.30 pt** | **−1.05** |
| 9 | table: 5 rows `w:trHeight 290 atLeast` (14.50 pt) | 14.50 pt/row | 14.50 pt/row — the row height, not the cell content, is the advance | 0 to the flow below; the cell paragraphs themselves (`before=67`, `line=189 exact`, sz 8.0 DejaVuSans) are charged `max(9.45, 1.2153 × 8 = 9.72) = 9.72`, i.e. **+0.2724 per row, 5 rows = +1.362**, which is what the constant +1.24 pt intercept after the table is made of |
| 10 | p18…p21 four flow paragraphs below the table | 1.15·size | `FACE_EM`·size | +0.457/+0.555/+0.522/+0.457 |
| 11 | two trailing empty spacers `before=0 line=1 exact` | 0.05 pt | `max(2.65, 0.11)` = **2.65 each** | +2.60 each — **below every out-run, cannot move anything above them** |

**Total face-box accumulation over the 21 flow paragraphs: 19.546 pt.**

### 302_radiology_report — page top → first out-run (the table head, source y 96)

| # | declared quantity | declared | Google charge | excess |
|---|---|---:|---:|---:|
| 1 | `w:pgMar w:top` | 527 tw = 26.35 pt | 26.35 pt | 0 (cancels in dy) |
| 2 | p0 sz 12.0 DejaVuSans `line=240 auto` | 13.800 | 14.584 | **+0.784** |
| 3 | p1 sz 7.5 | 8.625 | 9.115 | **+0.490** |
| 4 | p2 sz 11.0 (also `Heading2`, `before=268`) | 12.650 | 13.368 | **+0.718** |
| 5 | pre-table spacer HEAD `before=137 (6.85) + line=60 exact (3.00)` = 9.85 pt | 9.85 | 6.85 + `max(2.65, 2.29 × 3.00 = 6.87)` = **13.72** | **+3.87** |
| 5a | spacer ARM `before'=170 (8.50) + line'=27 auto` | 9.85 | 8.50 + 0.298 = **8.80** | **−1.05** |
| 6 | table: 4 rows (`trHeight` 200/240/200/200 atLeast), cells `line=165/201/200 exact` at 7.0/8.5 DejaVuSans | — | charged `max(declared, FACE_EM × size)`: 8.51 / 10.33 / 8.51 / 10.33 | +0.26/+0.28/+0.26/+0.33 |
| 7 | p5…p22, 18 flow paragraphs below the table | 1.15·size | `FACE_EM`·size | +0.424 … +0.555 each |

**Total face-box accumulation over the 20 flow paragraphs: 14.289 pt.**

### Which single term equals the residual to within 1 pt?

| term | 303 (residual med_dy **9.5**) | 302 (residual med_dy **7.7**) |
|---|---:|---:|
| spacer ARM `w:before` alone (200 tw / 170 tw) | 10.000 — **0.50 off** | 8.500 — **0.80 off** |
| spacer ARM before + 0.298 auto line | 10.298 — 0.80 off | 8.798 — 1.10 off |
| spacer ARM declared before+line | 11.35 — 1.85 off | 9.85 — 2.15 off |
| `w:pgMar w:top` | 7.20 — 2.30 off | 26.35 — 18.65 off |
| `Heading2` style before (240 tw) | 12.00 — 2.50 off | 12.00 — 4.30 off |
| `Heading2` style before+after (300 tw) | 15.00 — 5.50 off | 15.00 — 7.30 off |
| spacer HEAD charge / largest line box | 15.80 — 6.30 off | 13.72 — 6.02 off |
| spacer HEAD excess over its declaration | 4.45 — 5.05 off | 3.87 — 3.83 off |
| table face-box excess (5 × 0.2724 / 4 rows) | 1.362 — 8.14 off | 1.09 — 6.61 off |
| Σ of every face-box excess on the page | 19.546 — 10.05 off | 14.289 — 6.59 off |

**The only term inside 1 pt is the arm's own new `w:before` — and it is a coincidence, refuted three
ways:** (i) it is one number for the whole page while the measured dy runs 2.75 → 10.16 pt;
(ii) it sits *above the table only*, yet the runs **above** it (`DIAGNOSIS` 2.75, `Acute
exacerbation` 3.07, `PRESENTING COMPLAINTS` 3.84, …) are displaced too, and by a strictly
increasing amount; (iii) the arm removed exactly the spacer's excess (5.50 / 4.92 pt measured
against 4.45 + 1.05 = 5.50 predicted), so the spacer is already accounted for and cannot be
charged twice. **No declared vertical quantity in word/document.xml accounts for the residual.**

---

## 5. Q4 — could the engine change it, or is it a renderer behaviour?

**Both, and the distinction matters for what is left to try.**

* It is a **renderer behaviour with no declaration to fix**: the residual is Google's per-face line
  box (DejaVuSans → Verdana 1.2153 em, DejaVuSerif 1.2000 em) minus the 1.15 em the engine's auto
  construct assumes. There is no attribute anywhere in `word/document.xml` that is wrong; every
  declaration is at its source value, and the one construct that *was* mischarged (the spacer's
  exact line) the arm has just paid. Nothing to "correct" — the page's own geometry is what the
  document says.
* It **is** carried by a construct the engine could change, and the engine already contains it:
  `boxExactExactEm()` / `autoBoxFaceEm()` (`DocxWriter.java:605-795`, attempts 55/64/95/113) write
  `w:before = pitch − r_face·size` and `w:line = r_face·size` (or `(r_face + (LO_BOX − 1.15))·size`)
  so that Google advances the pitch and LibreOffice still advances `before + line` = the same
  pitch. That is a **per-paragraph rewrite of 21 (303) / 19 (302) `w:before` values**, each by
  `(FACE_EM − 1.15)·size` = 0.42–0.85 pt.
* It is **out of scope on both of these documents**: `boxExactDocOk` is set from the first-pass
  bytes only when the document carries no anchored shape (`DocxWriter.java:2649`,
  `!documentXml.contains("wps:wsp")`). 303 carries **23** anchored drawings, 302 carries **2**.
  The reason for the scope is on the record: the box-exact arm cost `312_affidavit_stamp_paper`
  `59_shape_anchor`, and attempt 119's hairline-spacer arm cost `59_shape_anchor` on two documents.
* And the auto-branch variant that is *not* shape-scoped (`autoBoxFaceEm`, attempt 113) returns
  1.215 for DejaVuSans but **0 for DejaVuSerif on purpose** — the comment at `:790` records that
  adding it "moved 315_gazette_notification and deepened its debt ratchet (share@5 5.21 → 5.71,
  Google 42/42 unchanged)". Both of these documents are mixed-face (DejaVuSans headings and
  DejaVuSerif body), so half the staircase is a face the engine has measured and declined.

---

## 6. The next construct to try — and the honest alternative

**Try next: the pitch-exact face box, scoped to a document whose shapes are all hairlines or to
these two documents by name, measured on Google before it is widened.** Concretely, the arm that
writes `w:before = pitch − r_face·size`, `w:line = r_face·size`, `w:lineRule="exact"` on every
flow paragraph whose declared advance already equals the source pitch — with **both** faces in the
table (DejaVuSans 1.2153 **and** DejaVuSerif 1.2000, the second one being the face attempt 113
deliberately left out) — is the only construct whose arithmetic lands on the residual: on 303 it
would remove 2.481 pt at `DIAGNOSIS` and 8.389 pt at `Resident Medical Officer`, taking the
page's dy from 2.75–10.16 to the ±0.3 pt of the fit's own scatter, which is inside tolerance for
every run at 7 pt (tol 2.45) and 8.5 pt (tol 2.97). Its predicted cost is exactly what the scope
exists to prevent: every paragraph top moves by `(r_face − 1.15)·size` relative to the anchored
shapes, and 303 has 23 of them. **That is the trade, and it should be measured on 302 first** (2
anchors, 30 of 33 runs out, worst/tol 7.06 — the larger overshoot and the smaller shape exposure).

**There is no other candidate in the document.** Every other vertical quantity above the out-runs
is already at its source value or already charged at the measured law; the sum of the whole page's
declared vertical space cannot be changed without changing the source pitch, and the pitch is
correct — the page is the right height, the text is inside it, and the drift is a fraction of an em
per line.

---

## 7. What this refutes

* `FINDINGS/31DEC-18_DISPLACEMENT-303-UNIFORM-SHIFT-31DEC-agent.md` — "Google is applying the
  Heading2 style `w:spacing` (240 + 60 = 15.00 pt) on top of the direct `before=0 after=0`, one
  uniform offset for the whole body". **Refuted by the arm's own record.** After the spacer change
  the same document's dy runs 2.75 → 10.16 pt, is strictly monotone in page position, and the first
  four paragraphs (the ones a 15 pt offset above them would move most) are the eight runs that are
  *inside* tolerance. HEAD's med_dy 15.0 was the median of a staircase, not a constant; it moved
  to 9.5 when the spacer was fixed because the whole staircase moved down 5.5 pt.
* "the residual is the spacer" in any form. The spacer's contribution was 4.45 pt of charge
  (5.50 pt with the 0.298 pt auto line) and the arm has taken it; what remains has no
  spacer-shaped term in it.
* "the residual is the `w:lineRule="exact"` floor" for these two documents — their flow
  paragraphs are `lineRule="auto"`; the only exact lines on the page are the spacer (paid) and the
  two trailing spacers (below everything).
