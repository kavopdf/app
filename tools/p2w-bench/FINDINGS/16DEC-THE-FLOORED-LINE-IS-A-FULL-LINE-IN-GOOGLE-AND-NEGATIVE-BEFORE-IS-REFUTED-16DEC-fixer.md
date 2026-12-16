# 16 DEC (fixer, 18:00 IST) — GOOGLE'S SURPLUS SHEET IS THE FLOORED LINE BOX, MEASURED FROM GOOGLE'S OWN EXPORT; NEGATIVE `w:before` IS REFUTED ON LIBREOFFICE; AND THE POD'S `out/` WAS NOT THE BUILD THE STORE DESCRIBED ON 9 DOCUMENTS

**Stage:** A, `[page-count]` — the only legal row. **Engine in the tree:** `19282927258e6ed6`.
Read from the tools at the claim, copied not remembered:

```
gverify.py --report : 244 verified | 13 pass every check offered | 222 fail at least one | 9 refused (page count)
                      refused (page count), both gates: google 9 of 244, libreoffice 0 of 244
pending.py          : PENDING (159)
classpick.py        : suggest 00_page_count - STAGE A
```

**What this run adds, in one line each.** (1) Google's 258.6 pt surplus on `eq-matrix-05` is measured
from Google's own export to the tenth of a point, and LibreOffice's render of the same bytes is
*exactly* the source's — so the document is right and the charge is Google's. (2) A negative
`w:before` is not a construct this pipeline has: LibreOffice turns each one into a page break.
(3) The floor in the auto branch writes a twip count into a field that means 240ths of a line; the
correction is measured, improves 9 documents and worsens 2 by 0.19, and is **NOT landed** because it
clears no refusal and a flip owes a corpus-wide re-measurement this slot cannot pay for.

---

## 1. THE LOCALISATION — same bytes, three renders, `eq-matrix-05`

Source 1 sheet, Google 2, LibreOffice 1. Measured this run with PyMuPDF `get_text("dict")`, baselines
from `origin[1]`, in this pod, from files that exist:

| render | pages | rows | first baseline | last baseline |
|:--|--:|--:|--:|--:|
| source PDF | 1 | 87 | 83.0 | **494.2** |
| LibreOffice, HEAD `.docx` | 1 | 127 | 83.0 | **494.2** |
| Google Docs, HEAD `.docx` | 2 | 100 | 96.0 | **752.8** (page 2 ink to 205.5) |

**LibreOffice reproduces the source to 0.0 pt.** The document is not mis-laid by the writer; it is
mis-charged by Google, by **258.6 pt** on a 842 pt sheet, which is what gives the second sheet.

The mechanism is visible in the row-by-row comparison and it is the floored fragment: the source draws
a 2 × 2 matrix as several runs on **one baseline** (rows at y 132.2, 140.8, 154.4, 154.4), our writer
writes each as its own paragraph with `w:line="13" w:lineRule="exact"`, LibreOffice honours `exact` and
lays each 0.65 pt so they stay on one baseline, and Google — which does not implement `exact` — lays
each at a full line, so the matrix becomes a vertical column of single glyphs (`a` at 192.3, `11` at
203.4, `a` at 215.6, `12` at 226.7) and the page runs 258.6 pt long.

This is the same sentence the 15 Dec finding wrote and the 16 Dec 15:57 run re-derived; what is new is
that it is now measured **from Google's own export, per row, against LibreOffice's render of the same
file** — not from the engine's model and not from LibreOffice alone.

Google export kept: `/scratch/work/gpage-local-h16beqmx05.pdf`, tag `h16beqmx05`, control 2 pages
reproducing the store exactly.

## 2. THE FIRST ARM — NEGATIVE `w:before`. REFUTED ON LIBREOFFICE, DECISIVELY.

**The idea, and why it looked right.** The pitch of a paragraph is `before + line`. LibreOffice honours
`exact`, so a fragment's 0.65 pt pitch is `before=0, line=13`. Google lays `before + its own line`. So
if the fragment is written `w:line=240 w:lineRule="auto"` with `w:before = drawnPitch − 240`
(**negative**), then:

* LibreOffice: pitch = `before + line` = `(drawn − 12) + 12` = **drawn** — unchanged, and the line box
  bottom (which is where the baseline sits) lands in the same place;
* Google: pitch = `before + 1.18 em` = `drawn − 12 + 11.8` ≈ **drawn** — 11 pt a fragment cheaper than
  the full line it charges today.

Both readers agree, and the ink does not move in either. It is the only construct I could find that
gives both renderers the drawn pitch for a sub-line paragraph.

**Built and measured.** `-Dp2w.autoNeg=1` added to the auto branch of `DocxWriter.spacing()`
(`FINDINGS/16DEC-FLOORUNIT-BEHIND-A-PROPERTY-NOT-LANDED-fixer.patch` carries both this and §3).

```
300_prescription_rx, LibreOffice, this pod
  HEAD                                 1 page   first baseline 25.3   last 836.9
  -Dp2w.lineRule=auto -Dp2w.autoBox=advance -Dp2w.autoNeg=1
                                       30 pages  last 494.2 (65 rows over 30 sheets)
  minimal form: only the 38 line<=13 paragraphs rewritten
                                       32 pages  one row per page
```

