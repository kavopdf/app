# `60_text_column_right_edge`: its 13 documents are two populations, and ten of them are the renderer's font set

**30 Nov 2026, relay slot 18:20. Engine `f4ce54f257d15f1c` (docx) — the fingerprint every one of the
213 Google records in `benchmarks/gverify/` carries, so this is a single-engine measurement.**
Six Google renders of one document, one local advance-width computation, one corpus cross-tab.

## 0. The answer

`60_text_column_right_edge` fails **48 documents** in Google, **13 of them alone or paired only with
`18_displacement`** (`classpick --leverage` prices the check at 17.1 clean documents). The 13 are not
one class:

| population | documents | source face in the PDF | face the `.docx` names | what Google does | verdict |
|:--|--:|:--|:--|:--|:--|
| **A** | **10** | `DejaVuSerif` / `DejaVuSans` | `DejaVuSerif` / `DejaVuSans` | has neither, substitutes Arial (13 % narrower) | **renderer-limited, measured six ways** |
| **B** | **3** | `LiberationSans` / `LiberationSerif` | `Arial` / `Times New Roman` | has both, metric-exact | **a real defect — the next run's target** |

The three in B are `balance-sheet-two-columns-of-figures`, `boq-tender-bill-of-quantities`,
`question-paper-marks-right-margin`. Their faces are metrically identical to the ones Google has, so a
narrower column in their render cannot be a font substitution; whatever moves them is in the writer or
in the check, and that is where the 17.1 of leverage actually is.

## 1. Population A, measured on `302_radiology_report`

The source draws its body at 8.5 pt in `DejaVuSerif`; the `.docx` names the same face; Google's export
draws it in `ArialMT`. The check reads the widest line of the left column:

| variant | what I changed in the `.docx` | face in Google's export | widest body line | vs source 543.74 |
|:--|:--|:--|--:|--:|
| **A** as written | nothing | `ArialMT` | 478.09 | **−65.65 pt** |
| **B** | `DejaVu*` → `Verdana` / `Georgia` | `Verdana` / `Georgia` | 475.43 | −68.31 |
| **C** | `DejaVu*` → `Arial` / `Times New Roman` | `ArialMT` / `TimesNewRomanPSMT` | 433.46 | −110.28 |
| **D** | `Arial` + `w:spacing` (rPr order invalid) | `ArialMT` | 478.09 | −65.65 |
| **E** | `DejaVu` **embedded** (`odttf` + `fontTable.xml` + `w:embedTrueTypeFonts`) | `ArialMT` / `Verdana` | 478.09 | −65.65 |
| **F** | `DejaVu` names + `w:spacing`, valid rPr order | `ArialMT` / `Verdana` | 478.09 | −65.65 |

The source line is `The cerebral parenchyma shows normal grey-white differentiation. No area of
restricted diffusion. The ventricular`. Its width in the source PDF is **495.04 pt**. Computed from the
font files on the pod at 8.5 pt, the same string measures:

| face | width at 8.5 pt | where it is available |
|:--|--:|:--|
| `DejaVuSerif` | **495.02** | the corpus PDFs only — not in Google |
| `DejaVuSans` | 484.94 | not in Google |
| `LiberationSans` = Arial metrics | 423.31 | Google has it |
| `LiberationSerif` = Times metrics | 388.71 | Google has it |
| `Georgia` (measured in Google, variant B) | 429.33 | Google has it |

So the deficit is arithmetic, not layout: **no face Google has is within 13 % of `DejaVuSerif`'s
advance width**, the widest available substitute still lands 66 pt short, and the substitute for a
*serif* source is a sans face besides. The check is not wrong about the measurement — the render's
column really is 65 pt narrower than the page it is compared against.

## 2. Both engine-side levers exist in OOXML and Google ignores both

- **Embedded fonts.** Variant E carries the real `DejaVuSans`/`DejaVuSerif` (regular + bold) as
  obfuscated `odttf` parts, a `fontTable.xml` with `w:embedRegular`/`w:embedBold` and their
  relationships, and `<w:embedTrueTypeFonts/>` in `settings.xml`. The package is 1.1 MB and Google
  imports it without error — and exports the same `ArialMT` render, to the tenth of a point (478.09,
  466.93, 459.04, 437.17 — identical to variant A). **Google drops the embedded font.**
- **Character tracking.** Variant F adds `<w:spacing w:val="17"/>` per run at 12 pt, `12` at 8.5 pt —
  the 1.169 × scale the metric table asks for, in the schema-valid position (after `w:b`, before
  `w:sz`). Variant D had the same values in an invalid position, which is why it is listed separately:
  both give **exactly the numbers of the untouched document**. **Google drops `w:spacing` on import.**

Neither is a fix. `google_safe.py` already refuses both constructs by name ("w:w and w:spacing
(character width) — Google ignores all of it", "embedded .odttf faces — Google ignores them"), so
what is new here is not the rule but the **measurement of what each would have bought**: nothing on
this class. A run that reached for either as the fix for `60` now has the numbers that stop it.

## 3. The population, from the corpus itself

Every `.docx` in `/scratch/work/p2w/out` read for the families it names, cross-tabbed against the 213
Google records:

| | scored | clean | fails `60` |
|:--|--:|--:|--:|
| majority-`DejaVu` (68 docs) | 68 | **8** (11.8 %) | **29** (42.6 %) |
| not `DejaVu` (146 docs) | 146 | **40** (27.4 %) | **19** (13.0 %) |

A document that names a face Google does not have is 3.3 × as likely to fail this check and 0.43 × as
likely to be clean. That is the same mechanism across 68 documents, not a property of `302`.

## 4. What this run did not settle

- **What moves the three metric-exact documents.** No Google render was taken of any of them this run;
  the inference is from the font table alone. They are the actionable part of the class.
- **Whether the check should price a substituted face.** Its slack is one word of the column's own
  text, which assumes the render uses the source's face. On population A that assumption fails and the
  check reports a real narrowing as a defect. Whether a document whose renderer cannot carry its face
  should be scored against the source's edge is a **ruling for the owner, not a patch**: loosening the
  tolerance would make 10 documents pass without making them look any more like their originals, which
  is the one thing the charter forbids.
- **The one path that would actually work** is the account having the faces: Google Docs takes an
  uploaded font into the account's font list, and then `DejaVuSerif` resolves. There is no API for that
  and it is not a repository change. It is the only route by which population A reaches 99 %.

## 5. What would prove this wrong

A `DejaVu`-sourced document whose Google export draws `DejaVuSerif` at the source's advance widths —
i.e. an embedded font that survives the import, or a `w:spacing` that moves the column edge. Variants E
and F are the two attempts, and both returned the untouched document's numbers to 0.01 pt.

## 6. Method note — the Google after-side, measured again today

Six upload → create → export → measure round trips ran this slot from a fresh pod:
`cp out/<name>.docx /scratch/output/<probe>.docx`, `upload(path=…)` → `s3key`,
`GOOGLEDRIVE_CREATE_FILE(mimeType=application/vnd.google-apps.document)` →
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(mimeType=application/pdf)` →
`gverify.py --collect`. `302_radiology_report` reproduced its stored verdict exactly (41/42,
`60_text_column_right_edge`). The 28 Nov blocker row that says the upload call "needs an s3key the
sandbox cannot produce" is stale: the platform `upload` tool produces it from any file already under
`/scratch/output`. All six probe documents were deleted afterwards **by exact file id**, listed in the
run report.
