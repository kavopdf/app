# Does a right-aligned tab stop move a body line's drawn right edge in Google Docs?

**Measured 4 Dec 2026, live Google round trips only** (`local .docx` → public branch `probe-tab` →
`GOOGLEDRIVE_UPLOAD_FROM_URL` → `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` → PDF → PyMuPDF), via
`tools/p2w-bench/probe-docx.sh` on `kavopdf/app` @ main head, `bash tools/p2w-bench/pod-prep.sh` warm.

## Verdict, in one paragraph

**No.** A `w:tabs` right tab stop (`w:val="right"`) does **not** move the drawn right edge in Google
Docs, at any position tested (538.63, 540.60, 595.30 pt — 10773, 10812, 11906 twips). The tab character
is converted to a **zero-width space (U+200B) that still advances like a space** — 3.06 pt at 11 pt,
2.78 pt at 10 pt Arial — so the line ends 0.57 pt (or 0.30 pt) further right than the baseline and
nowhere near the stop. A working right tab on the widest line of `313_power_of_attorney` would have had
to advance **260.06 pt**; it advanced **3.06 pt** (1.2 % of the required amount). The edge is identical
to two decimal places across tab positions 538.63 / 540.60 / 595.30 pt and identical whether
`w:jc` is absent or `left`, i.e. **the stop's position is inert**. No line broke (line count and
per-line text unchanged on all three documents). The cost is one check: `18_displacement` regresses
on 313 and 321 because the appended run is set at the document default 11 pt and raises line height.

## Table 1 — widest body line, per document and variant

`Widest body line` = max x1 over the body column (left-edge cluster at x0 ≈ 56.7 pt) of the exported
PDF. `Δ` is against that document's engine baseline (variant A). Source edge is the source PDF's own
widest body line.

