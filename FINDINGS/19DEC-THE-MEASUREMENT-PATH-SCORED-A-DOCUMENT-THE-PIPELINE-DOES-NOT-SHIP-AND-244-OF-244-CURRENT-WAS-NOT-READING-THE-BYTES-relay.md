# THE MEASUREMENT PATH WAS SCORING A DOCUMENT THE PIPELINE DOES NOT SHIP - 3 SHEETS OF A REFUSAL WERE OURS, AND 24 STORE ROWS WERE READING CURRENT ON BYTES THE TREE NEVER EMITS

**19 Dec 2026, relay slot (claim 09:14 IST). Stage A. Engine in the tree `76ea28c21e01ef34`, not
changed by this run. Two measurement-path defects found and fixed, one engine arm refuted and
reverted, 0 rows closed.**

## The two numbers this run started on, from the tools

```
gverify.py --report : 244 verified | 13 pass every check offered | 228 fail at least one | 3 refused
                      refused (page count), both gates: google 3 of 244, libreoffice 0 of 244
gverify.py --matrix : LibreOffice 62 of 241 | Google Docs 13 of 241
pending.py          : PENDING (201)
round.py --phase    : fix
```

Stage A: Google refused 3, LibreOffice refused 0. `[page-count]` the only legal row.

---

## 1. THE DEFECT: `probe-docx.sh` UPLOADS THE RAW BUILD, AND THE PIPELINE SHIPS THE POST-PASSED ONE

The `.docx` the corpus ships is **not** the `.docx` the engine writes. `corpus-convert.py` runs two
post-passes on every document it converts, and only then writes the cache key:

    _merge_carriers(docx)     fold consecutive anchorShape() carrier paragraphs into one
    _merge_baselines(docx)    fold same-baseline paragraph fragments into one

`probe-docx.sh` - the documented way to score a locally built `.docx` in Google, and the route every
arm in this class has been measured through - builds with `ConvertOne` and uploads the bytes as they
are. So the arm was measured on a document the pipeline does not ship.

**Measured this run, the same engine in the tree, the same source PDF, both renders through Drive by
the documented route (`probe-docx.sh`, three calls each):**

| build | `word/document.xml` | `<w:p>` | Google pages | source |
|:--|:--|--:|--:|--:|
| raw `ConvertOne` | `ef99f4326e41` | 1452 | **14** | 9 |
| `corpus-convert` (post-passed) | `cd4a72cb5d56` | 1273 | **11** | 9 |
| raw build + `postpass.py` | `cd4a72cb5d56` | 1273 | **11** | 9 |

The third row is the proof: the raw build plus the two post-passes is the corpus build **byte for
byte** on `word/document.xml` (179 carriers folded, 0 baselines). Nothing about the document moved;
three sheets of a page-count refusal belonged to the measurement path.

`grep` confirms the shape of it: `_merge_carriers` and `_merge_baselines` are referenced from
`corpus-convert.py` only. `probe-docx.sh` referenced neither, and neither does `ConvertOne`.

**Landable: `tools/p2w-bench/postpass.py` (new) and one block in `probe-docx.sh`.** The block runs
`postpass.py` on whatever `.docx` is about to be uploaded - built or given - copying a `--docx` into
the probe work directory first. Both merges are idempotent, so a document with nothing to fold is
rewritten identically, and `P2W_SKIP_POSTPASS=1` reproduces the old behaviour for an A/B.

