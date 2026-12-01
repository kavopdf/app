# The rung ladder is real, the dither built on it is not, and the header's −75 tw is not a deficit

**Measured 01 Dec 2026, fixer run 18:59 IST. Engine `fa4930c879f58aa3` (tree `2d7332b40254490c`
plus `PATCHES/LADDER-DITHER-01DEC.patch`, built, converted, measured, then reverted — the patch is
in `PATCHES/` and is **not** applied). Every number below is a Google render: `upload` →
`GOOGLEDRIVE_CREATE_FILE` (as a Doc) → `GOOGLE_DRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` (pdf) →
`gverify.py --collect`. No LibreOffice number is used anywhere in this file.**

## 0. What this closes

The 17:55 run (`FINDINGS/18-LADDER-QUANTISATION-01DEC-fixer.md`) left two leads, and said the header
one was "worth more than the ladder fix". Both were built and measured on the same documents this
run. **Both make their documents worse.** The model in that file reproduces its own probe but does not
survive being applied to the engine, and the reason is a measurement it did not take: the base
document is already the best of the three configurations, so neither "defect" it identified is what
the document fails on.

## 1. The four configurations, all on the same six solo-`18_displacement` documents

`18_displacement` fails on all six and is their **only** failing check, so any of them going green is
+1 clean document. `before` is the committed result on the tree's engine. `after` is a Google render
of the engine's output.

| document | config | med_dy | worst_dy | check |
|:--|:--|--:|--:|:--|
| 72_bank_statement | before | −1.0 | 3.5 | 41/42 |
| 72_bank_statement | **ladder dither** | **−3.5** | **3.8** | 41/42 |
| 72_bank_statement | **header +75 tw** | **+2.0** | **4.3** | 41/42 |
| 71_invoice_space_aligned | before | 2.9 | 26.3 | 41/42 |
| 71_invoice_space_aligned | ladder dither | 2.9 | 26.3 | 41/42 |
| 74_balance_sheet_indented | before | 1.5 | 4.6 | 41/42 |
| 74_balance_sheet_indented | ladder dither | **0.6** | **3.6** | 41/42 |
| 74_balance_sheet_indented | **header +75 tw** | **5.2** | **8.4** | 41/42 |
| price-list-2col-dense-right | before | 5.8 | 8.8 | 41/42 |
| price-list-2col-dense-right | ladder dither | **5.2** | **7.3** | 41/42 |
| bus-timetable-station-left-times-right | before | 4.2 | 5.9 | 41/42 |
| bus-timetable-station-left-times-right | ladder dither (declaration unchanged) | 4.2 | 5.9 | 41/42 |
| 403_crossword_puzzle | before | −7.7 | 10.6 | 41/42 |
| 403_crossword_puzzle | ladder dither (declaration unchanged) | −7.7 | 10.6 | 41/42 |

**No document became clean. One got worse. So the change cannot land** — non-negotiable 3 — and the
question "if this works, which documents become CLEAN?" had no answer before the build either.

## 2. The ladder law survives; the dither built on it does not

The 17:55 law is not in question and this run did not re-test it: Google lays a row at the nearest
multiple of 15 twips to its `w:trHeight`. What does not survive is the step from that law to
"alternate the rungs and the error cancels".

