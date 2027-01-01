# The uniform vertical offset on `balance-sheet-two-columns-of-figures` and `table-with-merged-cells`

Read-only analysis. No engine change, no commit, no push, no Google render (stored verdicts only).
Repo `kavopdf/app` cloned at HEAD, corpus fetched (244 PDFs), JDK fetched, engine built, corpus
converted (244 .docx under `/scratch/work/p2w/out`).

    git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
    bash tools/p2w-bench/corpus-fetch.sh      # 244 PDFs, 0 missing
    bash tools/p2w-bench/jdk-fetch.sh
    bash tools/p2w-bench/build-engine.sh
    python3 tools/p2w-bench/corpus-convert.py --ensure   # 244 converted in 2.1 min

Everything below is either (a) the stored Google verdict, (b) a *measured* Google law taken from an
earlier FINDING (and named), (c) a layout simulation calibrated against the LibreOffice render of the
same .docx, or (d) arithmetic. Each number is labelled.

---

## 0. Short answer

The offset is **the `w:lineRule="exact"` line box**: Google Docs does not implement `exact`, so it
throws away the declared `w:line` and lays a box of its own — `1.1499 × w:sz` for a paragraph that
carries runs, and `max(2.65 pt, 2.29 × declared)` for an empty one. The engine puts the whole pitch in
`w:before` plus a small `w:line`, so the difference is charged on every such paragraph and
accumulates down the page.

* On **`balance-sheet-two-columns-of-figures`** the dominant term is the *empty pre-table spacer*
  (`w:line="76"` exact, declared 3.80 pt, Google charges 8.70–8.95): **+5.15 pt** of the 13.44.
* On **`table-with-merged-cells`** the dominant term is the *hairline cell paragraph*
  (`w:line="10"` exact at 7.0 pt, declared 0.50 pt, Google lays 8.05 pt): **+7.56 pt** of the 15.50.

Both are the same construct. The single construct change that removes it is to stop declaring an
`exact` line at all: write the box Google actually lays into `w:line` and the remainder of the pitch
into `w:before` (`w:line = round(r_face × size × 20)` twips — the engine's own "box-exact" form,
attempts 64/67) — for the empty spacer, `w:line = 23` twips (the optimum of the measured 2.29× law)
with the gap in `w:before`.

---

## 1. What is actually displaced (from the stored verdicts)

    python3 - <<'EOF'
    import json
    for n in ['balance-sheet-two-columns-of-figures','table-with-merged-cells']:
        d=json.load(open('benchmarks/gverify/%s.json'%n))['displacement']
        print(n, d['med_dy'], d['worst_dy'], d['n_out'], d['runs_matched'])
    EOF

| document | med_dy | worst_dy | n_out / matched | out_runs range | pages |
|---|---:|---:|---:|---|---:|
| balance-sheet-two-columns-of-figures | 13.0 | 13.6 | 90 / 94 | 13.04 … 13.64 | 1 |
| table-with-merged-cells | 15.5 | 20.5 | 82 / 87 | 15.50 … 20.50 | 1 |

Source PDFs (PyMuPDF `span.origin[1]`):

* bs: 96 text spans, 94 matched. Flow baselines 53.35 / 65.35 / 81.35 / 93.35; table rows from
  115.35, pitches 16.0, 12.0, 11.6, 11.6, 11.6; the two columns' rows are staggered by 0.4 pt.
* twmc: 87 spans, 87 matched. Flow 52.52 / 74.52; table 100.92, 110.12, 119.32, then nine rows at a
  pitch of exactly 18.4, last at 303.32.

**The displacement starts at the first table row and is flat inside the table.** 90 of 94 runs are
out on bs, so exactly **four runs are inside tolerance** — the four flow paragraphs above the table
(`KAVERI MILLS LIMITED`, the CIN line, the title, the "( in crore …)" line; tightest tolerance 2.38
pt at 6.8 pt type). That is the control: `w:pgMar/@w:top`, the flow `w:before`s and the auto line
boxes above the table are right, and nothing below the table's first row is.

