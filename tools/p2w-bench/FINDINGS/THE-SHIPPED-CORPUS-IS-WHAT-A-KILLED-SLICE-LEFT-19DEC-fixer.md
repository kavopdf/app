# The shipped corpus is whatever a killed slice left behind

19 Dec 2026, fixer run that claimed at 08:00 IST. Row: `page-count:041122-Account_Opening_Form`
(STAGE A — Google refused 3, LibreOffice refused 0).

This run set out to land the trailing-spacer arm the 19 Dec relay measured. It did not land it, and
the reason is a defect nobody was looking for: **a conversion slice that is killed between the child
JVM and the parent's merge leaves a `.docx` that no later run ever revisits.** The corpus that ships,
and the corpus the Google store is measured on, were two different sets of bytes.

Every number below was produced in this run, on this pod, through the documented routes. Nothing is
quoted from an earlier report.

## 1. What was true at the start

    gverify.py --report   : 244 verified, 13 pass every check, 3 refused (page count)
                            google 3 of 244 refused, libreoffice 0 of 244 refused
    pending.py            : 203 rows, of which the legal row is 00_page_count (3 documents)
    classpick.py          : "STAGE A ... the only legal row is 00_page_count [page-count]"

The three refusals: `041122-Account_Opening_Form` (12 for 9), `Account_Opening_Form_Fillable_filled`
(12 for 9), `Prakashan_Print_Fidelity_Handbook` (11 for 10).

## 2. The spacer arm, measured in Google on the bytes the corpus actually ships

`PATCHES/spacer-last-sheet-floor-19DEC.patch` was applied, the engine compiled, the corpus rebuilt
through `corpus-slice.py`, and each document exported from Google Docs to PDF and counted.

| document | HEAD corpus build | patched corpus build | LibreOffice |
|:--|--:|--:|--:|
| `041122-Account_Opening_Form` | **12** pages | **11** pages | 9 -> 9 |
| `Account_Opening_Form_Fillable_filled` | **12** pages | **11** pages | 9 -> 9 |

Both exports are Drive Docs kept in the verify subfolder (`__probe-c793d251` = 12 pages,
`__probe-6cc441f2` = 11 pages, `__probe-b99d63a1` = 11 pages), exported today and counted with
PyMuPDF. The spacer the arm shaves is `w:before=1819 -> 1668` on the document's last sheet.

**Blast radius, proved rather than estimated.** The 25 documents whose bytes differ from the store's
recorded `docxml` were rebuilt twice — once with the engine at HEAD, once with the arm applied — and
compared entry by entry:

    patch changes 2 of 25: ['041122-Account_Opening_Form', 'Account_Opening_Form_Fillable_filled']

`grestamp.py --prove out-head-merged out --from 4c4ab5349244b4f2` says the same thing over the whole
corpus: **unchanged 242, changed 2, missing 0.**

So the arm is real, narrow and measured. It is **not landed**, for the reason in §4.

## 3. The defect: a killed slice ships a half-converted document

`corpus-convert.py:convert_shard()` runs the conversion in a child JVM and then merges the
anchorShape carriers **in the parent, after the child returns** (`corpus-convert.py:821`). When the
290 s call limit kills the parent between those two moments:

* the `.docx` is already on disk with its carriers unfolded;
* its `.txt` is already newer than the newest engine source, so `--force` treats it as done;
* the per-document key is written, so every later slice skips it.

Measured on `041122-Account_Opening_Form`, same engine, same source PDF, two conversion routes:

| route | carrier paragraphs | `word/document.xml` | Google pages |
|:--|--:|:--|--:|
| `ConvertOne` / bare `ConvertAll` (no merge) | **200** | `15b405aa` | **14** |
| `corpus-slice --only` (merge applied) | **21** | `eb49bacc` | **12** |

`eb49bacc` is the hash the Google store's verdict for this document carries. So the store's 12 was
measured on the merged bytes, and a full `--force` rebuild of the corpus produced the unmerged 14 —
**the pipeline's own build was two pages worse than the number it reports.**

The merge itself is correct and cheap: called by hand on the unmerged file it folds 179 carriers and
produces `eb49bacc` exactly.