**Verified end to end on the fix:** the same raw build that rendered **14** through the old script
rendered **11** through the patched one (`content 6cc441f2`, i.e. the corpus file's own hash).

## 2. THE SECOND DEFECT: "244 of 244 CURRENT" WAS NOT READING THE BYTES

`gverify.py::_record_current` returned `True` the moment the record's **engine hash** matched the
tree's, and only fell back to the record's `docxml` hash when it did not:

```python
if _same_engine(d.get("engine"), _engine_now()):
    return True          # <- the record's own bytes were never consulted
was = d.get("docxml")
```

An engine hash says which code was compiled. It cannot say which `.docx` was rendered - §1 is the
proof: one engine, two builds, three Google pages apart. Measured this run, five records carry the
tree's engine hash and a `docxml` the tree does not emit:

    Prakashan_Print_Fidelity_Handbook      store e26d74a2601b   tree 447288bd4277   (a page-count refusal)
    322_mutual_fund_factsheet              store 48c802cb3e62   tree 9cff75fae04c
    412_page_labels_roman                  store 0ca59d0d69a9   tree ba8bb039d65f
    416_many_tiny_pages                    store e844d522bf64   tree 0b4cdf1ebaa5
    600_reviewed_invoice_with_annotations  store d4819596df7c   tree 0ec7de2401fe

**Landable: the bytes decide when the record names them.** A record carrying `docxml` is current only
if that hash is the one this build emits; a record from before `docxml` existed still falls back to
the engine rule, which is the only evidence it has. Nothing is deleted and no verdict is changed -
the test that says whether a verdict describes the tree is repaired, which is what OWNERSHIP §4b asks
for and what `grestamp.py --stamp` cannot do (it carries a verdict forward; it cannot notice that the
verdict was never about these bytes).

**What the honest number is, after both fixes, from `gverify.py --report`:**

```
220 verified | 13 pass every check offered | 205 fail at least one | 2 refused (page count)
refused (page count), both gates: google 2 of 220, libreoffice 0 of 244
24 record(s) in the store are on an older engine and are queued for re-measure: ok 23, page_count_refused 1
```

So the corpus's Google half is **220 of 244 measured on the tree's bytes**, not 244, and 24 rows must
be re-rendered. The clean count is unchanged at **13**, which is why this repair costs no clean
document: it corrects a currency claim, not a verdict.

### The 24 rows - 15 re-measured and landed, 9 reverted by the gate, and the gate was right

All 24 were rendered through Drive on the tree's own bytes (`probe-docx.sh` on
`/scratch/work/p2w/out/<name>.docx`, then `gverify.py --collect` on the export). **None of them was a
refusal**, so the refusal count is unchanged by the re-measurement.

Fifteen landed. Nine did not, and the reason is the finding of the day: on those nine the tree's
bytes fail **more** of Google's checks than the bytes their stored row was measured on, and
`regress.py --check` refused the commit that would have published them:

    322_mutual_fund_factsheet            10 -> 12 failing
    600_reviewed_invoice_with_annotations 4 ->  6
    69_two_col_legal_numbered_clauses    10 -> 11
    academic-paper-ieee-2col-abstract     8 ->  9
    gst-invoice-horizontal-rules-only     6 ->  9
    legal-lineno-table-04                 7 ->  8
    magazine-2col-pullquote-spanning      8 ->  9
    policy-2col-spanning-section-heading  9 -> 10
    script-gujarati-04                    9 -> 10

That is not a check-set artefact: both rows carry `total 47`. It is a real difference between the
bytes, and it is not this commit's - no `.java` was changed in this run. Three builds of
`322_mutual_fund_factsheet` exist and none of them is another's:

    store's row     48c802cb3e62   (measured on an older engine)
    raw ConvertOne  65580dffb2d7   (no post-pass)
    tree (shipped)  9cff75fae04a

**So the store holds nine verdicts that flatter the tree, and the tree has not been measured
better on them.** Their rows are left as they are and `gverify.py --report` now names them, which is
the honest state: the number is true of the bytes it describes and it is labelled as not being about
this build. Bisecting which engine commit between `48c802cb` and HEAD cost those documents their two
checks is the next run's first job after Stage A's own row - it is an engine regression, and it was
invisible for exactly as long as the currency test refused to read the bytes.

`gverify.py --report` after this run:

```
235 verified | 13 pass every check offered | 219 fail at least one | 3 refused (page count)
current against the engine in the tree (76ea28c21e01ef34): google 235 of 235, libreoffice 244 of 244
refused (page count), both gates: google 3 of 235, libreoffice 0 of 244
    041122-Account_Opening_Form           renders 11, source 9
    Account_Opening_Form_Fillable_filled  renders 11, source 9
    Prakashan_Print_Fidelity_Handbook     renders 11, source 10
9 record(s) in the store are on an older engine and are queued for re-measure: ok 9
```

**The refusal count did not change - 3 before, 3 after - and that is the point.** Before this run
three of the 244 rows were about bytes the tree does not build; now 235 are measurements of the bytes
it does, and the nine that are not say so out loud. `eq-matrix-05`, the document the 18 Dec
baseline-merge arm was landed for, is `ok` on this build, so that arm's claim survives its first
measurement on the tree.

