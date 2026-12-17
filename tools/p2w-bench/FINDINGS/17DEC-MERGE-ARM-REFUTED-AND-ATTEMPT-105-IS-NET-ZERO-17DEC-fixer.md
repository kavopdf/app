# 17 Dec — the merge arm is refuted on Google, and attempt 105 is net zero once the documents that were already clean are measured

Fixer slot 09:00 IST, 17 Dec 2026. Stage A (`00_page_count`). Two attempts, both built, both measured on
**both** renderers, neither landed. This file exists so the next run does not rebuild either one.

## What the live tools said at claim time, copied

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 224 fail at least one | 7 refused (page count)
      current against the engine in the tree (cc26032089ec6e51): google 244 of 244, libreoffice 244 of 244
      refused (page count), both gates: google 7 of 244, libreoffice 0 of 244

    python3 tools/p2w-bench/pending.py | head -2
      PENDING (151) - this is the work. Do not take a new class until it is empty.

    python3 tools/p2w-bench/classpick.py | head -1
      suggest : 00_page_count

STAGE A: **Google 7 refused, LibreOffice 0.**

---

## Attempt 112 — MERGE PAGE RULES. Built as specified. REFUTED on Google.

`FINDINGS/16DEC-THE-IMAGES-ONLY-SHEET-SPEC-agent.md` §4.1 specified this arm and closed with "No — it is
two [runs]". Nobody had built it. This run built it as written: a page-level pass in `DocxWriter.java`,
called from `pageBody()` after the block loop and before `flushShapes()`, that selects the page's
**text-less stroke-only** (`fillRgb < 0`) shapes, groups them by `(lineRgb, round(lineWidthPt*4)/4)`, and
emits **one** `anchorShape()` per group whose `geomXml` is a single `<a:path>` carrying every member's
sub-paths translated into the union bbox (`geom()` `:5009-5036` is the template). Behind
`-Dp2w.mergeRules`, default OFF; **OFF is byte-identical to HEAD on all 244 documents.**

Measured, and the arm does what it says:

| document | `wp:anchor` HEAD → arm | LibreOffice | Google |
|:--|--:|--:|--:|
| `041122-Account_Opening_Form` | 2653 → 1393 (1265 folded into 5 groups) | 9 → 9 | **12 → 12** |
| `Account_Opening_Form_Fillable_filled` | 2653 → 1393 | 9 → 9 | **12 → 12** |
| `Prakashan_Print_Fidelity_Handbook` | 0 mergeable shapes | 10 → 10 | 12 → 12 |
| `330_cad_drawing_sheet` | changed | 1 → 1 | **2 → 2** |
| `300_prescription_rx` (control) | 1 → 0 folded | 1 → 1 | 1 → 1 |

Every `<a:moveTo>` (2453) and `<a:close/>` (2375) is preserved on 041122, so no sub-path was dropped; XML is
well-formed; `pixab.py` scores 041122 at 99.02 on both arms. **49 of 244 documents change bytes, and 0 of
those 49 move a page in LibreOffice.** The construct costs the secondary renderer nothing.

**And the Google page count does not move at all.** Google, through Drive, HEAD and arm on the same
document:

    041122  head 12  arm 12      Fillable  head 12  arm 12      330  head 2  arm 2

### Why it cannot move, measured rather than argued

The surplus sheet of 041122 (page 12) holds **15 images at y 637–840** — the page's lowest band — in *both*
arms, at identical rects. A PyMuPDF xref dump settles the spec's refutation 2:

    HEAD  p11 imgs 665  p12 imgs 15  shared xrefs 0  p12-only 15
    ARM   p11 imgs 665  p12 imgs 15  shared xrefs 0  p12-only 15

