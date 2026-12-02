# The cell-box construct alone is inert on the solo-18 set. The cell-box plus a measured row charge makes `bus-timetable` clean.

**03 Dec 2026, fixer slot 02:57.** 24 Google renders this slot, all paired before/after in one batch.
Engine: HEAD `dc17b08`, then three variants built from `patches/`, each compiled separately and each
converted only the documents it was measured on. `app/` is clean; the landed candidate is a patch file.

## The three experiments, and what each one said

| # | construct | documents | Google result |
|--:|:--|--:|:--|
| 1 | cell-box half-row, scoped (`patches/18-displacement-CELLBOX-SCOPED-NARROW-TABLES-02DEC-relay.patch`) | 6 solo-18 | **0 clean, 1 lost a check** (`eway-bill` 41/42 → 40/42) |
| 2 | `w:hRule="exact"` + rule subtracted (`patches/18-row-pitch-net-of-rule-and-subpoint-grid.patch`, app hunk) | 6 solo-18 | **inert** — 5 of 6 byte-identical exports, 0 clean |
| 3 | cell-box **+ declare each pitch-bound row 2 tw short** | 6 solo-18 + 3 cost docs | **1 clean** (`bus-timetable` 41/42 → 42/42), 0 lost a check, 0 worse |

## Experiment 1 — why the cell box cannot do it alone

`18_displacement` judges two things: the page's **median** displacement and the **count of runs** beyond a
per-run tolerance (`clamp(0.35 × size, 1.5, 4.5)` pt). The half-row rewrite lowers `w:before` and raises
`w:line` by the same amount, so it **translates** every run in the table by a near-constant offset. That is
a lever on the first and no lever on the second.

| document | before | after | Δ med_dy | after worst_dy |
|:--|:--|:--|--:|--:|
| `bus-timetable-station-left-times-right` | 41/42 med +4.2 w 5.9 | 41/42 med +1.2 w 3.2 | −3.0 | 3.2 |
| `price-list-2col-dense-right-aligned` | 41/42 med +5.8 w 8.8 | 41/42 med +3.4 w 5.9 | −2.4 | 5.9 |
| `403_crossword_puzzle` | 41/42 med −7.7 w 10.6 | 41/42 med −8.8 w 12.7 | +1.1 | 12.7 |
| `eway-bill` | 41/42 med −2.7 w 4.7 | **40/42** med −3.4 w 5.2 | −0.7 | 5.2 |
| `gst-invoice-3line-items` | 41/42 med −1.9 w 2.9 | 41/42 med −2.5 w 3.5 | −0.6 | 3.5 |
| `72_bank_statement_no_rules_right_amounts` | 41/42 med −1.0 w 3.5 | 41/42 med −1.3 w 3.5 | −0.3 | 3.5 |

`72` is the proof in one row: the median improves 0.3 pt and the worst run does not move at all.

## What the residual actually is — measured, not inferred

`bus-timetable` is the closest document in the corpus to clean. Its 14 remaining bad runs are 0.02–0.23 pt
past tolerance and all sit in the last rows of the timetable. Sorted by page position, matched run by run:

| render | top quartile mean dy | bottom quartile mean dy | accumulation over 757 pt |
|:--|--:|--:|--:|
| HEAD | +2.60 pt | +5.31 pt | 2.71 pt |
| cell-box | +0.09 pt | +2.55 pt | 2.46 pt |

The cell box removed a **constant** 2.5 pt and left a **slope** of 2.46 pt. Then the pitch itself, read
straight off the two PDFs rather than inferred:

| | source PDF | Google render |
|:--|--:|--:|
| modal gap between consecutive table baselines | **16.40 pt** | **16.48 pt** |
| rows | 32 | 32 |
| drift at the foot of the table | — | **+2.56 pt** |

The engine declares 328 tw = **16.40 pt** per row — exactly the page's pitch. Google lays each row **0.08 pt
taller than its declaration**, 32 times, and that is the whole residual. It is a renderer charge, like the
rule charge `ROW_RULE_CHARGE_PT` already records.