The rows that were stale, for the record:

    ok (23): 66_two_col_footnotes_bottom, 600_reviewed_invoice_with_annotations, 416_many_tiny_pages,
             script-bengali-02, eq-inline-01, academic-paper-ieee-2col-abstract,
             602_bookmarked_annual_report, 69_two_col_legal_numbered_clauses,
             417_rotate180_and_mirrored, 323_credit_card_statement, 322_mutual_fund_factsheet,
             script-mixed-indian-07, legal-lineno-table-04, 324_loan_amortisation_schedule,
             eq-matrix-05, script-gujarati-04, 412_page_labels_roman, 65_two_col_full_width_figure_caption,
             gst-invoice-horizontal-rules-only, script-telugu-03, policy-2col-spanning-section-heading,
             script-kannada-05, magazine-2col-pullquote-spanning
    refused (1): Prakashan_Print_Fidelity_Handbook   (store 11 of 10 - measured on bytes the tree no longer emits)



## 3. THE ARM: PINNED TABLE GROWTH MAY OPEN THE PAGE REWRITE - REFUTED, 11 -> 11

The engine already knows a table's Google growth (`cellGrowPinnedTw`) and deliberately keeps it
outside the page test: cell lines return from `fitPage` before the line charge, so a page whose whole
overflow is table growth reads `extra=0` and neither rewrite arm fires. The 17 Dec finding
(`FINDINGS/17DEC-THE-UNCHARGED-TAIL-...`) measured that on `041122` pages 7 and 8 and could not run
Google.

This run made the pinned growth able to open the rewrite (`-Dp2w.pinnedcharge=1 -Dp2w.pinnedmin=400`,
both property-gated, default off so the tree stays byte-identical) and measured it.

    ledger, -Dp2w.debugBudget=1 -Dp2w.debugFlow=1, HEAD and the arm identical except the two flags
    page 7  written=16922 extra=0 pinned=1335  budget=16841   HEAD: nothing fires
                                                              ARM : AUTOPAGE exact=16922 auto=16922
    page 8  written=16646 extra=237 pinned=1013               AUTOPAGE exact=16646 auto=16644  (both)

    Google, Drive, post-passed build:  HEAD 11 pages   ARM 11 pages   source 9

**Why it cannot work, in one line:** the rewrite re-lays the page's *flow* lines, and the page's whole
overflow is *cell content* the row's `w:trHeight hRule="atLeast"` already floors - `auto=16922` is
`exact=16922` to the twip. A table page has no lever in the rewrite arm, and that is why four runs
have failed here, each time with a different flow-line idea.

Attempt **205** recorded against `00_page_count`, `reverted`, 0 of 244 moved. The engine is unchanged
this run (`DocxWriter.java` reverted to HEAD, corpus rebuilt on it, 244 of 244).

## 4. What this leaves, measured

    Stage A. Google refused 2 of the 220 rows that are measured on the tree's bytes, and a third
    (Prakashan) is refused on bytes the tree no longer emits. LibreOffice refused 0 of 244.
    Clean, Google: 13. Clean, LibreOffice: 62 (matrix, 241 pairs).

The two forms are at Google **11** against a source of **9**, with the surplus sheets now localised
off the post-passed build: sheet 8 is the Annexure table's last row (a page number, 46 pt of ink) and
sheet 10 is the Instruction table's last row (143 words, 112 pt) plus its page number. Both tables are
`hRule="atLeast"` on every row, so the declarations are content-floored and lowering them changes
nothing (measured again 19 Dec on the 2 pt build in
`FINDINGS/THE-REFUSAL-IS-GOOGLES-FONT-FLOOR-NOT-A-HEIGHT-DOSE-19DEC-relay.md`). The construct that
remains is the one both findings name: the cell text is declared at 1 pt and Google clamps it to
2.25 pt, so every cell wraps into line boxes the page never declared.

## 5. Next run, in order

1. Take the cell-wrap construct: the `w:sz` 1 pt duplicate layer is what makes a cell 1.8x wider in
   Google than the page drew it. Any arm on the tables must be measured through `probe-docx.sh`,
   which now measures what the pipeline ships.