The engine's own declaration is quantised to rungs **and the cell's `before` is computed from the
declared height** (`DocxWriter.java:6901-7013`), so shortening a row's declaration moves the text
inside that row up by the same amount. On 72 the patched engine wrote `345,330,345,345,330,…` where
the tree writes `340,340,…`: a cycle whose mean is exactly the pitch (probe F's own cycle), and the
page came back **2.5 pt higher in the median**, not centred. The two configurations that moved in the
right direction (74, price-list) moved by 0.9 pt and 1.5 pt in `worst_dy` and neither reached
tolerance.

Two of the six documents (`bus-timetable`, `403_crossword`) did not change their declaration at all,
because their pitch (328 tw) leaves no room under the text — `rowLineTw` equals the pitch on a
one-line row. They are the control: their Google result is **identical to the tenth of a point**,
which says the measurement pipeline is stable and the other four differences are real.

## 3. The header's −75 twip deficit is not a deficit — correcting it makes the document worse

`18-LADDER-QUANTISATION` §4 measured that 72's header row is declared 360 tw and laid 14.25 pt, and
probe D showed `trHeight` 360 → 435 lays it 18.00 pt. The inference was that 3.75 pt is missing and
should be given back. **It is not.** On both documents that have a declared header row, adding the 75
twips to the first row's `w:trHeight` alone — a byte-level edit of the engine's own output, nothing
else changed — moves every line below the header **down** by 3.75 pt and makes the displacement
worse:

* 72: med −1.0 → **+2.0**, worst 3.5 → **4.3**
* 74: med 1.5 → **+5.2**, worst 4.6 → **8.4**

The direction is the proof. If the rows sat too high by 3.75 pt, adding it back would centre them.
They do not: 72's rows were already 1.0 pt **high**, and 74's already 1.5 pt **low**, so one constant
cannot be the answer for both, and on 72 the constant overshoots in the wrong sense.

The source's own header pitch is the number that was never read: on 72 the source lays its header row
at **17.91 pt**, not 18.00 (measured from the text tops of the header line and the first data line,
160.43 → 178.34). The declaration of 18.00 is not 3.75 pt short of the page — Google's 14.25 is short
of the page by ~3.66 pt and of its own declaration by 3.75, and both readings are consistent with
"the first row of a table is laid short", which is a **renderer** property and therefore a finding,
not a fix.

## 2b. Second form: the declaration alone, placement untouched — same answer

The first form changed `rowHeightTw`, which the cell placement and the flow charge also read, so
"the placement followed the declaration" was the obvious explanation for the 2.5 pt shift. It was
built and measured on its own engine (`9b513c173d621e60`, `PATCHES/LADDER-DITHER-DECL-ONLY-01DEC.patch`):
the rung is written to `w:trHeight` and `rowHeightTw` is left exactly as the tree computes it.

| document | before | declaration-only | full patch (for comparison) |
|:--|--:|--:|--:|
| 72_bank_statement | med −1.0, worst 3.5 | **med −3.5, worst 4.3** | med −3.5, worst 3.8 |
| 74_balance_sheet_indented | med 1.5, worst 4.6 | **med 0.8, worst 3.9** | med 0.6, worst 3.6 |

**72 moves by the same −2.5 pt in both forms.** So the shift is not the cell placement following the
declaration, and it is not the flow charge either — it is produced by the declaration alone, on a
document whose row pitch (17.00 pt) is not on the rung. The measured cycle the engine wrote was
`345,330,345,345,330,…` — eleven rungs of 17.25 and six of 16.50 over seventeen rows, a mean of
16.985 pt against the page's 17.00 — which is 0.25 pt over the whole table, not 2.5. **The render
moves five times more than the declarations say it should, and that gap is the thing to measure next.**

## 3b. The accumulation on 72 is real, and that is what makes the refutation sharp

`dy.py` on 72's committed Google export against the source, per matched run (80 runs, 1 page):

    page 0: n=80 n_out=27 min=+0.12 p25=+0.86 med=+2.11 p75=+3.36 max=+4.36 span=4.24
    FIT dy = +3.26 + 0.00952*y   rms_resid=0.60 pt
    top-of-page dy +0.12   bottom-of-page dy +4.19
    worst run  dy=+4.36 tol=3.01 y=29.39 sz=8.60 '30-06-2025' / 'Closing balance' / '10,53,042.55'

So the class's premise holds: the error on 72 is a **slope**, not an offset — 0.00952 pt of dy per pt
down the page, 4.07 pt from the first line to the last, against a tolerance of 3.0. Seventeen rows of
+0.25 pt is 4.25 pt, which is the ladder law's own arithmetic, and the fit's residual is 0.60 pt.

**The law is right and the lever is in the wrong place.** The byte-level probe (17:55, only
`w:trHeight` edited) moved the render; the same numbers written by the engine did not, and moved it
the wrong way. The difference between the two is everything else the engine writes around the
`w:trHeight` — `w:before`, `w:line`, and the `deficitTw` redistribution at `DocxWriter.java:7010-7013`
that moves a cell's text when the declared row leaves room. **The next run's first job on this class is
to diff probe F's `.docx` against the engine's own output field by field, not to re-derive the law.**

## 4. What the next run should take from this

* **Do not build either of these again.** Both patches are in `PATCHES/` and both are refuted:
  `LADDER-DITHER-01DEC.patch` (declaration + placement) and `LADDER-DITHER-DECL-ONLY-01DEC.patch`
  (declaration only). The header constant is refuted in §3 and has no patch.
* **Probe F's 42/42 does not reproduce.** That configuration was the header at 435 **and** the dither
  together. Each half on its own is worse than the base on 72 (3.8 and 4.3 against 3.5). A result
  that only appears when two changes are made together, on one document, is not a law; the next run
  should re-measure probe F's exact bytes before it cites them again.
* **The population question is unanswered and cheap.** All six of these documents fail `18_displacement`
  and nothing else, and the base render is within 3.5 pt of the source on four of them. The next
  measurement worth making is `dy.py` on 72's base export — per-run dy, to see whether the 3.5 pt is
  one run, one page, or a slope. Three of the four hypotheses this class has carried (cap, row pitch,
  header) are now measured and dead; the per-run profile is the one nobody has looked at.
* **The `-75 tw` is a renderer property.** If it is ever exploited it must be by *predicting* what
  Google does and writing the declaration that produces the page's pitch — not by "correcting a
  deficit". On 72 the page's pitch is 17.00 and the header's is 17.91; those are different numbers,
  and neither is on the rung.

## 5. Method note — what the loop cost

Six Google renders in this run, each `upload` → create Doc → export, about 40 s end to end, and the
whole 214-document conversion back to the reverted engine is 2.1 min at 4 workers
(`corpus-convert.py --ensure`). The commit gate's expensive leg is `score-slice.py`: **measured this
run at 36 documents per 200 s slice, so 213 documents is six slices ≈ 20 minutes, not the 43 the
brief quotes.** That is the number a future run should plan against — it is what makes a built and
measured engine change landable inside one slot at all.

Every probe Doc this run created is listed by id below and was left alone; nothing else in Drive was
touched, and no file, row, branch or release asset was deleted.

    1I_LTXitAjE8Jm8cmk61ZJgciUUUg4MCGMV0P3cmOTLQ   ladder-01dec-72_bank_statement
    1DvhAigwviaOKgPtlWe0G-_25wOvxmTi8EHXnTi8qEIs   ladder-01dec-71_invoice_space_aligned
    1S2v-yM1oMWSyBe-iicFGXCwaMNQALAB_5_D9CriF7lA   ladder-01dec-74_balance_sheet_indented
    1Sg98nn9thdBjyxxS626JnoMq7M9lErNXRyqoZILv76U   ladder-01dec-price-list-2col-dense
    1zYBo58qWiGFhb5DGQWU3hiJeX2bZ8cqiuy-s8dMIfAg   hdr75-01dec-72_bank_statement
    1o9ZmpAilCGxlm60sqQbipV55gVz1fUU5EHC1k1i8Zx4   hdr75-01dec-74_balance_sheet_indented
    1oM9x9Oc5kOkdVOk87VgLFwDiOEKzHWTcOEc_88F3p2A   decl-01dec-72_bank_statement
    14S1JwvH0vRkQqtzMHkHs943mc_y5TnsNKg-GWTHFzik   decl-01dec-74_balance_sheet_indented
