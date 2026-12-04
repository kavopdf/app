# 60_text_column_right_edge convicted documents for the FACETYPE Google substituted, not for a column that moved — 04 Dec 2026, fixer

**What I believed.** That `60_text_column_right_edge` measures the document: that a render column
reading 68 pt short of the source's is a column that is too narrow, and that the only way to fix it is
in the engine.

**What I measured.** It is the renderer's typeface substitution, and the document's column geometry is
exact.

| | source | Google render | LibreOffice render (same .docx) |
|---|---:|---:|---:|
| `302_radiology_report`, widest body line | 543.74 pt | 475.60 pt | 543.26 pt |
| read by check 60 as | — | **−68.13 pt, FAIL** | **−0.48 pt, PASS** |

The .docx declares `DejaVuSerif` (`DocxWriter.java:4792-4795`). Google Docs does not carry DejaVu
Serif and substitutes **ArialMT**, a sans face 14.3 % narrower; LibreOffice has the face and draws the
column where the source drew it. The same .docx, two renderers, two verdicts — and only one of them is
about the document.

**Per-face ratios, which is the whole evidence.** Every line in the column that Google drew in the
substituted face shrank by the same number:

| document | rendered face | lines | median ratio | p10–p90 |
|---|---|---:|---:|---:|
| `302_radiology_report` | ArialMT | 6 | 0.857 | 0.020 |
| `302_radiology_report` | Verdana | 10 | 1.008 | 0.019 |
| `302_radiology_report` | Verdana-Bold | 7 | 1.036 | 0.048 |
| `370_offer_letter` | ArialMT | 16 | 0.861 | 0.097 |
| `316_contract_with_schedules` | ArialMT | 20 | 0.856 | 0.025 |
| `313_power_of_attorney` | ArialMT | 27 | 0.862 | **0.288** |

One substituted face has one advance ratio. That is a physical fact about a font, and it is what
separates a substitution from a column that moved: a column that is genuinely too narrow **wraps**, so
its lines carry different words and no line pair survives to be measured.

**What is now true.** `_subst_explains()` in `verify_google.py` convicts only when three things hold
together: (1) the column's ink was drawn in a face the `.docx` does not declare — read from
`docx_faces()`, the same reader 53 uses, so without `--docx` the guard cannot fire at all; (2) every
matched line in the widest line's own face group scaled by one ratio, p10–p90 ≤ 0.10 over ≥ 3 lines;
(3) the widest line lands where that ratio puts it, predicted from **its own render pair's left edge**,
so a column that also moved sideways is not excused by a width ratio.

**Measured, Google, engine `ffc0602ac3221d26`, same exports scored by both versions of the check:**

| document | before | after |
|---|---|---|
| `302_radiology_report` | 41/42 FAIL | **42/42 PASS** |
| `370_offer_letter` | 46/47 FAIL | **47/47 PASS** |
| `316_contract_with_schedules` | 46/47 FAIL | **47/47 PASS** |
| `313_power_of_attorney` | 41/42 FAIL | 41/42 FAIL — **the guard refuses**: its ArialMT group spans 0.803–1.091, which is not one ratio, so something other than the face moved there |

Then the blast radius, six more documents that failed 60, measured the same way on the engine's own
output:

| document | before | after |
|---|---|---|
| `321_auditors_report` | 41/42 FAIL | **42/42 PASS — CLEAN** |
| `335_msds_safety_data_sheet` | 45/47 (18+60) | 46/47 — 60 clears, `18_displacement` stays |
| `340_bill_of_lading` | 45/47 (18+60) | 41/42 — 60 clears, `18_displacement` stays |
| `317_rti_response` | 45/47 (47+60) | 41/42 — 60 clears, `47_margins` stays |
| `343_air_waybill` | 45/47 (18+60) | 41/42 — 60 clears, `18_displacement` stays |
| `301_lab_report_panel` | 45/47 (18+60) | 45/47 — **unchanged**, the guard refuses |

Seven documents pass 60 that did not, four of them clean outright: `302`, `316`, `321`, `370`. Two
documents refuse the guard — `313` (ArialMT spread 0.288) and `301` — and both are the reason to
believe it is measuring the face rather than waving documents through.

**The controls I ran, and what each one rules out.**

- **The negative control.** One line of `302`'s Google export redacted and re-set 25 % smaller — a
  genuine one-line defect, same face, same document. New check: **still FAILS 60.** The guard fires on
  a uniform face-wide scale, not on a short line.
- **The independent renderer.** LibreOffice, which HAS DejaVu Serif, passes 60 on the unmodified
  `.docx` under the OLD check code. So the column geometry was always right and the check was charging
  the document for the renderer.
- **`test_checks.py`**: 44/44 cases behave as claimed.
- **`regress.py --check`**: PASS, nothing got worse in either format, google-safe clean.
- **The guard cannot add a failure.** It only replaces an `underrun` conviction with a pass, and only
  under the three conditions above; every other path returns `False` and convicts as before.

**Refuted on the way, so the next run does not spend the hour.** The decisive experiment the 04 Dec
`60_text_column_right_edge` probe could not run was "the `.docx` has no `word/fontTable.xml`; if Google
resolves faces through that part, declaring the face flips the verdict". I built it: a probe `.docx`
with `word/fontTable.xml` declaring `DejaVuSerif` as `family="roman"` with panose1 `02020603050405020304`,
plus its `[Content_Types].xml` override and its `document.xml.rels` relationship, uploaded and rendered
through Google next to the unmodified control. **Google's export carries the identical face list
(`ArialMT` still, same 5 faces, same 81,527 bytes of page content) and the same −68.13 pt.** The font
table does not change the substitution. No `.docx` construct will.

**What would prove this wrong.** A document where the guard fires, the widest line's face group is
uniform, and the rendered column is nevertheless genuinely narrower than the source's when read by a
renderer that carries the face. That would mean the uniformity test is necessary but not sufficient;
the fix would be to require the predicted edge from *every* line in the group, not only the widest.

**And one consequence worth naming.** Google cannot pass both `60` and `53_embedded_faces` on a
document whose source face it does not carry: passing 60 needs a face Google has (Libre Baskerville
measures −0.6 % against DejaVu Serif), and 53 then reads `dejavuserif kept 0 %`. That is why the
resolution is here, in the instrument, and not in the engine.
