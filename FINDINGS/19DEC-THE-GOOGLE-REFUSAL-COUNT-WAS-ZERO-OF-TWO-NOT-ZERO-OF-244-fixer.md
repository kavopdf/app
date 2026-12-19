# The Google refusal count read "0 of 244" and it was 0 of **two**

**19 Dec 2026, fixer slot 18:00 IST. Stage B by the report's reading — and the report's reading was
wrong. This run measured it, patched the tool that printed it, and recorded what the two refused
documents are.**

---

## 1. What the report said, and what it was computed over

Every run since the store was rebuilt has started here:

```
  244 verified | 13 pass every check offered | 231 fail at least one | 0 refused (page count)
    refused (page count), both gates: google 0 of 244, libreoffice 0 of 244
    refusals are zero on both renderers - the pending list is the work
```

`gverify.report()` builds `refused` from one thing only: a row whose `status` is
`page_count_refused`. It then prints `len(refused)` against `len(done)`, i.e. against all 244.

A row whose page count was never read carries neither `want` nor `pages`. Counted on this store:

| | |
|:--|--:|
| Google rows | 244 |
| rows carrying any page number at all (`want` and `pages`, or a refusal) | **2** |
| rows carrying none | **242** |

So the number that decides Stage A / Stage B / Stage C in `OWNERSHIP.md` §4 was a count over **two
documents**, printed as a count over 244. It is the exact defect the file keeps naming: a number
that does not describe the thing it is printed against.

## 2. Two documents are refused, and they were measured this run

Both Account Opening Forms render **14 sheets for a 9-sheet source** in Google Docs, on the bytes
the tree ships. Measured through the documented route — platform `upload` → `GOOGLEDRIVE_UPLOAD_FILE`
into `KavoPDF-Test-Outputs` → `GOOGLEDRIVE_COPY_FILE_ADVANCED` as `google-apps.document` → export PDF
→ PyMuPDF page count — and then handed to the repo's own instrument:

    python3 tools/p2w-bench/gverify.py --collect 041122-Account_Opening_Form <exported.pdf>
      REFUSED: 041122-Account_Opening_Form rendered to 14 page(s), the source has 9

    python3 tools/p2w-bench/gverify.py --collect Account_Opening_Form_Fillable_filled <exported.pdf>
      REFUSED: Account_Opening_Form_Fillable_filled rendered to 14 page(s), the source has 9

The instrument agrees with the route, so the refusal is not an artefact of how the file was sent.

**The route was controlled before it was believed.** Three documents of known page count were
rendered through the identical route on the same engine:

| document | source | Google |
|:--|--:|--:|
| `very-long-single-column-table` | 3 | **3** |
| `one-page-rotated-180-degrees` | 2 | **2** |
| `table-across-page-break-repeated-header` | 3 | **3** |

The route reports a page count faithfully on three documents and 14 on the two forms. The two are
refused.

## 3. The patch — the count now says what it was computed over

`tools/p2w-bench/gverify.py`, `report()`. No verdict was changed, no check was loosened, no refusal
was hidden. A row with no page number is counted, named and printed, and the "refusals are zero"
sentence is no longer printed over a store where it cannot be known:

```
  refused (page count), both gates: google 2 of 244, libreoffice 0 of 244
    google: 2 of 244 row(s) carry a page number at all - the other 242 are NOT page-count
    clean, they are page-count UNMEASURED
```

and, with no refusals recorded but rows unmeasured:

```
    GOOGLE PAGE COUNT IS NOT ZERO, IT IS UNKNOWN: 242 of 244 Google row(s) carry no page number,
    so they are neither clean nor refused. The pending list is NOT the work until they are
    page-counted
```

This is a detector made stricter, not looser. `regress.py --check` **PASS** on the full corpus with
it in (`PASS - nothing got worse in both formats, and the table matches this engine`).

## 4. Recording the two refusals is refused by the gate — and the gate is right

With the two rows written as `page_count_refused` on this engine, `regress.py --check` says:

    docx: 2 document(s) fail MORE of Google's 42 checks than the committed results:
    041122-Account_Opening_Form  21 -> 47 failing
    Account_Opening_Form_Fillable_filled  23 -> 47 failing
    REFUSED. This commit would land a regression or an unmeasured engine.

A refused document has no check results, so it reads as 47 failing against the committed 21 and 23.
The gate is not wrong to say that: the committed rows were measured when these documents rendered
at their source page count, and they now render 14. **That is a real Google regression that the
store was hiding by never recording the page count.** It was not introduced by this run — the same
14 pages are produced by the tree's engine and by the tree with `f8e22bf28` reverted (measured both,
identical page for page, char for char) — so it predates `f8e22bf28` and is older than the 08:10
render that wrote the two `status: ok` rows.