**LibreOffice does not implement a negative `w:before` in a .docx: a paragraph carrying one starts a
new sheet.** The arm writes 108 negative values and the document comes out 30 sheets with 65 rows -
one or two rows per sheet, where HEAD has 127 rows on one. That is not a layout, it is a break. The
construct is dead on the secondary renderer, so it is dead: Google is primary but LibreOffice is the
gate a document must also pass.

Do not rebuild it. It is the one shape that would have cost nothing in either reader, and it is
unavailable.

## 3. THE SECOND ARM — THE FLOOR WRITES A TWIP COUNT INTO A 240THS FIELD

**The defect, from the code and then from the bytes.** `DocxWriter.java:317`'s comment already says it:
*"the floored line … writes a twip count under `lineRule="auto"`, which means 240ths of a line."*
`w:line` under `auto` is a multiple of the reader's own single line height, 240 = one line. Writing the
drawn pitch in twips is the same number **only** where one line is 12 pt, i.e. about 10.4 pt text. At
26 pt a drawn pitch of 477 tw is 0.80 of a line and reads as **1.99 lines**.

`300_prescription_rx` carries exactly that: its `Rx` heading is `sz 52` (26 pt) with
`w:before="0" w:line="477" w:lineRule="auto"` — a floored paragraph, `lineOut = beforeTw + lineTw = 477`.
Measured in LibreOffice:

```
                                header baseline   page last ink
source PDF                            181.5            800.9
HEAD                                  218.0            836.9     +36.5 / +36.0
Rx line 477 -> 191 (the ratio)        181.7            800.6     +0.2 / -0.3
```

**One attribute moves the whole medicines table 36.3 pt back onto the source's own baseline and the
page's last ink from 836.9 to 800.6 of 842.** Everything below the heading inherits the same shift, so
this is not a local nudge: it is the entire 36.5 pt by which the document was displaced.

**The correction.** `lineOut = round(240 * pitchTw / natTw)`, where `natTw = AUTO_LINE_EM * size * 20` is
the reader's own single line — never above the twip reading, so the change can only ever shorten a line
box, never lengthen one.

**Measured on Google, both legs, this run** (tags `a16brx240` surgery-only and `a16bunit300` full arm;
`gpage-local.py`, unique stem per arm):

```
300_prescription_rx, Google Docs      pages   page 1 last ink   page 2
HEAD (store)                            2           —            23 words + 1 drawing
surgery only (Rx 477 -> 240, no re-solve) 2       767.9        2 footer lines (41.8 pt)
the arm (Rx -> 191, gaps re-solved)     2        837.9        1 footer line (32.3 pt)
```

**It does not clear the refusal, and it comes within one line of doing so.** `Prakashan_Print_Fidelity_Handbook`
is the only other refusal the arm changes (it is one of the 25) and it was measured on Google in this
run too: tag `a16bunitprak`, **12 pages before and 12 after** against a 10-sheet source, last-page ink
11.2 pt. The arm clears no refusal on either document. Page 1 ends at 837.9 of
842 and the last footer line needs about 24 pt more. Everything above the footer in Google is still
+37 pt against the source (the patient-information table and the medicines rows are each laid taller by
Google than by LibreOffice), so the residual is the general Google line-height inflation, not one
construct, and the footer's `w:before="1371"` is solved against the engine's model — which matches
LibreOffice to 0.3 pt — and not against Google.

**Full corpus, pixel leg, both builds, one harness.** 25 of 244 documents change; 219 are byte-identical.

| | documents |
|:--|--:|
| better | **9** |
| worse | **2** |
| unchanged | 14 |

| document | share@5px HEAD → arm |
|:--|--:|
| 312_affidavit_stamp_paper | 64.13 → **1.99** |
| eq-integral-04 | 58.77 → 53.57 |
| 390_wide_data_appendix | 4.84 → **0.04** |
| 300_prescription_rx | 4.76 → **0.39** |
| 341_shipping_manifest | 5.80 → 1.46 |
| 375_attendance_register | 2.03 → 0.21 |
| newspaper-2col-fullwidth-headline | 30.14 → 28.73 |
| 381_incident_report_timeline | 1.43 → 1.16 |
| eq-fraction-03 | 57.10 → 56.85 |
| **eq-mixed-06** | 70.67 → **70.86** |
| **eq-display-02** | 59.82 → **59.99** |

Every document stays on its source page count in LibreOffice (1 → 1 on all 25).

**The unbounded form of the same rule is worse and was rejected.** Without the `min`, the ratio also
*raises* the box for text under 10.4 pt, and the arm changes 77 documents instead of 25. Its first
table — measured with the broken harness §5 describes — is not quotable and is not quoted here.