So the 15 are **disjoint** from the 665 and are the page's lowest band, exactly as §2b predicted. But the
merge never reaches them, because on the arm **p11 still carries all 665 images** — the merge fired on
pages 1–5 instead (p1 647→169, p2 559→26, p3 419→414, p4 232→16, p5 55→27), and those pages were not
overflowing. The shapes that overflow are the ones the spec excluded by design (§4.1 point 3: "a fill cannot
share an outline with a different fill"). Of 2653 anchors on 041122, 2651 are `wps:wsp` vector shapes and
the 1265 the arm can touch are stroke-only; **the page-9 bundle that spills is filled**, and one `<a:path>`
cannot carry two fills — so the obvious extension is not a small edit, it needs a group shape
(`wpg:wgp`) or a per-fill anchor, and `wpg` is a construct this corpus has never put in front of Google.

Refuted by the spec's own tests **1** (a merged build still opens a 0-word last sheet) and **5**
(Prakashan carries 0 mergeable shapes, so the rule pays one family only).

Patch: `PATCHES/17DEC-merge-page-rules-REFUTED-ON-GOOGLE.patch` (276 lines, `DocxWriter.java`, not applied).

---

## Attempt 113 — attempt 105's two defaults plus the named footPart gate. NET ZERO. Do not land it.

`FINDINGS/17DEC-THE-AUTO-CONSTRUCT-SCOPED-TO-ONE-SHEET-CLEARS-TWO-REFUSALS-GATE-BLOCKS-LANDING.md` left two
defaults unlanded and one candidate unmeasured:

    lineMode()      "exact"  -> "auto"
    autoScopeOk()   autoScope unset -> default "single"
    footPart() :3283  xmlBottomTw = spacingTw(...) + (autoFlowLines() ? 0 : before + 240)

All three applied, engine `238d6238e4dad3f1`, corpus converted 244/244 through `corpus-convert.py --force`.
Google, measured this run through Drive on the exported PDF:

| document | HEAD | arm | |
|:--|--:|--:|:--|
| `eq-matrix-05` | 2 | **1** | CLEARED |
| `script-devanagari-heavy-08` | 2 | **1** | CLEARED |
| `330_cad_drawing_sheet` | 2 | 2 | unchanged |
| `itr-computation-with-slab-table` | 2 | 2 | unchanged |
| `300_prescription_rx` | **1** | **2** | **NEW REFUSAL** |
| `bank-statement-horizontal-rules-only` | **1** | **2** | **NEW REFUSAL** |

**7 refused → 5 of the original seven, plus 2 newly refused = 7.** No net movement.

Both new refusals are one-sheet sources and both were `status: ok` in `benchmarks/gverify` — `ok` means the
page count matched the source, and each source is 1 page — so HEAD renders them at 1 page and the arm takes
them to 2. That is the exact thing `regress.py` refuses at 29179b1d2, and the exact thing OWNERSHIP §5
forbids.

### The two new refusals are the auto construct, not the gate — isolated

Converted a second time with the `footPart` gate **removed** and the two defaults kept:

    300_prescription_rx                 word/document.xml 0170703e78e7   (gated build: 0170703e78e7)
    bank-statement-horizontal-rules-only word/document.xml 467b69f59f2a   (gated build: 467b69f59f2a)

Byte-identical. The gate moves nothing on either document, so the regression belongs to `lineRule=auto`
itself. Attempt 105's gate was the right fix for the `w:before-any` mark and it is irrelevant to the page
counts.

### What this says about attempt 105's standing

Attempt 105 was measured on **the seven refusals only**. It was never measured on a document that was
already clean, and two of those go from 1 page to 2. So "2 of 7 cleared" was a half-measurement, and the
row in `ATTEMPTS.json` should be read that way from now on.

**`regress.py --check` PASSES this change**, and its own output says why:

    google-leg : 80 of 244 results carry the engine in the tree, 164 do not
    docx: no document got worse, and no new one joined the debt
    google-safe : no construct Google ignores has spread
    PASS - nothing got worse in both formats, and the table matches this engine.

The gate's `docx` leg compares the *pixels of the docx build*, and a document that gains a page still scores
the same share@5px. The refusal is only visible in a Google export. **The stale google leg is not a
formality here; it is the only leg that can see this class of regression, and it is the leg the pipeline
cannot afford to re-measure (244 platform `upload` calls).** That is the pipeline defect this run found, and
it is bigger than either arm.

Patch: `PATCHES/17DEC-auto-scoped-plus-gated-footpart-NET-ZERO.patch`. Engine reverted; corpus reconverted to
`cc26032089ec6e51`; `regress.py --check` PASS.

---

## What the next run should do, in this order

1. **Do not rebuild either arm.** Both are measured and both are refuted; the patches are kept.
2. **Attempt 105 cannot be rescued by scoping.** The scope already excludes multi-sheet sources and the two
   documents it breaks are one-sheet. A narrower scope needs a *property of the document* that separates
   `eq-matrix-05`/`script-devanagari-heavy-08` from `300_prescription_rx`/`bank-statement-…`, and that
   property has not been looked for. It is the cheapest open question in this class: 2 documents in, 2 out,
   and four exports already exist in this run's record.
3. **The pipeline needs a Google page-count leg that scales.** 244 platform `upload` calls per engine commit
   is why this regression survived a `PASS`. Until that is solved, every engine change to this class is
   landed blind. This is tool work, it is owned by the fixer, and it is worth more than the next arm.
4. The two multi-sheet forms still need a construct, not a dose: their surplus is a **filled** shape bundle
   on the page's lowest band (attempt 112's xref dump), and `041122`'s pages 10–11 carry 143 and 125 real
   words — three sheets, not one sliver.