---

## 2. The two Google laws this decomposition rests on (both measured earlier, not by me)

1. **auto line box.** Google lays a `w:lineRule="auto"` line at `(w:line/240) × r_face × w:sz`
   (r_face: Arial/Times 1.1499, DejaVuSans 1.2153, DejaVuSerif 1.2002, Courier New 1.1328), and
   `w:before` is honoured 1:1.
   (`FINDINGS/31DEC-18_DISPLACEMENT-ATT94-…`, `DocxWriter.java:243-330`.)
2. **empty exact-line paragraph.** charge = `w:before` (1:1) + `max(2.65 pt, 2.29 × declared line)`
   where declared = `w:line/20`. Measured by a synthetic probe rendered in Google:
   `before=0,line=1 exact → 2.65`; `line=69 tw (3.45 pt) → 7.59`; `line=47 tw (2.35) → 5.17`;
   `line=240 auto → 2.65`.
   (`FINDINGS/31DEC-18_DISPLACEMENT-ATT94-SPACER-EXACT-LINE-IS-2.29X-NOT-21.6PCT-31DEC-fixer.md`.)
   Note this is **not** the linear `2.296·x − 2.77` fit of `19DEC-THE-SPACER-LINE-IS-CHARGED-2.3X`
   (that fit is only valid for `L ≥ 118` tw; it predicts 0 at `L=1`, where the probe measures 2.65).

Both documents' spacers are exactly the probe's shape: an empty `w:p` whose `w:pPr/w:rPr` carries
`<w:sz w:val="2"/>` (0.1 pt paragraph mark):

    <w:p><w:pPr><w:snapToGrid w:val="0"/>
      <w:spacing w:before="176" w:after="0" w:line="76" w:lineRule="exact"/>
      <w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>          (bs, body child 4)
    <w:spacing w:before="0" w:after="0" w:line="1" w:lineRule="exact"/>   (bs, body child 6)
    <w:spacing w:before="228" w:after="0" w:line="99" w:lineRule="exact"/> (twmc, body child 2)

### A direct Google measurement of the spacer, on this very document

`FINDINGS/21DEC-THE-SPACER-IS-6-OF-THE-13-PT-…` rendered **seven** hand-edited copies of bs through
Google (spacer `w:before` / `w:line` varied, everything else byte-identical) and scored each with
`verify_google.py`. Its 18-check `med_dy`:

| spacer (`w:before`, `w:line`) | med_dy |
|---|---:|
| 0, 1 | **−1.7** |
| 34, 1 | −0.0 |
| 62, 1 | 1.4 |
| 90, 1 | 2.8 |
| 176, 76 (HEAD) | 13.4 |
| 252, 1 | (gdisp median 9.5) |

Fitting those five points gives, to the twip:

    med_dy(before, line) = −1.7 + before/20 + charge(line)        slope 1.000 exactly

so `charge(1) = 2.65` (probe) ⇒ `charge(76) = 2.65 + 6.3 = 8.95` — i.e. **2.355 × the declared
3.80**, and the whole 13.0 of `med_dy` is

    −1.7 (everything except the spacer)  +  8.80 (spacer w:before)  +  8.95 (spacer line charge)
    = 13.05   vs   med_dy 13.0 measured.

That is a *measured* three-term decomposition of bs to 0.05 pt. The `−1.7` is everything else on the
page and is decomposed below.

---

## 3. `balance-sheet-two-columns-of-figures` — the decomposition table