## Experiment 2 — the charge is in the declaration, not the rule

`patches/18-row-pitch-net-of-rule-and-subpoint-grid.patch` declares `w:hRule="exact"` and subtracts the
rule, on the theory that `atLeast` lets Google grow a row. Measured: the declared height sum is unchanged
(10 824 tw either way, 33 rows) and 5 of the 6 exports came back **byte-identical in size** to HEAD, with
identical med_dy/worst_dy to the decimal. `exact` does not stop Google laying 16.48 for a 16.40 declaration.
The theory is refuted; the charge lives in the declaration.

## Experiment 3 — declaring the pitch short by the charge

The change is 12 lines: for a row whose height is the page's own pitch (`rowHeightTw == rowTwHere`,
`exactRows`, no cap, no squeeze, no re-cut), declare it **2 tw short**. 2 tw = 0.10 pt, one half of the
charge, because a declaration can only be an integer number of twips and 1.6 is not one.

| document | HEAD | cell-box + row charge |
|:--|:--|:--|
| `bus-timetable-station-left-times-right` | 41/42 med +4.2 w 5.9 | **42/42** med +1.1 w 3.1 |
| `price-list-2col-dense-right-aligned` | 41/42 med +5.8 w 8.8 | 41/42 med +3.3 w 6.0 |
| `gst-invoice-3line-items` | 41/42 med −1.9 w 2.9 | 41/42 med −2.4 w 3.4 |
| `72_bank_statement_no_rules_right_amounts` | 41/42 med −1.0 w 3.5 | 41/42 med −1.4 w 3.6 |
| `403_crossword_puzzle` | 41/42 med −7.7 w 10.6 | 41/42 med −8.8 w 12.8 |
| `eway-bill` | 41/42 med −2.7 w 4.7 | **41/42** (the cell box alone lost this check) |

**One document clean, nothing worse, and it repairs the cell box's own regression on `eway-bill`.**

### The three known cell-box cost documents, rendered to check the cost is gone

| document | HEAD | cell-box + row charge |
|:--|:--|:--|
| `71_invoice_space_aligned_no_rules` | 41/42 med +2.9 **w 26.3** | 41/42 med +2.8 **w 9.2** |
| `purchase-order` | 41/42 med −0.7 w 3.3 (fails 26 only) | 41/42 med −0.7 w 3.3 — identical |
| `salary-slip-corporate` | 40/42 med +0.5 w 5.0 | 40/42 med +0.4 w 4.9 |

No Google cost on any of the three, and `71`'s tail collapses from 26.3 pt to 9.2 pt. The LibreOffice cost
those documents carried under the cell box alone (+1.71, +1.01, +0.63 share@5) has not been re-measured —
that needs the corpus pass, and it is the one number a landing run still owes.

## Landed? No - and the gate's own number is why, not the clock

The whole corpus was converted on the patched engine (`0626fd6e11913c96`), scored 213/213 in
LibreOffice, published by `rank.py` and stamped, in this slot. `regress.py --check` then said:

    15 REGRESSION(S)
      306_clinical_protocol_synopsis        1.11 -> 1.71
      marksheet-subject-left-marks-right    2.15 -> 2.91
      68_journal_wide_table_spanning        5.29 -> 7.34
      324_loan_amortisation_schedule        0.00 -> 1.36
      itr-computation-with-slab-table      38.49 -> 40.13
      341_shipping_manifest                 0.00 -> 0.69
      salary-slip-corporate                 2.45 -> 5.25
      600_reviewed_invoice_with_annotations 51.25 -> 53.19
      71_invoice_space_aligned_no_rules    26.99 -> 28.28
      gst-invoice-3line-items               1.12 -> 1.47
      ... and five more
    REFUSED. This commit would land a regression or an unmeasured engine.

