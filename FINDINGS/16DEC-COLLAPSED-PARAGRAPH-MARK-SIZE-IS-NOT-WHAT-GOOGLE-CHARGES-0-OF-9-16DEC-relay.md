# THE COLLAPSED-PARAGRAPH MARK SIZE IS NOT WHAT GOOGLE CHARGES — 0 OF 9, MEASURED ON ALL NINE

**16 Dec 2026, relay slot (`:10`), claimed 23:19 IST. Stage A. Engine in the tree at the start and at
the end: `19282927258e6ed6`.** Nothing landed. One arm built, converted and measured through Google
Docs on all nine refusals; it cleared none, so it was reverted. Three instrument defects found on the
way were fixed and are described in §6.

The pod was **COLD** at claim: no corpus, no JDK, no engine classes, and `gverify.py --report` read
`8 verified | 0 pass every check | 8 refused` against 244 rows, because 236 of the 244 verdicts could
not be compared to the engine in the tree. OWNERSHIP §4b makes re-measuring the corpus the only work
in that state, so that came first.

---

## 0. Getting the measurement current, which is what the run actually bought

| step | tool | what it printed |
|---|---|---|
| corpus | `bash tools/p2w-bench/corpus-fetch.sh` | `corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing` |
| JDK | `bash tools/p2w-bench/jdk-fetch.sh` | `java at /scratch/work/.p2w-jdk/jdk/bin/java` |
| engine | `bash tools/p2w-bench/build-engine.sh` | `engine built - ConvertAll ready (7s)` |
| corpus build | `corpus-convert.py --ensure -j 4` | `244 converted in 1.6 min (4 workers) - cached for engine 19282927258e6ed6` |
| Google leg | `gverify.py --report` | `244 verified \| 13 pass every check offered \| 222 fail at least one \| 9 refused (page count)` |
| | | `current against the engine in the tree (19282927258e6ed6): google 244 of 244, libreoffice 244 of 244` |
| both legs | `pagecount.py` | `Google refused 9, LibreOffice refused 0, refused by both 0, Google-only 9` |

**8 of those 244 Google rows are not the tree's document.** They are the scanned set
(`hand-note-plain-02`, `hand-note-mixed-03`, `hand-note-ruled-01`, `hand-note-stamp-04`,
`scan-form-clean-05`, `scan-form-shadow-06`, `scan-receipt-07`, `scan-tilted-08`): this build emits
`word/document.xml` = `2578c1fe0dd6…` for six of them and a per-document hash for the other two, while
the store carries a different body hash for each. They carry the tree's **engine** stamp, so
`gverify.py` counts them current; they do not carry the tree's **bytes**, so they were not
re-measured. 236 of 244 are byte-identical to the tree's document. §6.3 is the check that now says
this out loud instead of hiding it behind one engine name.

---

## 1. The arm — what was built

The engine collapses a paragraph it does not want to occupy a line with
`w:spacing w:line="1" w:lineRule="exact"`. LibreOffice and Word honour `exact` and give the paragraph
one twip. The engine's own comments say Google does **not** implement `exact`
(`DocxWriter.java:185`, `:290`, `:2383`), and that is why most of its emission sites also write
`<w:rPr><w:sz w:val="2"/></w:rPr>` **inside `w:pPr`** — the paragraph mark at 1 pt, giving a 0.83 pt
line (`:1981`, `:5106`, `:3444`).

Two sites did not: `cellParaXml` (`:10403`) and the string cell path (`:10098`), both of which emit
the collapsed spacing and no mark size. Measured on the tree build, corpus-wide:

    1062 collapsed paragraphs carry NO paragraph-mark size, across 139 documents
    1304 collapsed paragraphs carry it
    the bad ones are ONE shape: <w:pStyle w:val="TableText"/> + the collapsed spacing, nothing else

The arm, `paraMarkOnePt`, is one pass over the finished body: any `w:pPr` containing
`w:line="1" w:lineRule="exact"` and no `w:rPr` gets `<w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr>`
inserted (before `w:sectPr` where one is present, because `rPr` precedes `sectPr` in the schema's pPr
child order). It touches the paragraph mark only, never a run's own `w:rPr`, so no glyph can move.

**Why it looked right.** The arithmetic matched the surplus almost exactly:

| document | bad collapsed paragraphs | 13.2 pt each | surplus block Google draws on the last sheet | refusal |
|---|---:|---:|---:|---|
| `eq-matrix-05` | 38 | 502 pt | 531.86 pt | 1 → 2 |
| `041122-Account_Opening_Form` | 172 | 2270 pt = 2.9 A4 sheets | +3 sheets | 9 → 12 |
| `Account_Opening_Form_Fillable_filled` | 194 | 2561 pt = 3.3 A4 sheets | +3 sheets | 9 → 12 |

Built: engine `921a8c9819f06ce9`, `53 of 244` `word/document.xml` changed, corpus reconverted in
1.6 min. Seven of the nine refusals were among the 53; `price-list-right-aligned-amounts` and
`script-devanagari-heavy-08` were untouched by it.

## 2. The measurement — 0 of 9, all nine, through Google Docs