How many documents were in this state on this pod: **5**, found by the new heal sweep —

    041122-Account_Opening_Form                (fixed by --only, before the sweep existed)
    14_stamp_chars_positioned_td               1 carrier
    66_two_col_footnotes_bottom                7
    magazine-2col-pullquote-spanning          37
    table-with-rotated-header                 10
    65_two_col_full_width_figure_caption      24   (found by the sweep on the next rebuild)

## 4. Why the spacer arm is a finding and not a landed patch

With the arm applied the table was re-derived on this engine, and `regress.py --check` refused:

    debt ratchet: 9 document(s) move the debt and are NOT justified in this commit
      66_two_col_footnotes_bottom         JOINED   13.03 -> 78.06
      69_two_col_legal_numbered_clauses   JOINED    2.53 -> 17.71
      eq-inline-01                        DEEPENED  6.16 -> 38.86
      gst-invoice-horizontal-rules-only   JOINED    6.72 -> 46.21
      legal-lineno-table-04               JOINED    0.00 -> 1.58
      magazine-2col-pullquote-spanning    JOINED    3.49 -> 12.72
      policy-2col-spanning-section-heading JOINED   5.37 -> 6.38
      script-kannada-05                   DEEPENED  8.47 -> 8.97
      script-mixed-indian-07              DEEPENED  6.39 -> 13.37

Those nine are **not** the arm's doing — `grestamp --prove` says the arm moves 2 documents and none of
these is one of them. Their bytes are identical to HEAD's (`66_two_col_footnotes_bottom` is
`6d3b9096` in `out`, `out-patched` and `out-head-merged` alike, 1772 characters of `w:t` in all
three). What moved is the **table**: `benchmarks/RANKING.csv` was committed with numbers that the
store on this pod does not reproduce for those nine documents, and `rank.py` rewrites the whole table
from the store. `66_two_col_footnotes_bottom`'s committed row reads `share5 7.7, text_recall 85.53`;
the store's row for the same bytes reads `share5 78.06, text_recall 73.71`.

Freezing that debt upward to land a two-document page-count arm would be exactly the trade
`OWNERSHIP.md` §5 forbids. So the arm is recorded here with its measurement and left in
`PATCHES/spacer-last-sheet-floor-19DEC.patch`, and `RANKING.csv` was restored to the committed table
rather than rewritten.

**What the next run must resolve first:** why the store and the committed table disagree on those nine
documents for identical bytes. Until that is answered, no engine change can pass the ratchet, because
any change that re-derives the table drags those nine over it.

## 5. What landed

`tools/p2w-bench/corpus-slice.py` — `heal_carriers()`: at the start of every slice, fold the
anchorShape carriers of any `.docx` in the cache that still has them, and say which and how many. The
merge is idempotent (`folded == 0` on a clean document), so the sweep costs a zip read per document
and heals a previous run's kill before this run measures anything. It caught
`65_two_col_full_width_figure_caption` on the very next rebuild, which is the proof that the state
recurs and that nothing else was going to fix it.

Measured: 5 documents healed on this pod, 79 carriers folded in total, no document's text changed
(1772 characters before and after on the one checked line by line), `regress.py --check` PASS at the
HEAD engine, and no engine source touched by this commit.

## 6. The other two refusals

`Prakashan_Print_Fidelity_Handbook` is not a page-count row. A sub-agent measured it this run: 349
page-anchored, behind-text floating text boxes carry **12,023 of the document's 22,495 characters**
(53 %), and deleting them leaves 11,075 characters in LibreOffice against Google's 11,693. Google's
import keeps essentially exactly the text that survives when the floating boxes are deleted. That is a
construct Google does not honour, which `OWNERSHIP.md` §5 forbids outright. Full write-up:
`PRAKASHAN-TEXT-LOSS-DIAGNOSIS.md` (returned by the sub-agent this run).

Two numbers in the record for Prakashan do not reproduce from the shipped bytes: the finding quotes
29,331 characters for our `.docx` (measurable: 22,495) and the store's verdict carries
`docxml e26d74a2` while the shipped `.docx` hashes `204573ac`. Both should be corrected before any
further arm quotes either.