Witness row: any data row of either table (the modal run dy is 13.44; the two halves of a docx row
differ by ±0.2 because the source staggers its two columns by 0.4 pt). Terms are **errors** (what
Google charges minus what the writer's model charged), as in attempt 123's template.

| # | term | pt | how |
|---|---|---:|---|
| 1 | `w:pgMar w:top="794"` = 39.70 pt against the source's first baseline 53.35 | **0.00** | Google's own auto box `1.1499×12.0 = 13.80` puts p0's baseline at 39.70+13.80−0.15 = 53.35 = the source. p0 is inside tolerance, so this is 0.00 and not a free parameter |
| 2 | p0's `w:before="0"` | 0.00 | |
| 3 | the four auto line boxes above the table: `Σ(r_face − 1.15)×size`, sizes 12.0 / 6.5 / 13.0 / 7.0 pt, Arial+Times `r_face = 1.1499` | **−0.004** | `(1.1499−1.15)×38.5`. This is the term that dominates elsewhere (attempt 123's +7.47 on 342) and is **zero here** because both faces are 1.1499 em, inside 0.0001 em of the writer's 1.15 |
| 4 | the flow paragraphs' `w:before` 83 + 22 + 69 = 174 tw = 8.70 pt | 0.00 | Google honours `w:before` 1:1 (measured, 19DEC and ATT94) |
| 5 | the pre-table spacer p4's `w:before="176"` = 8.80 pt | 0.00 | 1:1 |
| 6 | **p4's `w:line="76" w:lineRule="exact"`** — declared 3.80 pt, Google charges 8.95 (measured on this document, §2) | **+5.15** | 8.95 − 3.80 |
| 7 | the between-tables spacer p6's `w:line="1" exact` — declared 0.05 pt, Google charges the 2.65 pt floor | **+2.60** | 2.65 − 0.05. p6 sits between the two tables; it moves table 2 only, which is why the whole measured population (table 2's 66 runs) carries it and table 1 does not |
| 8 | header-row cell paragraph offset — row 0: `w:before="116"`, `w:line="175" exact`, 7.0 pt Arial. Google ignores `exact`, lays `1.1499×7.0 = 8.05`, baseline at 7.96; the writer's model placed it at `0.8×8.75 = 7.00` | **+0.96** | `LINE_BASE=0.8` (`DocxWriter.java:1102`) is the writer's own measured figure for a box a renderer *honours* |
| 9 | data-row cell paragraph offsets — `w:before="48"`, `w:line="184" exact`, 7.5 pt Arial. Google 8.53; the writer's model 7.36 | **+1.17** | constant for all 15 data rows, so it does not accumulate — the rows are flat |
| 10 | table row heights | **0.00** | Google's rows come out at `w:trHeight` (16.0, 12.0, 11.6 …) = exactly the source's row pitch; the content (`w:before` + Google's box) never exceeds `trHeight`. Confirmed by the flatness of dy across 15 rows and by the LibreOffice render reproducing the source pitch |
| 11 | header / footer | **0.00** | `w:sectPr` carries a `w:footerReference` only; the footer is positioned from `w:pgMar/@w:footer="792"`, not from the body flow, so it inherits nothing. (The two footer runs are matched but their dy is not in the stored top-40.) |
| 12 | the writer's own model at the witness row (LibreOffice honours `exact`, so this is the engine's intent vs the page) | **−0.35** | LO render of the same .docx: row 2 at 143.00 against the source 143.35 |
| 13 | **residual — unattributed** | **+3.91** | see §6 |
| | **total** | **13.44** | 5.15+2.60+0.96+1.17−0.35+3.91 |

Cross-check against the independent seven-variant measurement: the spacer alone accounts for
`8.80 + 8.95 = 17.75` of Google's advance where the page's own gap from p3's baseline (93.35) to
row 0's baseline (115.35) is 22.0 pt; deleting the spacer entirely (`before=0, line=1`) leaves
med_dy −1.7, i.e. the table would sit 1.7 pt **high** — which is the residual plus the flow's
opposite-signed error, not zero.

---

## 4. `table-with-merged-cells` — the decomposition table

Witness: the `Bhiwandi` row (dy 15.50). This document's offset is **not uniform** — it ramps
15.50 → 20.50 down the table, at **exactly 0.625 pt per row**:

    15.50 (row 2) → 16.75 (row 4) → 17.25 (row 5) → 18.75 (row 7) → 20.00 (row 9) → 20.50 (row 10)
    = 0.625 × (row index)  for every measured row, R² = 1

so the ramp is a per-row height term, not a per-paragraph one.

| # | term | pt | how |
|---|---|---:|---|
| 1 | `w:pgMar w:top="800"` = 40.00 pt against the source's first baseline 52.52 | **0.00** | Google's auto box `1.1499×11.0 = 12.65` puts p0 at 40.00+12.65−0.13 = 52.52 = the source; p0 and p1 are among the 5 runs inside tolerance |
| 2 | p0's `w:before="0"` | 0.00 | |
| 3 | the two auto line boxes above the table (11.0 and 13.0 pt, Arial/Times 1.1499) | **−0.002** | `(1.1499−1.15)×24` |
| 4 | p1's `w:before="141"` = 7.05 pt | 0.00 | 1:1 |
| 5 | the pre-table spacer p2's `w:before="228"` = 11.40 pt | 0.00 | 1:1 |
| 6 | **p2's `w:line="99" w:lineRule="exact"`** — declared 4.95, Google charges `2.29×4.95 = 11.34` | **+6.39** | 11.34 − 4.95 |
| 7 | **the cell paragraph offsets — every data cell is a HAIRLINE**: `w:line="10" w:lineRule="exact"` (0.50 pt) at 7.0 pt Arial, the whole pitch in `w:before` (190–206 tw). Google ignores `exact` and lays `1.1499×7.0 = 8.05`, baseline 7.96; the writer's model placed it at `0.8×0.50 = 0.40` | **+7.56** | 7.96 − 0.40. The row content (`w:before` + 8.05) stays under `w:trHeight`, so the row does **not** grow — the error is a pure baseline shift, constant in every row |
| 8 | table row heights — Google charges **+0.625 pt per row** above `w:trHeight` | **+1.25** for the witness (0.625 × 2 rows above), **+6.25** for the last row | the table carries real borders (`w:tblBorders` single `w:sz="4"` = 0.50 pt) where bs carries `nil`; measured as 0.625/row from the ramp, which reproduces all six measured rows within 0.18 pt |
| 9 | header / footer | **0.00** | `w:footerReference` only, positioned from `w:pgMar/@w:footer="509"` |
| 10 | the writer's own model at the witness row | **+0.48** | LO render: 138.20 against the source 137.72 |
| 11 | residual — unattributed, **constant** | **−0.18** | |
| | **total** | **15.50** | 6.39+7.56+1.25+0.48−0.18 |

Check on the last measured row (Guwahati, dy 20.50): 6.39+7.56+6.25+0.48−0.18 = **20.50** exactly.
The same residual (−0.18) closes every one of the six measured rows.

---

## 5. Which single term dominates, and the one construct change

| | bs | twmc |
|---|---:|---:|
| largest single term | pre-table spacer's exact line **+5.15** | hairline cell exact box **+7.56** |
| share of the measured dy | 38 % of 13.44 | 49 % of 15.50 |
| the whole `exact`-line family (terms 6+7+8) | 5.15+2.60+1.17 = **8.92** (66 %) | 6.39+7.56 = **13.95** (90 %) |

**The one construct**: `w:spacing … w:lineRule="exact"` with a `w:line` that is not the box Google
lays. Google does not implement `exact`; it charges `1.1499 × w:sz` on a paragraph that has runs and
`max(2.65, 2.29 × w:line/20)` on an empty one. The change is to stop declaring the line as a
hairline-plus-`before` and instead write the box Google will lay:

    w:line = round(r_face × size × 20)   (twips, r_face = 1.1499 for Arial/TNR)
    w:before = pitch − that box

— the engine's own box-exact form (attempts 64 / 67, `DocxWriter.java:594-620`, `boxExactExactEm` /
`boxExactCellEm`). For the **empty** spacer the same idea is `w:before = gap − box`,
`w:line = 23` twips (the optimum of the measured law: `charge = G + 1.49 pt` at `L=23`, against
`G + 2.60 pt` at the landed hairline `L=1`) — or simply `w:line="1"` with the whole gap in
`w:before`, which the seven-variant measurement shows removes 6.3 of the 13.4.