**Why it is not landed.** It clears no Google refusal, so it does not move the number Stage A is
measured by; and flipping it to default-on changes the engine fingerprint, which per `OWNERSHIP.md` §4b
makes every corpus number stale until 244 documents are re-measured on Google. That re-measurement is
not payable in this slot, and landing an engine change on an unmeasured tree is the one thing the file
forbids. The patch is committed at
`FINDINGS/16DEC-FLOORUNIT-BEHIND-A-PROPERTY-NOT-LANDED-fixer.patch`, behind `-Dp2w.floorUnit=1`,
default off, so the tree's default build stays **byte-identical** and no number in the store moves.
The run that flips it owes: 244 converted, 25 re-measured on Google, `gate.py`, `regress.py --stamp`,
and a `DEBT-JUSTIFIED.json` entry for the two +0.19 deepenings.

## 4. THE POD'S `out/` WAS NOT THE BUILD THE STORE DESCRIBED, ON 9 DOCUMENTS

`/scratch/work/p2w/out` is a scratch area that survives between runs on this pod. Rebuilt from the
tree at the start of this run, it differed from a clean build of the same source on **9 of 244**
documents:

```
14_stamp_chars_positioned_td, 371_experience_certificate, Prakashan_Print_Fidelity_Handbook,
delivery-challan, eq-inline-01, gst-invoice-horizontal-rules-only, legal-lineno-table-04,
policy-2col-spanning-section-heading, property-tax-receipt
```

For all nine the **store matched the clean build** and `out/` did not — so the store was right and the
working directory was stale, and any run that used `out/` as its "before" leg was measuring two
engines. Two clean builds of this tree agree with each other byte for byte (244 of 244), so the build
is deterministic; the stale directory came from an earlier run on the same pod.

`/scratch/work/p2w/out` was restored to a clean default build this run and verified: 0 of 244 differ
from it, engine `19282927258e6ed6`.

**A run that probes a single document through `ConvertOne` must also call `_merge_carriers`, and this
is the second time that has cost a run.** `corpus-convert.py` folds the carrier paragraphs on every
path the corpus takes; `ConvertOne` on its own does not, and the bytes differ. Every measurement in
this finding went through `corpus-convert.py`'s own path.

## 5. THE INSTRUMENT DEFECT THIS RUN FOUND IN ITSELF — THE RENDER CACHE IS KEYED ON THE NAME

`benchmarks/p2w.py:conv()` caches a render at `PRE/<stem>.pdf` and `_cached_render()` looks it up **by
the document's name**. Two builds of the same document therefore share one slot, and a loop that calls
`measure_doc(pdf, default)` then `measure_doc(pdf, arm)` in one process can be handed the first
build's render for both.

Measured, this pod, over the same 77 documents:

```
run 1 : 36 better, 14 worse
run 2 :  0 better,  0 worse   (every pair identical - run 1 left the arm's render in the slot)
right :  9 better,  2 worse   (25 documents, keyed on the docx's own sha256)
```

**The first table was an artefact of the harness, not a property of the arm.** The tool this run added,
`tools/p2w-bench/pixab.py`, keys the render on the docx's own bytes and refuses to measure a pair whose
bytes are equal, so a two-build comparison cannot be answered with one build's render. Use it for any
"before vs after" on the pixel leg; `gpage-local.py` is the same idea for the Google leg and already
carries the same rule for upload stems.

## 6. WHAT THIS RUN DID NOT DO, SAID PLAINLY

* Google refused **9** at the start and **9** at the end. LibreOffice **0** and **0**. No refusal was
  cleared and this finding does not claim one was.
* No engine change landed. The two arms are measured and recorded; one is refuted, one is a patch file.
* `regress.py --check` could not be run to completion: it exceeds the 290 s per-command limit on this
  pod (the same limit the tool's own comment records). The tree's default build is byte-identical to
  the store's engine, so nothing it would check has moved.

## 7. THE NEXT RUN'S CHEAPEST QUESTION, FULLY SPECIFIED

`300_prescription_rx` is **24 pt** from one sheet in Google with the arm applied, and the arm's 25
documents are all measured. Two things are left, and both are cheap:

1. **The footer's `w:before="1371"` is solved against the model, and the model is LibreOffice-exact.**
   The arm puts LibreOffice's last ink at 800.6 against the source's 800.9 — 0.3 pt. Google puts the
   same footer at 837.9. The 37 pt is the accumulated Google excess above it. A store-scoped dose (the
   shape `SPILL-DOSE.json` already carries) is the only place that excess is knowable, and
   `300_prescription_rx`'s dose at 120 pt already cleared it in the 15 Dec table with a `share@5px`
   cost of 4.76 → 6.74; **with the floor unit corrected the document is 0.39, so that dose is now
   affordable.** Re-measure the 120 pt dose on the arm before anything else.
2. **`eq-matrix-05`'s 38 floored fragments have no construct that serves both readers** (§1 and §2
   together prove it: `exact` gives LibreOffice 0.65 pt and Google a full line; `auto` gives
   LibreOffice a clamped half line; a negative `before` gives LibreOffice a page break). The only
   remaining shape is the merge — the fragment's runs appended to the paragraph above with a tab stop
   at its own left indent — which is a writer change, not an attribute, and which is now the only
   unmeasured arm in this class that can serve both renderers.
