# THE `-Dp2w.autoEm=1.10` ARM IS REFUTED. MEASURED IN GOOGLE ON ALL 185 DOCUMENTS IT TOUCHES, IT HOLDS 182 AND MAKES 3 NEWLY REFUSED. AND THE GOOGLE STORE IS NOW COMPLETE AT 244 OF 244.

**21 Dec 2026, relay fixer (`:10` slot), Stage B, row 1 `open:very-long-single-column-table`.**
No engine code was changed by this run. Every number below is copied from the tool that printed it.

The 20 Dec run ended on exactly one open question:

> `-Dp2w.autoEm=1.10` ... holds Google at 2 pages, but ... this run could not re-measure Google's
> page count across the corpus to prove no document becomes refused. **Next run: run
> `-Dp2w.autoEm=1.10` through the full corpus and a Google page-count pass (`gpage.py`), then
> decide on the gate.**

This run ran that pass. The answer is no.

---

## 1. The blast radius, measured by content, not by zip metadata

The 20 Dec run counted `lineRule="auto"` on 185 of 244 documents and called that the arm's reach.
That was an estimate. Measured here by hashing `word/document.xml` out of each built `.docx` (zip
entry content, never the zip's own bytes - a rebuild moves all 244 file hashes and says nothing):

    HEAD build  (engine 52aee07e3fb0f26f)                    244 .docx
    arm build   (engine 614ee136adb0406a)                    244 .docx
    word/document.xml CHANGED by -Dp2w.autoEm=1.10           185 of 244

The estimate was exact. The arm rewrites 185 documents, not the ~40 the page-count lever touched.

## 2. The Google page-count pass

    release  p2w-21dec-relay-autoem   (185 assets, one per changed document)
    gpage.py --tag p2w-21dec-relay-autoem --suffix relay21a --jobs 6
    wrote pg1.json (95 documents) + pg2.json (90 documents) = 185 of 185 measured, 0 failed

Source page counts from the corpus PDFs (PyMuPDF); HEAD page counts from `benchmarks/gverify/`.

| | count |
|---|---:|
| documents measured in Google | **185 of 185** |
| page count held at source | **182** |
| page count WRONG - newly refused | **3** |
| already refused at HEAD inside this set | 0 |

The three, all clean at HEAD before the arm:

| document | source | HEAD | `autoEm=1.10` |
|---|---:|---:|---:|
| `12_stamp_across_page_break` | 2 | 2 | **3** |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 10 | **11** |
| `bank-statement-horizontal-rules-only` | 1 | 1 | **2** |

**Three new refusals is a Stage A regression.** Refusals read 0 on both renderers when this run
started; landing this arm takes Google to 3. Under §4d that is not a trade to be paid later, and
under Stage A a change that wins the LO leg while adding Google refusals is not a fix. The arm does
not land, in this form, as a default.

## 3. The scope that already exists does not narrow it

`autoScope=single` is the general scope the 15 Dec run built for this failure mode - it requires a
one-sheet source (`DocxWriter.java:339-342`). Built and diffed the same way:

    -Dp2w.autoEm=1.10 -Dp2w.autoScope=single  ->  word/document.xml changed on 185 of 244, the SAME 185

and all three breakers still in the set. The reason is in the code: the box is set at
`DocxWriter.java:371`

    int boxTw = (int) Math.round(AUTO_LINE_EM * Math.max(1f, size) * TWIPS_PER_PT);

and that line is **not** gated on `autoScopeOk()`. Only the `advance` override (`:382`) and the
page-first correction (`:400`) are. So `autoScope=single` scopes the two terms that already had a
gate and leaves the term that actually sets the pitch ungated.

**A run that wants to scope this arm has to gate the box itself.** The general discriminators
already in the tree: the page-fit question `:2784` asks (a page the writer believes fits has no
squeeze to cancel), and `pinnedOnlyRewrite` at `:2900`, which already reverts a rewrite whose own
sum came out no taller than the exact page it replaced. Neither is measured for this arm.

## 4. What the arm is still worth

Its LibreOffice win on the queue's head is real and unchanged from 20 Dec:

    mutual-fund-statement                  19.50 -> 0.31   (baseline 12.05)
    payslip-label-left-amount-right         9.27 -> 5.52   (baseline  5.59)
    06_rect_paid_stamp_red_transparent      3.66 -> 1.90   (baseline  0.00)

and this run adds what the 20 Dec run could not have: **the Google page count of
`mutual-fund-statement` and `payslip-label-left-amount-right` is unchanged under the arm** (2 and 1,
both at source). It is the three documents in §2, not the head rows, that decide the arm.

## 5. The second job: the Google store is complete, and it was 9 rows short

`gverify.py --report` opened this run at **235 verified**, with 9 rows whose `word/document.xml` the
tree does not emit - 8 scans and `very-long-single-column-table` itself, i.e. row 1's own Google
verdict was on bytes nobody has. `--matrix` read **21 of 244** clean while `--report` read
**13 of 235**: the same two-numbers-disagreeing disease the 20 Dec finding named.

Re-measured through Google with `gcheck.py --tag p2w-21dec-relay-stale9 --suffix relay21s --jobs 3`
(four Drive calls a document, the asset's `word/document.xml` checked against the local build):

    measured 9 of 9 (0 not measured, 0 refused-or-failed)

    hand-note-mixed-03   hand-note-plain-02   hand-note-ruled-01   hand-note-stamp-04
    scan-form-clean-05   scan-form-shadow-06  scan-receipt-07      scan-tilted-08
        all eight: GOOGLE 41/41 CLEAN, LIBREOFFICE 41/41 CLEAN
    very-long-single-column-table: scored, 45/47, failing 18_displacement and 44_header_footer

The eight scans were 38/41 when the 20 Dec run re-measured them on `a252139c6eb989ca`. On the engine
in the tree they are 41/41 on both renderers: the OCR text-layer commit fixed them and no run had
been back to see it.

## 6. The numbers this run leaves, and they now agree with each other

    gverify.py --report
        244 verified | 21 pass every check offered | 223 fail at least one | 0 refused (page count)
        current against the engine in the tree (52aee07e3fb0f26f): google 244 of 244, libreoffice 244 of 244
        refused (page count), both gates: google 0 of 244, libreoffice 0 of 244

    gverify.py --matrix
        LibreOffice : 70 of 244 pass every check offered
        Google Docs : 21 of 244 pass every check offered
        measured on : the bytes this tree builds - both halves, 244 of 244 pairs

    pending.py      184  (was 194)
    regress.py --check  PASS - debt 170, no document joined or deepened it

`--report` and `--matrix` now print the same Google clean count for the first time in the recorded
history of this store, because both halves are measured on one engine and there is no unmeasured row
left for either to sum differently. The 185-document Google page-count pass is one release plus two
`gpage.py` calls of ~4.5 minutes each - it is no longer a reason to leave an arm unmeasured.

---

## 7. Attempt 3: a smaller step, `-Dp2w.autoEm=1.12`, holds 2 of the 3 breakers

Different approach, same instrument. Built to `585be0069077cb6f`, `word/document.xml` changed on the
same 185 documents, page-counted in Google (release `p2w-21dec-relay-em112`, `--suffix relay21e`):

| document | source | HEAD | 1.10 | **1.12** |
|---|---:|---:|---:|---:|
| `12_stamp_across_page_break` | 2 | 2 | 3 | **2** |
| `bank-statement-horizontal-rules-only` | 1 | 1 | 2 | **1** |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 10 | 11 | **11** |
| `mutual-fund-statement` | 2 | 2 | 2 | **2** |
| `payslip-label-left-amount-right` | 1 | 1 | 1 | **1** |
| `06_rect_paid_stamp_red_transparent` | 1 | 1 | 1 | **1** |

So the arm is not refuted at every value: at 1.12 it costs **one** new refusal, not three, and
`Prakashan_Print_Fidelity_Handbook` is the only one left. It is also the document the 15 Dec finding
named for this exact construct ("autoEm=1.18 takes ... Prakashan 10 -> 11 in LibreOffice"), and it is a
**ten-sheet source** — the one property `p2w.autoScope=single` tests (`docSourcePages == 1`, and the
page-first correction at `:400` is already gated on it).

### And the scope does not save it either — measured, not assumed

The gap this run first left was that the scoped build was diffed but never page-counted. Closed here.
Built `-Dp2w.autoEm=1.12 -Dp2w.autoScope=single` (engine `a981fde79825995e`), same 185 documents
changed, page-counted in Google (release `p2w-21dec-relay-sc112`, `--suffix relay21s2`):

| document | source | HEAD | 1.10 | 1.12 | **1.12 + single** |
|---|---:|---:|---:|---:|---:|
| `12_stamp_across_page_break` | 2 | 2 | 3 | 2 | **2** |
| `bank-statement-horizontal-rules-only` | 1 | 1 | 2 | 1 | **1** |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 10 | 11 | 11 | **11** |
| `mutual-fund-statement` | 2 | 2 | 2 | 2 | **2** |

`autoScope=single` changes nothing on the page count. The reason is §3: the term that decides the
height is `boxTw` at `:371`, and `autoScopeOk()` does not gate it. A scope that does not reach the
term cannot save the document the term breaks.

**So the honest state of this arm is: at 1.10 it costs three new refusals, at 1.12 it costs one, and
no existing scope removes the one. `Prakashan_Print_Fidelity_Handbook` is the whole of the cost.**
The general fix is the post-pass the run's second agent specified — a guard at `:2737` that restores
`exactXmlBefore` when the page's own sum plus the box growth it owes exceeds its budget, which is
inert at HEAD (`boxOwedTw == 0`) and therefore byte-identical on all 244. It is not implemented, and
it is not a reason to land the flag as a default.