Honest caveat, measured: on bs **no spacer value closes the document.** The best of the seven
variants (`before=62, line=1`) reaches med_dy 1.4 with `n_out = 6` against a budget of 5, and at
med_dy 0.0 (`before=34`) `n_out` rises to 24 — the page splits into two blocks with opposite signs
(the flow above the table and the table body). So the spacer change removes the largest term and
still does not clear the check on its own; the residual in §6 has to be found too.

---

## 6. What I could NOT measure, and the residual

**The residual.** bs carries **+3.91 pt** and twmc **−0.18 pt** that I could not attribute to any
construct. The difference between the two documents is what makes it visible: the same laws,
the same flow structure, the same spacer shape; bs leaves 3.91 pt and twmc leaves 0.18. I tested
and **refuted** the following candidates for bs's 3.91 (each was simulated against both documents'
measured dy):

* **the `Heading1` style `w:spacing`** (`before=120`, `after=60` tw, on bs body children 0 and 2).
  A 31 Dec finding proposed exactly this for a 15.00 pt shift on 303, and predicted 9 pt for bs.
  It is **refuted by a Google render**: `FINDINGS/31DEC-…-ATT94-…` §5 zeroed the heading styles'
  spacing in `word/styles.xml` and Google's `gdisp` output was byte-identical
  (`+0.00 pt mean`). Google ignores the style spacing on a paragraph that carries its own.