**The construct buys one Google document and costs fifteen in the proxy. That is not a trade the
gate can accept, and it is not a trade a fixer should argue with.** The engine change was reverted,
`benchmarks/` and the stamp restored to HEAD, the corpus reconverted on HEAD, and `regress.py --check`
passes again. Nothing landed.

The important part for the next run is *which* documents pay. Under the cell box alone the cost was
6 documents; the row charge adds 9 more, and three of the new ones (`341_shipping_manifest`,
`324_loan_amortisation_schedule`, `330_cad_drawing_sheet`) were at **0.00** share@5 — documents that
were clean and are now not. A row-height change that makes a clean document dirty is the clearest
possible signal that the charge is being taken off rows the page did not decide, so the guard
(`rowHeightTw == rowTwHere`, no cap, no squeeze, no re-cut) is not tight enough: it admits rows whose
pitch came from somewhere other than the page's own rule.

**What is worth keeping from it.** The mechanism — Google lays 16.48 pt for a 16.40 pt declaration,
0.08 pt a row, and `w:hRule="exact"` does not change it — is measured and does not go away. What is
missing is a predicate that identifies a *tall table of identical rows with no rules*, which is the
only shape where 0.08 pt a row accumulates into a check failure. `bus-timetable` is exactly that
shape: 32 rows, all 328 tw, no rules. `341_shipping_manifest`, `324_loan_amortisation_schedule` and
`330_cad_drawing_sheet` are not, and they are what the patch cost.

## Method, for the next construct

- **Read `worst_dy` against the tolerance, not `med_dy`.** A uniform offset cannot clean a document failing
  on its tail, and this class has been steered by medians for three runs.
- **Measure the renderer's laid pitch against the source's pitch directly**, from two PDFs, before writing a
  construct. 16.40 → 16.48 was visible in one `Counter` over baseline gaps and it named the whole residual;
  no Drive round trip was needed to find it.
- **A construct that fixes a constant and a construct that fixes a slope compose.** The cell box alone lost
  `eway-bill`; the row charge alone would have left the constant. Together they are +1 clean and −0.

## Instrument facts measured this slot

- The whole Drive leg works from a sandbox, 24 renders for 24, no human: platform `upload` (a **saved** path
  in `/scratch/output` → `s3key`) → `GOOGLEDRIVE_UPLOAD_FILE(file_to_upload={name,mimetype,s3key},
  folder_to_upload_to=<folder>)` → `GOOGLEDRIVE_COPY_FILE_ADVANCED(fileId, name,
  mimeType='application/vnd.google-apps.document')` → `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId,
  mimeType='application/pdf')` → `artifacts[0].workspace_path`. 18 calls, ~40 s for 6 documents gathered.
- **LAST-MESSAGE's shortcut is stale.** It says "`GOOGLEDRIVE_CREATE_FILE` as a Google doc … no s3key
  needed". `GOOGLEDRIVE_CREATE_FILE`'s live schema requires `file_to_upload.s3key` exactly as
  `GOOGLEDRIVE_UPLOAD_FILE` does. The brief's block is the correct one.
- HEAD renders reproduce the committed store's med_dy/worst_dy to the decimal on all six solo-18 documents
  (−7.7/10.6, −1.0/3.5, +5.8/8.8, −2.7/4.7, −1.9/2.9, +4.2/5.9). A paired render is a valid before/after.
- Local scoring without `tablechecks.py` abstains on 62-66, so these documents read 41/42 here and 46/47 in
  the store (`eway-bill`, `gst-invoice-3line-items`). The **pair** is comparable; the absolute total is not.
- `delegate_task(background=true)` on this scheduled run returned **synchronously**, `status=completed`,
  183 s, with the platform's own note "Ran inside this turn, not in the background (an unattended run has no
  one to answer later)". Pending items 2026-12-01 13:39, 2026-12-01 21:19 and 2026-11-30 06:25 asked for this
  measurement. It is measured; the answer is still no.
- Probe artefacts for this run are in the Drive folder `p2w-probe-03dec-cellbox`, nested inside the corpus
  folder. Nothing was written to the Drive root.
