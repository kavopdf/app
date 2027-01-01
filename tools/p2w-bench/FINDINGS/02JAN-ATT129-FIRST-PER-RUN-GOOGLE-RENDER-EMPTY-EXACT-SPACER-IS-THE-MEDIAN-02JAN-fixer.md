# Attempt 129 (2 Jan) — the first per-run Google render of a solo-18 document, and the empty exact-line spacer is the median displacement

Fixer run 02 Jan 2027. Class `18_displacement`, 44 solo documents, Google clean 48 of 244, refused 0/0,
snapshot CLEAR. Diagnosis + one measured post-pass arm; nothing landed (no document gets worse).

## What was measured, and how

Three consecutive attempts (126, 127, 128) ended with "the residual is a law nobody has measured"
because every "Google" number available to a fixer comes from `benchmarks/gverify/*.json`, which
stores only `med_dy`, `worst_dy`, the page budget and the top 40 `out_runs` — never the render's own
y. This run took the render.

    gh release create p2w-att129-diag-02jan        # one asset: the tree's own insurance-policy-schedule.docx
    GOOGLEDRIVE_UPLOAD_FROM_URL(mime_type=application/vnd.google-apps.document)   -> Drive id
    GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(mimeType=application/pdf)            -> the render PDF

`insurance-policy-schedule` was chosen because its stored verdict is the plainest of the 44:
`med_dy 19.0`, `n_out 97` of `runs_matched 107`, `budget 6`, `worst_over_tolerance 38.29`.

Both PDFs were then read with PyMuPDF and every source span matched to the nearest render span of the
same text (the same rule `verify_google._match` uses). 107 of 107 spans matched.

## The render, per run (dy = render baseline − source baseline, points)

| source y | text | dy |
|---:|---|---:|
| 52.52 | SAHYADRI GENERAL INSURANCE CO. LTD. | −2.41 |
| 62.52 | Registered office: 4th floor, … | −1.22 |
| 87.12 | Policy number / Policy period / … (table 1 row 1) | +5.98 |
| 105.52 | Date of issue / Insured name (row 2) | +5.98 |
| 123.92 | Risk location / Occupancy (row 3) | +5.98 |
| 142.32 | Sum insured / Premium (row 4) | +6.48 |
| 160.72 | Policy status / Agent (row 5) | +6.48 |
| 184.52 | **Table 1. Covers, sums insured and deductibles** | +6.31 |
| 200.72 | **Sl. / Cover / Basis of valuation / … (table 2 header)** | **+17.02** |
| 219.12 | row 1 | +17.77 |
| 237.52 | row 2 | +18.52 |
| 255.92 | row 3 | +19.02 |
| … | rows 4-11 | +19.77 … +23.52 |
| 404.92 | Table 2. Premium computation | +16.50 |
| 421.32 | Particulars / Amount (Rs) | +20.68 |
| 439.72 | Base premium on covers 1 to 8 | +20.68 |
| … | | +21.18, +21.68, +21.01 |
| 555.32 | For Sahyadri General Insurance Co. Ltd. | +20.90 |
| 609.32 | Authorised signatory | +20.65 |
| 816.38 | Page 1 of 1 | **−0.96** |

The whole page is 19.77 pt low in the middle and −0.96 pt at the foot: the FOOTERGAP shave
(sub-agent reading, this run) has already closed the page-foot gap correctly on this document.

### The two terms, in the render's own numbers

1. **A step of +10.7 pt at the caption → table boundary.** Source: caption baseline 184.52 → table 2's
   first rule 190.52 = 6.00 pt. Render: caption 190.83 → first rule 201.50 = 10.67 pt.
   The paragraph between them is an **empty `w:lineRule="exact"` spacer**, `w:before="89" w:line="39"`
   (`w:sz 2`). Declared 1.95 pt; Google lays `max(2.65, 2.29 × 1.95) = 4.47 pt` — the measured
   overcharge law. **+2.52 pt of the +4.5 pt excess is that one paragraph.**
2. **The rows grow ~0.6 pt each.** Table 2's eleven rows are laid 18.0, 19.0, 20.0, 18.0, 20.0, 19.0,
   18.0, 20.0, 19.0, 19.0, 19.0 = 209.0 pt against the source's 202.4 pt (rules read with
   `page.get_drawings()`, source 190.52 → 392.92, render 201.50 → 410.50). Table 1's five rows:
   source 92.0 pt, render 93.0 pt. So the row staircase is **+6.6 pt over table 2**, ~0.6 pt/row,
   and the declared `w:trHeight` is 360/380 tw for both.

## The empty exact-line spacer is the median residual over all 44