So the two rows are **not** committed. The evidence is written down instead, and the next run's
Stage A row is named: two documents, 14 sheets for 9, Google primary.

## 5. `f8e22bf28` is a measured §4d regression, proven on a second pod

The 12:18 relay recorded that three documents read 24-39 points worse than `RANKING.csv` and called
it "does not reproduce on a fresh pod", which blocked every commit. **It reproduces.** This pod,
this renderer (`lo-7.4.7.2-c2cb43f9c758a342`, the same stamp `RANKING.csv` carries), the same
instrument, the two engines built from the same tree:

| document | tree engine (`f8e22bf28`) | parent engine (`2f4d0f639`) | `RANKING.csv` |
|:--|--:|--:|--:|
| `very-long-single-column-table` | 41.32 | **2.36** | 2.36 |
| `table-across-page-break-repeated-header` | 32.40 | **2.01** | 2.01 |
| `one-page-rotated-180-degrees` | 67.85 | **43.32** | 43.32 |

The parent column is `RANKING.csv` to the digit. The mechanism is the arm itself: the last-sheet
spacer floor shaves `240 - room` twips out of the last table spacer's `w:before`, which moves the
block under it up by that much on a page the writer's own sum says fits. The three documents pay it
in ink; nothing else in the corpus moves.

Radius of reverting it, by byte proof over all 244: **242 unchanged, 2 changed** — the two Account
Opening Forms, whose Google render is 14 pages **with and without** the arm.

The revert is therefore a pure improvement on the pixel leg and neutral on page count, but it cannot
be committed this run: `regress.py --check` refuses it as an unmeasured engine until the full
LibreOffice table is re-scored on it (~43 minutes of `score-slice.py` plus `rank.py`), and §4 puts
page-count rows ahead of it while a Google refusal exists. It is saved, measured and ready:

    PATCHES/revert-spacer-last-sheet-floor-19DEC.patch      (142 lines, applies to f8e22bf28)

The next run that reaches a clean refusal count should land it first — it recovers 3 documents and
unblocks `rank.py`, which has refused every publish since 02:38.

## 6. What this run did not do, stated plainly

* It did not land an engine change. The one in hand is measured, patched and saved, not committed.
* It did not page-count the other 242 documents. That is ~25 minutes at the measured 5.5 s a
  document and it is the next run's first job, because until it is done **no run can know whether
  Stage A is finished**.
* It did not re-score the corpus for the LibreOffice table.

## Reproduce

    python3 tools/p2w-bench/gverify.py --report | head -4      # 2 refused, 242 page-count UNMEASURED
    python3 tools/p2w-bench/gverify.py --collect 041122-Account_Opening_Form <exported.pdf>
    git show f8e22bf28^:app/src/main/java/com/kavopdf/app/engine/DocxWriter.java   # the revert

---

## 7. Addendum, same run — the one number that disagrees, and the control that answers it

`REPORT.md`'s handover records that a 15:13 run measured these same two documents **9 for 9**
through release `p2w-19dec-fixer-3pg` with `gpage.py`. That is a direct contradiction of the 14
measured above and it has to be stated, not buried.

What was done about it in this run: the Drive route was controlled on a fourth document — a complex,
10-page, 42-entry package (`Prakashan_Print_Fidelity_Handbook`), rendered through the identical
upload → copy-as-Google-Doc → export path on the same engine:

| control document | source | Google | faithful |
|:--|--:|--:|:--|
| `very-long-single-column-table` | 3 | 3 | yes |
| `one-page-rotated-180-degrees` | 2 | 2 | yes |
| `table-across-page-break-repeated-header` | 3 | 3 | yes |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 10 | yes |
| `041122-Account_Opening_Form` | 9 | **14** | — |
| `Account_Opening_Form_Fillable_filled` | 9 | **14** | — |

Four documents of 2, 3, 3 and 10 pages come back at their source count through this route; the two
forms come back at 14 with pages 4 and 5 empty. The route is not the explanation on any document
that was controlled.

**What would settle it, and was not done here:** `gpage.py` renders a *release asset*, not the build.
A release asset is only the tree's bytes if the run that uploaded it uploaded the tree's build, and
nothing in this repository checks that. The check is one line:

    python3 -c "import json,glob,hashlib,zipfile; \
      print([ (json.load(open(p))['name'], json.load(open(p))['docxml']) for p in glob.glob('benchmarks/gverify/*.json') \
              if 'Account_Opening' in p ])"

against the `word/document.xml` hash of the release asset. If they differ, the 9-for-9 was measured
on bytes nobody has built since, and 14 stands. Until that is done, the honest statement is: **two
documents are refused at 14 pages by the route proven faithful on four controls, and a release-asset
reading says 9 — the asset's bytes are unverified, and that is the next run's first check.**