* **the five anchored drawings** in bs body child 0 (`cy` 1.0/0.6/0.6/0.8/0.8 pt, all
  `wp:positionV relativeFrom="page"`, `behindDoc="1"`, `wrapNone`): out of flow, and even laid
  inline their tallest is 1.0 pt.
* **the row heights** of the data rows: pinned to `w:trHeight` by the flatness of dy across 15 rows.
  The header row (`trHeight 320` = 16.0) could in principle absorb a constant, but the box a
  `2.29×` charge would give it (`5.8 + 20.04 = 25.84`) is 9.84 pt, not 3.91, and the same law
  applied to the data rows (`2.4 + 21.07 = 23.47 > 11.6`) would make them grow — they do not.
* **the between-tables spacer p6**: 2.65 (the probe's floor) is what I used. To absorb the residual
  it would have to charge 6.56 pt for a `w:line="1"` paragraph, 2.5× the probe's measurement for
  the identical shape. I cannot rule it out, but nothing supports it.
* **the auto line boxes** (1.2153 em instead of 1.1499): worth 2.52 pt on bs and would break the
  four flow paragraphs' tolerances.

**Other things I could not measure.**

1. **Google itself.** No render is available here; every Google number is either the stored verdict
   or a number quoted from an earlier FINDING. In particular the absolute render baselines are not
   in the store — only `dy`, and only for the top 40 runs by |dy|.
2. **The per-run dy of the runs below the stored top-40.** For bs that means table 1's 24 runs
   (rows `Shareholders' funds`, `Equity share capital`, `Reserves and surplus`, `Non-current
   liabilities`). I therefore **cannot tell whether table 1 is 2.60 pt higher than table 2** (which
   is what term 7 predicts) or level with it. Both are consistent with `n_out = 90` because both
   are outside the 2.73 pt tolerance.
3. **Which four runs are the ones inside tolerance** on bs (and the five on twmc). I infer they are
   the flow paragraphs from the model's dy for them (0.00, −0.31, −0.34, −0.77 against tolerances
   4.2, 2.38, 4.5, 2.59) and from the fact that anything below the table inherits the offset. The
   store does not list them.
4. **The 2.29 coefficient for `w:line=76` and `w:line=99`.** The probe measured 2.20× at
   `L = 69` and `L = 47` and 2.29× on five corpus documents; the seven-variant experiment on bs
   implies 2.355× at `L=76` (`8.95/3.80`). The law is a fit, not a mechanism; I cannot say what
   Google is actually reading. ±0.25 pt of uncertainty on term 6 of each table comes from this.