Summing `max(2.65, 2.29 × d) − d` over every empty `w:lineRule="exact"` paragraph of the built
`.docx`, for the 44 solo-18 documents:

| pt | paras | document |
|---:|---:|---|
| 101.23 | 39 | balance-sheet-and-profit-loss |
| 74.37 | 27 | purchase-order |
| 72.81 | 25 | 306_clinical_protocol_synopsis |
| 46.74 | 17 | 320_balance_sheet_statutory |
| 41.30 | 15 | balance-sheet-two-columns-of-figures |
| 40.87 | 16 | 16_right_aligned_amounts_txtpos |
| 39.52 | 13 | invoice-line-items-qty-rate-amount |
| 31.70 | 12 | 402_calendar_month_grid |
| 31.56 | 2 | 374_org_chart |
| 27.77 | 9 | 301_lab_report_panel |
| … | | |
| 18.31 | 6 | insurance-policy-schedule |
| **median 9.8** | | n = 40 of 44 readable |

**The median of this sum, 9.8 pt, is the median residual that the sub-agent's layout walk could not
explain (+10.11 pt, 844 runs) and it is the median `med_dy` of the 44.** insurance-policy-schedule's
own 18.31 pt against its own `med_dy` 19.0 is the closest agreement in the set.

## The arm that was built and measured (not landed)

The engine's own `spacerAutoOk` form (`DocxWriter.java:10688`, attempt 114) rewrites such a spacer as
`w:before = spacerTw − 27`, `w:line = 27 w:lineRule="auto"`, which Google charges 1:1 in `w:before`
plus 0.298 pt — removing the whole overcharge at a cost of a constant −1.05 pt. It is **gated to
documents with no `<w:drawing` and no `<w:pict`** (`DocxWriter.java:2696`), and **39 of the 44 solo-18
documents carry one**, so the form never reaches them (attempt 122 reached 3 of them by post-pass).

This run applied the same form by post-pass to insurance-policy-schedule's 3 empty `w:sz 2` exact
spacers (release `p2w-att129-diag-02jan`, asset `att129-mod.docx`), rendered it in Google, and read
every span again:

| | before | after |
|---|---:|---:|
| runs matched | 107 | 107 |
| **med_dy** | **19.77** | **8.05** |
| min dy | −2.41 | −2.41 |
| max dy | 23.52 | 13.32 |
| pages | 1 | 1 |

**−11.7 pt of the 19.77, from three paragraphs.** It clears nothing: at 8.05 pt the whole page is
still out of a 2.5 pt tolerance, and the remaining terms (the 95 run-bearing exact paragraphs inside
table cells, the ~0.6 pt/row staircase, the +10.7 pt step that is only partly the spacer) are each
several points. **This reproduces attempt 122's result at a larger magnitude and confirms it: the
form is right and it is not sufficient.**

## What this refutes

* **A constant at the top of the page.** `dy_first` is −2.41 on this document; it is −2.2 … −4.8 on
  all 44 (sub-agent reading). The offset is acquired below line 1, so a `w:pgMar/@w:top` construct
  cannot remove it.
* **A single uniform per-document shift as a construct.** A per-document constant c would
  optimistically clear 19 of the 44 (`|dy − c| ≤ tol` over the stored `out_runs`, c ∈ [−7.4, +22.4])
  — but no docx-visible quantity carries that constant: r with `med_dy` is −0.018 for
  `w:pgMar/@w:top`, +0.099 for the summed box excess, −0.190 for Σ`w:trHeight`, and the fitted
  `dy_first` has r = −0.129.
* **The page-foot gap as a 44-document lever.** Sub-agent reading: restoring the gap (suppressing the
  FOOTERGAP shave inside `inFootBand`) moves the foot line from −215.5 to −1.01 pt on 5 of 6
  documents and clears 1 of 6 in the LibreOffice leg — but the stored Google verdicts of those 6
  carry 72-196 out-runs of which only 2-5 are negative, so the predicted Google clears are **0 of
  44**. Not attempted, on the prompt's own test.

## The next run's question

The remaining 8.05 pt on insurance-policy-schedule, in order of size: the 95 run-bearing
`w:lineRule="exact"` paragraphs (`w:sz 14`, declared ≈0.5 pt, Google lays 1.1499 × 7 = 8.05 pt) and
the row staircase. The exact-line-box pass (`tools/p2w-bench/linebox.py`, attempts 117/118) is the
construct that addresses the first and it was measured at +18 checks / −10 documents; what has never
been measured is that pass **restricted to the paragraphs whose box actually drives a row** (a cell
paragraph whose box is taller than the row's declared `w:trHeight`), which is the only place a
hairline can move a run.