| document | variant | what changed | widest body x1 (pt) | Δ vs A (pt) | vs source edge (pt) | verify_google |
|:--|:--|:--|--:|--:|--:|:--|
| `313_power_of_attorney` | source PDF | — | **538.63** | — | — | — |
| `313` | **A** baseline (engine, unchanged) | nothing | **480.14** | — | −58.49 | **41/42** fail `60` |
| `313` | **B** | right tab `w:pos=11906` (595.30 pt) + `<w:tab/>` | **480.71** | **+0.57** | −57.92 | 40/42 fail `60`,`18` |
| `313` | **C** | right tab `w:pos=10812` (540.60 pt) + `w:ind w:right=1094` + `<w:tab/>` | **480.71** | **+0.57** | −57.92 | 40/42 fail `60`,`18` |
| `313` | **D** | as B, plus `w:jc="left"` | **480.71** | **+0.57** | −57.92 | 40/42 fail `60`,`18` |
| `313` | **E** (extra) | right tab `w:pos=10773` (538.63 pt, the source's drawn edge) + `<w:tab/>` | **480.71** | **+0.57** | −57.92 | 40/42 fail `60`,`18` |
| `313` | **F** (control) | as E, but the tab run is `w:sz=20` (10 pt) | **480.44** | **+0.30** | −58.19 | 39/42 fail `60`,`17`,`43` |
| `313` | committed probe docx | `PROBE-03DEC/313_power_of_attorney.docx`, unchanged | **544.77** | — | +6.14 | 41/42 fail `53` |
| `321_auditors_report` | source PDF | — | **538.61** | — | — | — |
| `321` | **A** baseline (engine) | nothing | **473.00** | — | −65.61 | **41/42** fail `60` |
| `321` | **B** | right tab 595.30 pt + `<w:tab/>` | **473.58** | **+0.58** | −65.03 | 40/42 fail `60`,`18` |
| `321` | **E** | right tab 538.61 pt + `<w:tab/>` | **473.58** | **+0.58** | −65.03 | 40/42 fail `60`,`18` |
| `321` | committed probe docx | `PROBE-03DEC/321_auditors_report.docx` | **538.68** | — | +0.07 | 41/42 fail `53` |
| `370_offer_letter` | source PDF | — | **538.62** | — | — | — |
| `370` | **A** baseline (engine) | nothing | **462.37** | — | −76.25 | **46/47** fail `60` |
| `370` | **B** | right tab 595.30 pt + `<w:tab/>` | **462.94** | **+0.57** | −75.68 | 46/47 fail `60` |
| `370` | **E** | right tab 538.62 pt + `<w:tab/>` | **462.94** | **+0.57** | −75.68 | 46/47 fail `60` |
| `370` | committed probe docx | `PROBE-03DEC/370_offer_letter.docx` | **533.88** | — | −4.74 | 46/47 fail `53` |

**Read across rows B/C/D/E of 313:** four different tab-stop declarations (595.30, 540.60, 538.63 pt,
with and without `w:jc="left"` and with and without `w:ind w:right=1094`) produce **the same number,
480.71, to the hundredth of a point**. The stop's position does not enter the layout at all. `C` also
re-confirms the earlier result that `w:ind w:right` is ignored: adding `w:right=1094` changed nothing.

## Table 2 — what the tab character actually did

Every `<w:tab/>` appears in the exported PDF as a `U+200B` span, exactly one per tab, immediately after
the line's text and **before** any stop:

| render | ZWSP spans | advance of each (pt) | gap from the preceding span (pt) | required advance to reach the stop (pt) |
|:--|--:|--:|--:|--:|
| `313E` (stop 538.63) | 29 / 29 tabs | 3.06 (all 29) | 0.00 (all 29) | 260.06 on line 8 (`NOW THIS DEED WITNESSETH AS FOLLOWS:` 278.57 → 538.63) |
| `321E` (stop 538.61) | 33 / 33 tabs | 3.06 (all 33) | 0.00 | — |
| `370E` (stop 538.62) | 20 / 20 tabs | 3.06 (19), 3.34 (1) | 0.00 | — |
| `313F` (stop 538.63, tab run 10 pt) | 29 / 29 tabs | 2.78 (all 29) | 0.00 | — |

3.06 pt is one Arial space at 11 pt, 2.78 pt is one Arial space at 10 pt. So the tab is **not** zero
width and **not** a stop jump: Google replaces the tab with a space-advancing zero-width character.
No line broke and no word wrapped: line counts are 30 / 34 / 37 on 313 / 321 / 370 in every variant,
identical to the baselines, and every line's text is unchanged apart from the appended `U+200B`.

## Table 3 — per-line right edges, `313_power_of_attorney` (all 30 lines)

Column A = engine baseline, B = right tab at 595.30 pt, E = right tab at 538.63 pt.

| # | line (first 60 ch) | A x1 | B x1 | E x1 | ΔE−A |
|--:|:--|--:|--:|--:|--:|
| 1 | POWER OF ATTORNEY | 373.12 | 373.12 | 373.12 | +0.00 |
| 2 | THIS POWER OF ATTORNEY is executed at Bengaluru on this 18th | 467.47 | 468.04 | 468.04 | +0.57 |
| 3 | ANANYA RAO, daughter of S. Rao, residing at Flat 402, Palm M | 478.79 | 479.36 | 479.36 | +0.57 |
| 4 | 560066 (hereinafter called the “Principal”) in favour of RAM | 477.67 | 478.24 | 478.24 | +0.57 |
| 5 | residing at 12/3, 4th Cross, Kadugodi, Bengaluru 560067 (her | 463.46 | 464.03 | 464.03 | +0.57 |
| 6 | WHEREAS the Principal is the absolute owner of the immovable | 465.65 | 466.22 | 466.22 | +0.57 |
| 7 | and 142/3 situated at Chakan, Pune, more particularly descri | 466.81 | 467.38 | 467.38 | +0.57 |
| 8 | NOW THIS DEED WITNESSETH AS FOLLOWS: | 281.06 | 281.63 | 281.63 | +0.57 |
| 9 | 1. The Attorney shall have the power to manage, maintain, le | 470.12 | 470.69 | 470.69 | +0.57 |
| 10 | represent the Principal before all statutory authorities in  | 429.91 | 430.48 | 430.48 | +0.57 |
| 11 | **2. The Attorney shall have the power to execute and registe** | **480.14** | **480.71** | **480.71** | +0.57 |
| 12 | agreement or renewal thereof, subject to a minimum rent of R | 431.75 | 432.33 | 432.33 | +0.57 |
| 13 | 3. The Attorney shall not have the power to sell, mortgage,  | 466.21 | 466.78 | 466.78 | +0.57 |
| 14 | property, and any such act shall be void. | 237.67 | 238.24 | 238.24 | +0.57 |
| 15 | 4. This Power of Attorney shall remain in force until revoke | 439.51 | 440.08 | 440.08 | +0.57 |
| 16 | SCHEDULE | 114.47 | 115.04 | 115.04 | +0.57 |
| 17 | All that piece and parcel of land bearing survey no. 142/2 a | 444.60 | 445.17 | 445.17 | +0.57 |
| 18 | hectares, situated at Chakan, Taluka Khed, District Pune, to | 440.67 | 441.24 | 441.24 | +0.57 |
| 19 | structures standing thereon. | 183.40 | 183.97 | 183.97 | +0.57 |
| 20 | IN WITNESS WHEREOF the Principal has set her hand on the day | 446.73 | 447.30 | 447.30 | +0.57 |
| 21 | written. | 91.70 | 92.28 | 92.28 | +0.57 |
| 22 | PRINCIPAL | 111.52 | 112.09 | 112.09 | +0.57 |
| 23 | __________________________ | 204.03 | 204.60 | 204.60 | +0.57 |
| 24 | ANANYA RAO | 124.29 | 124.86 | 124.86 | +0.57 |
| 25 | WITNESSES | 118.36 | 118.93 | 118.93 | +0.57 |
| 26 | 1. __________________________ | 215.14 | 215.72 | 215.72 | +0.57 |
| 27 | 2. __________________________ | 215.14 | 215.72 | 215.72 | +0.57 |
| 28 | Before me: | 108.38 | 108.95 | 108.95 | +0.57 |
| 29 | __________________________ | 204.03 | 204.60 | 204.60 | +0.57 |
| 30 | Notary Public, Bengaluru | 170.06 | 170.63 | 170.63 | +0.57 |

The `+0.57` is uniform on every body line and independent of the stop's position — it is the width
difference between the baseline's trailing `Calibri` 11 pt space (2.49 pt) and the variant's trailing
`ArialMT` 11 pt blank (3.06 pt), i.e. an artefact of the appended run's default size, not the tab.
Variant F proves it: with the tab run set to the body's own 10 pt, the same lines move **+0.30 pt**
(the 10 pt space advance minus the 10 pt Calibri space) and still land nowhere near the stop.

## Two things the run found that were not asked for

1. **The committed `PROBE-03DEC/313_power_of_attorney.docx` does not reproduce 477.66 pt.** It renders
   at **544.77 pt** and **passes** check `60` (41/42, sole failure `53_embedded_faces`). It is a
   `Libre Baskerville` document, not the engine's `DejaVuSerif` one. The 477.66 pt baseline is
   reproduced by the **engine build** (`ConvertOne` from main head today): its line 4,
   `560066 (hereinafter called the “Principal”) …`, lands at **477.67 pt** — 0.01 pt off the recorded
   number — and check `60` fails. The widest body line in today's build is line 11 at 480.14, so
   "477.66" is a per-line figure, not today's maximum. Same story on 321 (committed probe 538.68 vs
   engine 473.00) and 370 (533.88 vs 462.37). All three committed probe docx pass check 60.
2. **`w:ind w:right` is inert too** (re-confirmed, not re-derived): variant C carries
   `w:ind w:right=1094` (54.7 pt, boundary 540.60 pt) and renders to the identical 480.71 pt as the
   variants without it.

## Exact commands

```bash
# setup
cd /scratch/work && git clone https://github.com/kavopdf/app CS
cd /scratch/work/CS && git config user.email "320240581+Onyx-Node@users.noreply.github.com" \
  && git config user.name "Onyx-Node" && bash tools/p2w-bench/pod-prep.sh

# engine baselines (the defect docx): ConvertOne writes <name>.docx into the out dir
cd /scratch/work/CS/tools/engine-verify && \
  /scratch/work/.p2w-jdk/jdk/bin/java -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
  ConvertOne /scratch/work/p2w/corpus/313_power_of_attorney.pdf /scratch/work/tabprobe/engine

# variants A-F (python-docx; one change each) - /scratch/work/tabprobe/variants.py
python3 /scratch/work/tabprobe/variants.py engine/313_power_of_attorney.docx var313 313_power_of_attorney 538.63

# every Google number (one probe per variant)
bash tools/p2w-bench/probe-docx.sh 313_power_of_attorney \
     --docx /scratch/work/tabprobe/var313/B.docx --branch probe-tab \
     --json /scratch/work/tabprobe/json/313B.json

# the measurement (max x1 per text line, then max over the body column)
python3 /scratch/work/tabprobe/rightedge.py renders/313A.pdf
python3 /scratch/work/tabprobe/summ.py renders/313A.pdf renders/313B.pdf ... 
```

Scripts kept in `/scratch/work/tabprobe/`: `variants.py` (builder), `runprobe.sh` (probe + file the
render), `rightedge.py` (per-line x1 dump), `summ.py` (body-column widest line), `renders/` (the 15
exported Google PDFs), `json/` (the 15 `verify_google.py` records).

Nothing was deleted: branch `probe-tab` was created from main and added to, 15 Google Docs were kept in
the verify subfolder, no Drive file and no repo file was removed, no secret written, `app/` untouched.
