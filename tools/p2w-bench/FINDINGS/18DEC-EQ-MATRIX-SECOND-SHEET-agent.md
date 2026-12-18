# 18DEC — eq-matrix-05's second sheet is the PINNED-TEXT-BOX CARRIER PARAGRAPH (and no general change to it clears the sheet)

Run: 18 Dec 2026, agent, read-only on `kavopdf/app` (`git status` clean at the end; no commit, no engine change
landed). Engine measured: **4c4ab5349244b4f2** (`regress.engine_fingerprint("docx")` on the tree, printed below).
Google measured through `tools/p2w-bench/gpage.py` against release tags I created; every page count in this file is
`gpage.py`'s, and the provenance hash it records for each asset was checked against the .docx I built
(`docx_content_sha256` == my file, all 10 measurements).

---

## 1. Bottom line

**The construct.** Every page-anchored text box is written as **its own top-level paragraph** —
`<w:p><w:pPr><w:spacing … w:line="1" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr></w:pPr><w:r><w:drawing>…`
— whose **run carries no `w:rPr` at all**. The paragraph mark is 1 pt (sz=2), so the writer declares 24 tw
(1.2 pt) for it and its Google model charges 1.18 em *of the mark* (~1.2 pt). The **run** inherits
`docDefaults` = **Calibri 11 pt**, and Google bills the run's own line box.

**Measured:** Google lays each of these carriers at **13.44 pt** — exactly, over 16 consecutive gaps on page 1
(457.8, 471.2, 484.6, 498.1, 511.5, 524.9, 538.3, 551.8, 565.2, 578.6, 592.1, 605.5, 618.9, 632.3, 645.8, 659.2,
672.6) and 16 more on page 2 (404.2 … 619.0). eq-matrix-05 has **36** of them on a one-page source:
**36 × 13.44 = 483.8 pt of Google flow for 43.2 pt declared — 440.6 pt the writer does not charge, 34 % of the
page's whole Google flow.**

**Code site.** `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`

| site | lines | what it writes |
|---|---|---|
| `anchorShape(…)` — the pinned-text-box emitter (the one that writes `name="KavoPDF text N"`) | **8487–8499** (`StringBuilder out = ctx.inColumn ? … : sb;` then `out.append("<w:p><w:pPr>…` … `.append("<w:r><w:drawing>")`) | one paragraph per box; run with no `rPr` |
| `SHAPE_PARA_PPR` + `shapeRun(…)` | **5315–5319**, **5371** | the same carrier construct for page-anchored shapes |
| `anchoredPicture(…)` | **4997–4999** | the same carrier construct for placed pictures |

**The answer to "can a general change clear it": NO — not this construct, and not any other single one.**
The general change to this construct is real, safe and large: **arm2** (write all of a page's boxes as runs in
**one** carrier paragraph instead of one paragraph each) removes **455.6 pt** of Google flow, measured
(1297.6 → 842.0 pt), i.e. 35 % of the page. It is also provably harmless to `300_prescription_rx`, whose .docx it
leaves **byte-identical** (content sha `4b14695f1e9d2ad3…`, same as the base build). But **eq-matrix-05 still renders
2 pages on Google**, because the page's Google floor after that change is **842.0 pt against a 759.45 pt sheet —
82.6 pt short** — and the residue is not writer overhead, it is the two tables' own line boxes.

`300_prescription_rx`: **1 page on every arm** (base, arm1, arm2, arm3) — it was never refused and never moved.

---

## 2. The Google measurements (all from `gpage.py`, 18 Dec)

| build | what changed | eq-matrix-05 | 300_prescription_rx | eq-matrix-05 Google flow | over the 759.45 pt sheet | LibreOffice |
|---|---|---|---|---|---|---|
| base (`4c4ab53`) | — | **2** | **1** | 1297.6 pt | **+538.2 pt** | 1 page |
| arm1 | carrier **run** gets `w:sz=2` | **2** | **1** | 899.3 pt | +139.9 pt | 1 page |
| arm2 | **one carrier paragraph per page** | **2** | **1** | 842.0 pt | **+82.6 pt** | 1 page |
| arm3 | arm2 + arm1 | **2** | **1** | 841.7 pt | +82.3 pt | 1 page |

"Google flow" = for each page, the lowest ink bottom minus the 82.45 pt top margin, summed over pages, from the
PDF Google itself exported (`/scratch/work/gpage-<arm>-eq-matrix-05.pdf`). It is Google's own geometry, not a model.
LibreOffice page counts are `soffice --headless --convert-to pdf` on the same .docx.