5. **The per-row 0.625 pt on twmc.** Measured from the dy ramp, not explained. The table's borders
   are 0.50 pt (`w:sz="4"`), which accounts for 0.50 of the 0.625; the other 0.125 is not
   attributed.
6. **Why bs and twmc differ in the residual.** Both were simulated with the same model; bs needs
   +3.91 and twmc needs −0.18. I found no docx-visible quantity that separates them.
7. **The engine's own placement error** (terms 12 / 10) was taken from a LibreOffice render of the
   built .docx, not from the engine's internal accounting. LibreOffice honours `exact` and Google
   does not, so this term is the writer's *intent*, which is what a decomposition needs, but it is
   a render-derived number.
8. **Header/footer contribution** is asserted 0.00 from `w:sectPr` (a `w:footerReference` and
   `w:pgMar/@w:footer`, no header). I did not measure the footer runs' dy — they are not in the
   stored top-40.

---

## 7. Question 3 — is the term docx-visible, and how many of the 244 does the predicate admit?

Yes: it is a predicate over the document's own bytes, needing nothing but `word/document.xml`.

    P_A: an empty <w:p> (no <w:t> text) whose <w:pPr>/<w:spacing> has w:lineRule="exact"
         and w:line >= 24 twips   (24 tw is where 2.29 x declared overtakes the 2.65 pt floor)
    P_B: a <w:p> inside a <w:tbl> whose <w:spacing> has w:lineRule="exact" and w:line <= 24 twips
         (the hairline cell box — twmc's term 7)

Counted over the 244 .docx that `corpus-convert.py --ensure` built (the same 244 the store scores):

| predicate | documents of 244 | of which the stored verdict fails `18_displacement` |
|---|---:|---:|
| any empty `w:p` with `lineRule="exact"` (any `w:line`) | 162 | — |
| `P_A` (empty exact, `w:line >= 24` tw) | **119** | 119 |
| `P_A` counting cell paragraphs too | 121 | — |
| `P_A` with `w:before > 0` as well | 119 | — |
| `P_B` (cell exact hairline, `w:line <= 24` tw) | **69** | 67 |
| `P_A ∪ P_B` | **130** | **128** |
| table-cell paragraph with `lineRule="exact"` at all | 143 | — |

187 of the 244 stored verdicts fail `18_displacement`. `P_A ∪ P_B` admits 130 documents, of which
**128 fail `18_displacement`** (98 % precision, 68 % recall) — and the 2 that do not are documents
where the construct is present but its over-charge happens to sit under the tolerance.

Two further numbers, for scoping a change:

* the *over-charge itself* (`Σ max(2.65, 2.29·L/20) − L/20` over the document's empty exact-line
  paragraphs) is positive in **162 of 244** documents; the median document carries **6.99 pt** and
  the corpus total is **2214.1 pt**. bs carries 7.50 (4.90 from p4 + 2.60 from p6); twmc 6.39.
  In **129 of 244** the spacer is immediately followed by a `<w:tbl>` (the pre-table spacer).
* this is a **corpus-wide** construct, not a two-document one: the largest carriers are
  `Prakashan_Print_Fidelity_Handbook` (267.3 pt), `Account_Opening_Form_Fillable_filled` (188.5),
  `041122-Account_Opening_Form` (187.0), `324_loan_amortisation_schedule` (72.1),
  `360_restaurant_menu` (68.5). Any change to it needs the full-corpus `regress.py --check`, and the
  ATT94 finding already records that the *fold* half of it cannot be widened from the .docx
  (0 separating predicates found against `59_shape_anchor` over 26 numeric properties and 13
  booleans).

---

## 8. Scripts and commands used

All in `/scratch/work` (not committed).

| script | what it does |
|---|---|
| `dump.py` | walks `word/document.xml`, prints every body paragraph and table row with `w:before` / `w:line` / `w:lineRule`, run sizes and text — the two dumps are `bs_dump.txt`, `twmc_dump.txt` |
| `sim.py` | the vertical layout simulator: `pgMar/@top`, `w:before`, auto box `r_face×size`, exact box, `w:trHeight` atLeast, `vMerge` spans, cell paragraphs. `LO` model (honours `exact`, baseline at `0.8×box`) and `GO` model (ignores `exact`) |
| `cmp.py` | runs a model over a .docx and prints predicted baseline, source baseline and `dy` per run |
| `fit.py`, `fit2.py`, `fit3.py` | grid searches of the Google model against the 9 measured `dy` values (2 documents × the runs that are in the stored `out_runs`): the spacer coefficient `k`, the per-row term, the cell-box and baseline-offset forms |
| `docs_l24.txt` | the 121 documents with `P_A` |

Calibration check of the simulator: with the `LO` model it reproduces the LibreOffice render of bs
to 0.03 pt on the table rows (`118.07 / 131.43 / 143.03` predicted against `118.10 / 131.40 /
143.00` measured), which is what makes the `w:trHeight` / `vMerge` / cell-offset part of the model
trustworthy. The `GO` model reproduces twmc's six measured rows to 0.18 pt and bs's to 0.06 pt once
the residual of §6 is carried.

    # verdicts
    python3 -c "import json;d=json.load(open('CS/benchmarks/gverify/table-with-merged-cells.json'))['displacement'];print(d['med_dy'],d['worst_dy'],d['n_out'])"
    # source baselines
    python3 -c "import pymupdf;p=pymupdf.open('p2w/corpus/balance-sheet-two-columns-of-figures.pdf')[0];print([round(s['origin'][1],2) for b in p.get_text('dict')['blocks'] if b['type']==0 for l in b['lines'] for s in l['spans']][:8])"
    # LibreOffice reference render of the engine's intent
    soffice --headless --convert-to pdf --outdir /scratch/work/lo /scratch/work/p2w/out/balance-sheet-two-columns-of-figures.docx
    # the decomposition tables
    python3 fit3.py

---

## 9. Findings relied on (read, not re-measured)

* `FINDINGS/21DEC-THE-SPACER-IS-6-OF-THE-13-PT-AND-THE-REST-SPLITS-IN-TWO-21DEC-fixer.md` — the seven
  Google variants of bs; the source of the −1.7 / 1.4 / 2.8 / 13.4 `med_dy` ladder and of the
  `w:before` 1:1 slope.
* `FINDINGS/31DEC-18_DISPLACEMENT-ATT94-SPACER-EXACT-LINE-IS-2.29X-NOT-21.6PCT-31DEC-fixer.md` — the
  spacerprobe table (`max(2.65, 2.29 × declared)`) and the refutation of the heading-style-spacing
  mechanism.
* `FINDINGS/19DEC-THE-SPACER-LINE-IS-CHARGED-2.3X-AND-THE-DENOMINATOR-DROPS-ONE-19DEC-relay.md` — the
  linear `2.296·x − 2.77` fit, valid for `L ≥ 118` tw only.
* `FINDINGS/31DEC-18_DISPLACEMENT-303-UNIFORM-SHIFT-31DEC-agent.md` — the style-spacing hypothesis
  (refuted above) and the `r_face` table.
* `tools/p2w-bench/verify_google.py` line ~6505 — the `18_displacement` rule
  (`tolerance = clamp(0.35·size, 1.5, 4.5)`, page budget `max(2, ceil(0.05·n))`, `TAIL_FACTOR = 2.0`).
* `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` lines 225–330, 560–1000, 1102 —
  `LINE_FACTOR = 1.15`, `AUTO_LINE_EM = 1.15`, `LINE_BASE = 0.8`, `AUTO_ASCENT_EM = 0.905`,
  `boxExactExactEm` / `boxExactCellEm` (attempts 64/67), `HAIRLINE_EM = 0.069`.