`gpage.py --tag p2w-parmark16dec-relay --suffix pm16r`, every asset published on that release so each
count is attributable to bytes, each Drive copy deleted in `finally`.

| document | source | HEAD | arm | verdict |
|---|---:|---:|---:|---|
| `041122-Account_Opening_Form` | 9 | 12 | **12** | not cleared |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 | **12** | not cleared |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 12 | **12** | not cleared |
| `eq-matrix-05` | 1 | 2 | **2** | not cleared |
| `itr-computation-with-slab-table` | 1 | 2 | **2** | not cleared |
| `300_prescription_rx` | 1 | 2 | **2** | not cleared |
| `330_cad_drawing_sheet` | 1 | 2 | **2** | not cleared |
| `price-list-right-aligned-amounts` | 1 | 2 | **2** | not cleared (untouched by the arm) |
| `script-devanagari-heavy-08` | 1 | 2 | **2** | not cleared (untouched by the arm) |

Google refused **9 → 9**. `041122` lost 172 paragraph-mark line boxes and did not lose a sheet; it did
not lose a single sheet across 577 inserted mark sizes.

## 3. What that proves, and it is worth more than the arm

**Google already collapses an empty paragraph.** It does not charge the paragraph mark's font size for
a paragraph whose only content is the mark. So:

* the 531.86 pt surplus block on `eq-matrix-05` is **not** its 38 empty paragraphs;
* the +3 sheets on `041122` and `Fillable` are **not** their 172 and 194 empty paragraphs;
* the whole family "a collapsed paragraph costs Google a line because the mark inherits the document
  default" is closed, and the two call sites that omit the mark size are **not** a page-count defect.

That removes the last cheap explanation for the two 9-sheet forms, which no arm in this repository has
ever moved: `041122` and `Fillable` have been 12 in Google through every construct measured in
`FINDINGS/`, and their three surplus sheets are now known not to be their empty paragraphs.

## 4. Why it was reverted and not landed

A change that moves 53 documents' bytes and clears nothing is a change with a risk and no measurement
behind it. Reverted: engine back to `19282927258e6ed6`, corpus reconverted,
`corpus-convert.py --status` reads `cache verified: 12 of 12 sampled documents are byte-identical to a
fresh conversion`, `regress.py --check` reads **PASS** on the full corpus (`161 document(s) frozen`,
`txt: no document worse than baseline`, `3 movement(s), every one justified`, `google-safe: no
construct Google ignores has spread`).

Attempt 90 recorded against `00_page_count`, `reverted`, 0 of 9 moved.

## 5. Where the next arm should look

The two 9-sheet forms and the 10-sheet handbook are 5 of the 9 refusals and they are the only
multi-sheet ones. Every construct measured in this repository is scoped to a one-sheet source
(`autoScopeOk()`, `DocxWriter.java:288`) precisely because the auto construct made `041122` 12 → 13.
So the multi-sheet refusals have no live arm at all. That is where the count is stuck, and it is
worth more than a tenth one-sheet arm: `041122` + `Fillable` + `Prakashan` is 5 of 9.

## 6. Three instrument defects found and fixed in this run

### 6.1 `pagecount.py` called all nine refusals STALE

`stale` was set whenever a record's `engine` field differed from the tree engine. All nine carry
`7cef7b3b4a2da27c`. But `300_prescription_rx`'s record carries `docxml`
`a553f8f6e3cd2c6a…`, and `sha256(word/document.xml)` of the tree build of that document is
`a553f8f6e3cd2c6a…` — byte-identical, same document, same render. `gverify.py --report` already
states this rule ("the rest are current because their word/document.xml is the hash this build
emits"); the table was contradicting it and telling every run to re-measure nine documents it had
already measured. Now `body_matches()` reads the corpus stamp's per-document body hash, and the flag
stays when the body genuinely differs.

### 6.2 `attempt.py` could not record the row HARD RULE 0 orders

`attempt.py` has had a page-count exemption since 15 Dec, and it lifted only the attempt-count gate.
`_allowed` is built from the queue's document names plus the class each document maps to, and that
mapping skips any class whose attempts are spent — which is `00_page_count`. So a run that obeyed
HARD RULE 0 got *"admitted (OWNERSHIP.md 4.1)"* and then, on the next line, *"refused: PENDING FIRST —
57 row(s) in the queue and '00_page_count' is not one of them"*. Measured this run. The exemption now
also admits the class name itself, as narrowly as before: page-count only, only while a refusal
stands, and inert once both counts read zero.

### 6.3 `report.py` counted a store's `engine` stamps and called two a sum across builds

It read `2 engines: 7cef7b3b4a2da27c=236, 19282927258e6ed6=8` and raised a self-check disagreement on
both legs, on the same day `gverify.py` said `google 244 of 244, libreoffice 244 of 244`. It now counts
the split over the rows that are **not** the tree's document (body hash from the corpus stamp) and
reports the count that are. On the current store that reads `1 engine over the 8 row(s) that are not
this tree's document` — the scanned set of §0, which is the honest number and which the old row hid
behind an engine name.