Sheet geometry, from the .docx's own `sectPr`: `pgSz h=16838 tw` = 841.9 pt, `pgMar top=1649 tw` = 82.45 pt,
`bottom=0` → **759.45 pt usable**.

The base numbers agree with the store: `benchmarks/gverify/eq-matrix-05.json` says pages 2, want 1;
`300_prescription_rx.json` says ok. My build reproduces both.

---

## 3. The construct in the file (base build, `word/document.xml`)

35 such paragraphs (plus one box hoisted into a cell) — verbatim, one of them:

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/>
  <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="0" w:after="0"
             w:line="1" w:lineRule="exact"/>
  <w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr></w:pPr>
  <w:r><w:drawing><wp:anchor … behindDoc="1" … relativeHeight="251658241">
     <wp:positionH relativeFrom="page"><wp:posOffset>3524847</wp:posOffset></wp:positionH>
     <wp:positionV relativeFrom="page"><wp:posOffset>2437228</wp:posOffset></wp:positionV>
     <wp:extent cx="289842" cy="159327"/><wp:wrapNone/> … <wps:txbx>…</wps:txbx>
  </wp:anchor></w:drawing></w:r></w:p>
```

The box is anchored to the **paper** (`relativeFrom="page"`, `wrapNone`), so the paragraph buys nothing
positionally — and Google charges it a full 11 pt Calibri line box anyway. `pgcensus.py` on the base build:
`60 blocks, 46778 declared tw (2338.9 pt)`, of which 35 blocks are `24 tw DRAW,SZ2`.

The writer knows half of this already — `shapeRun()`'s comment says "Google Docs charges that overhead once per
shape: … it bills the paragraph the line box of its own `sz=2` run — about 0.83 pt". **That number is wrong by
16×**: Google bills the **run's** box (11 pt inherited → 13.44 pt), not the mark's (1 pt). That is why the model
reports `AUTOPAGE exact=8447 google=13007 … auto=8324` and then `AUTOPAGE ABANDONED - the rewrite paid nothing`:
it believes the page has 650 pt of Google flow against an 842 pt budget, when Google measures 1297.6 pt.

```
BUDGET written=8447 flow=8425 extra=4560 pinned=3904 cellGrow=3904 budget=16836
CELLGAP grow=3904 paid=0 written=8447 extra=4560 budget=16836
AUTOPAGE exact=8447 google=13007 extra=4560 budget=16836 auto=8324
AUTOPAGE ABANDONED - the rewrite paid nothing
AUTOPAGE-FINAL spacing=6798
FLOW page=1 flowTw=8425 budgetTw=16836 overTw=-8411
```

---

## 4. The arms

Each arm is a scratch copy of the tree (`/scratch/work/arm1|arm2|arm3`, the clone itself never edited), one
release of its own, and `gpage.py`'s page count + export.

### arm1 — give the carrier's run the mark's size (BUILT, MEASURED, REFUTED as sufficient)
Patch: the three page-anchored run openers (4999 `anchoredPicture`, 5371 `shapeRun`, 8490 `anchorShape`) become
`"<w:r><w:rPr><w:sz w:val=\"2\"/><w:szCs w:val=\"2\"/></w:rPr><w:drawing>"` (3 sites).
Result: Google 2 pages (**unchanged**), flow 1297.6 → **899.3 pt (−398.3)**. Each carrier drops from 13.44 pt to
~2.9 pt: page 1's run of separate carrier blocks collapses into one block of 16 lines, 449.0…495.2 (pymupdf merges
consecutive one-glyph blocks, so the block count is not the carrier count — the pitch is the measurement). 300_rx 1 page.
So the *mechanism* is confirmed — the run's box is what Google bills — but it does not reach one sheet.

### arm2 — one carrier paragraph per page (BUILT, MEASURED, REFUTED as sufficient — but it is the right change)
Patch (`anchorShape`): the box is always built in a scratch buffer, and at **body level** its run is appended to
`ctx.shapeCarrier` with **no paragraph written at all**; a cell (`ctx.inColumn`) keeps its empty one-twip paragraph
because the row height is measured from it. This is exactly the rule `shapeRun()` already follows for every other
page-anchored shape (`pageBody`, 3690–3762).
Result: Google 2 pages, flow 1297.6 → **842.0 pt (−455.6**, against the 470.4 pt the 35 coalesced carriers account
for — 97 % of the predicted saving). Top-level blocks 60 → 25. LibreOffice 1 page. 300_rx 1 page, and its .docx is
**byte-identical to the base build** — the change cannot move that document at all.

### arm3 — arm2 + arm1 (BUILT, MEASURED, REFUTED)
Result: Google 2 pages, flow **841.7 pt** (−0.3 pt over arm2, exactly as expected: only one carrier paragraph is
left, so the run size can only buy one line box). Confirms the accounting.

### Already refuted before this run (not re-run here)
`-Dp2w.lineRule=auto` (+scope/box variants) clears eq-matrix-05 and creates 6 refusals; anchor stripping on 041122;
vector coalescing deleting radio buttons; the carrier removal losing content; the Prakashan row-ink dedupe moving
nothing. Nothing in this run contradicts any of them, and the `auto` result is now explained: `auto` is the only
lever that makes the writer **declare** Google's line box on every line, so the model finally sees the 842 pt floor
and pays for it — and every page tuned against the hairline model then overflows.

---

## 5. Why the residue cannot be paid (the 82.6 pt)

After arm2 the page's remaining charges are all glyph line boxes, and the biggest is the two tables:

| block | Google (measured, arm2 export) | declared (`w:trHeight` sum) |
|---|---|---|
| table 0 (7 rows, 9 cols) | 141 pt (600.9 … 741.9) | 39.05 pt |
| table 1 (4 rows, 8 cols) | 117 pt (807.4 → p2 188.0) | 26.20 pt |
| **both** | **258 pt** | **65.25 pt** |

Every cell holds **one paragraph per matrix fragment**, written `w:line="13"`/`"45"`/`"50"`/`"59"`/`"262"`
`lineRule="exact"` with **10.5 pt runs (sz=21)**. A renderer that honours `exact` bills 0.65 pt for a fragment; Google
bills the run's box, ~12.8 pt, **per paragraph**. A row the PDF draws 6.55 pt tall (trHeight 131 tw) cannot hold a
10.5 pt line in Google at all. The engine already charges this growth (`cellGrow=3904 tw` = 195.2 pt, against the
measured 192.8 pt excess) — so it is *known*, not *free*, and it is **not removable**: the only lever left is the
size of the visible glyphs (a 10.5 pt run shrunk to fit a 6.55 pt row is a typographic decision for one document).

The same is true of the 20 flow paragraphs, which declare `w:line="13"` (0.65 pt) and carry 11–14 pt runs: Google
bills ~12.8–17 pt each. That charge is inside the engine's `extra=4560 tw` (228 pt) and is a floor, not an overhead.

**Therefore: eq-matrix-05's one-page source cannot be honoured on a Google sheet by any writer change that leaves
the glyphs where they are.** The page needs 842 pt of line boxes on a 759.45 pt sheet. The only construct that was
genuinely over-charged by the writer — the box carrier, 483.8 pt of it — has been measured down to its floor
(13.4 pt) and the sheet is still 82.6 pt short. Clearing it requires either the `auto` ladder (which the tree has
already measured as a 6-document regression) or a smaller type size / a page-level scale, which is a document
decision, not a general rule.

---

## 6. What I did not measure, and one thing that does not reconcile

* **Not the full corpus.** Four documents were rendered on Google in this run (eq-matrix-05, 300_prescription_rx,
  Prakashan_Print_Fidelity_Handbook, 041122-Account_Opening_Form). `regress.py --check` on 244 was **not** run —
  I am read-only here and no change was landed, so there is nothing to gate. Any landing of arm2 must run it.
* **The two multi-page refusals are not comparable to the store on this pod, and that is a finding of its own.**
  My base build renders **Prakashan 19 pages** and **041122 14 pages** on Google, where the store
  (`benchmarks/gverify/*.json`) records **11** and **12** on the same engine fingerprint `4c4ab5349244b4f2`.
  The document bodies differ: the store's Prakashan `docxml` is `e26d74a2…`, mine is `deff649e…`, and my build is
  deterministic (two `ConvertOne` runs, identical hash) and identical to `ConvertAll`'s output (4,283,208 bytes both
  ways). All ten pages of that PDF have a text layer, so it is not the OCR sidecar. **I could not explain it, so I
  do not use those absolute numbers** — only the direction within my own build: base 19 → arm2 13 → arm3 12 for
  Prakashan, and base 14 → arm3 11 for 041122. On my build arm2/arm3 make both **better**, never worse.
* `Account_Opening_Form_Fillable_filled` was not measured this run.

---

## 7. Provenance

Releases created on `kavopdf/app` (the path `gpage.py` requires; no commit, no branch, no file in the repo):

| tag | assets |
|---|---|
| `p2w-eqmatrix-18dec-agent` | base eq-matrix-05, base 300_prescription_rx |
| `p2w-eqmatrix-18dec-arm1` | arm1 eq-matrix-05, arm1 300_prescription_rx |
| `p2w-eqmatrix-18dec-arm2` | arm2 eq-matrix-05, arm2 300_prescription_rx |
| `p2w-eqmatrix-18dec-arm3` | arm3 eq-matrix-05, 300_prescription_rx, Prakashan, 041122 |
| `p2w-eqmatrix-18dec-base2` | base Prakashan, base 041122 |
| `p2w-eqmatrix-18dec-arm2b` | arm2 Prakashan, arm2 041122 |

`gpage.py`'s provenance files (`/scratch/work/g-<arm>.json.provenance.json`) record
`docx_content_sha256`; every one was re-computed from my local .docx and matched:

```
base   eq-matrix-05                             pages=2  content_sha=7dd57862a9fdc6ac…
base   300_prescription_rx                      pages=1  content_sha=4b14695f1e9d2ad3…
arm1   eq-matrix-05                             pages=2  content_sha=5e961b93c540b31a…
arm1   300_prescription_rx                      pages=1  content_sha=798a991aa2110a84…
arm2   eq-matrix-05                             pages=2  content_sha=63a4f4c431a00c49…
arm2   300_prescription_rx                      pages=1  content_sha=4b14695f1e9d2ad3…   <- identical to base
arm3   eq-matrix-05                             pages=2  content_sha=4e9da0a4af95f4ef…
arm3   300_prescription_rx                      pages=1  content_sha=798a991aa2110a84…
arm3   Prakashan_Print_Fidelity_Handbook        pages=12 content_sha=04b79159732f0cbe…
arm3   041122-Account_Opening_Form              pages=11 content_sha=11a484e3c3a46e43…
```

Exports kept: `/scratch/work/gpage-<arm>-<stem>.pdf`. Engine logs: `/scratch/work/dbg/eqm.log`.
Census: `python3 tools/p2w-bench/pgcensus.py <docx> --pages`.

## 8. What I would do with this

1. Land **arm2** on its own merits, not as a page-count fix for eq-matrix-05: it is the same rule `shapeRun()`
   already follows, it removes 455.6 pt of Google flow from a 36-box page, it leaves 300_prescription_rx
   byte-identical, and on my build it improves Prakashan and 041122. Gate it on the full 244 (`regress.py --check`)
   plus a Google sweep of the 4 refused documents before and after.
2. Fix the model, not the emission, next: `shapeRun()`'s comment ("about 0.83 pt") and the mark-based charge are
   what let a page hold 1297.6 pt of Google flow believing it holds 650. A carrier that is correctly charged would
   let the existing AUTOPAGE/shave ladder see eq-matrix-05 for what it is instead of abandoning.
3. Accept that eq-matrix-05 is a **1-page source Google cannot hold at this type size** unless the `auto` ladder is
   narrowed. That is the honest class: "Google's line box floor exceeds the sheet", not "a writer construct".

---

## Open questions:

1. **Why does the same engine fingerprint emit two different Prakashan bodies?** Store `docxml` `e26d74a2…`
   (11 Google pages) vs this pod's `deff649e…` (19 Google pages), both stamped `4c4ab5349244b4f2`, my build
   deterministic and identical under `ConvertOne` and `ConvertAll`. Only someone with the store's original build
   directory (or its cache) can settle whether the store's 11 was measured on a different corpus copy, a different
   JDK, or a body that no longer exists. Until then the recorded Prakashan/041122 counts are not reproducible here.
2. **Was the release tag `p2w-eqmatrix-18dec-arm3` pre-existing?** `gh release create` reported "a release with the
   same tag name already exists" for it while uploading my four assets (sizes and content hashes match my files, so
   the measurement is attributable), and all six tags report `createdAt 2026-12-18T07:06:50Z`, before this session
   created any of them. I did not delete or rename anything; someone who can read the release audit trail should
   confirm whether a prior run of this same brief already created those tags.
3. **Is a smaller type size on a page whose declared pitch is below Google's line box an acceptable general rule?**
   That is the only lever that can pay eq-matrix-05's last 82.6 pt, and it changes what the reader sees, so it is a
   product decision rather than a measurement.
