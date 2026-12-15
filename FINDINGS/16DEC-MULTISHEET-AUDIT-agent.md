# PAGE-COUNT AUDIT — the three multi-sheet Google page-count refusals

**16 Dec 2026 · read-only.** Clone `github.com/kavopdf/app` at `c11019ab8625584f`; engine in the tree `7cef7b3b4a2da27c` (`tools/p2w-bench/LAST-MESSAGE.md`). No engine file edited, no build, no Drive call, nothing committed. Every number is quoted from the file named beside it, or measured in this pod from the source PDFs in the clone. Where nothing states a value this says **not recorded**.

Read in the order given: `tools/p2w-bench/OWNERSHIP.md`; `…/FIXER-BRIEF.md` (history block); `FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md`; `FINDINGS/THE-STAGING-FOLDER-WAS-MEASURING-THE-WRONG-BUILD-13DEC-relay.md`; `FINDINGS/AUTO-LINE-BOX-CLEARS-10-OF-23-AND-REGRESSES-3-12DEC-ExplA-01-fixer.md`; `benchmarks/gverify/<name>.json`. Extended with `tools/p2w-bench/FINDINGS/THE-THREE-BIG-FORMS-ARE-PLUS-THREE-NOT-PLUS-FIVE-AND-IT-IS-0-3PT-PER-BOX-DRIFT-14DEC-agent.md` (the geometric audit of these exact three), `…/MULTI-SHEET-PAGECOUNT-ARM-SPEC-15DEC-agent.md`, `…/AUTO-CELL-BOX-ON-A-REWRITTEN-PAGE-CLOSES-5-GOOGLE-REFUSALS-COSTS-7-LO-14DEC-agent.md`, `FINDINGS/15DEC-GOOGLES-OWN-INK-MEASURED-ALL-13-REFUSALS-15DEC-relay.md`, `FINDINGS/THE-CELL-IS-THE-CHARGE-…-16DEC-relay.md`.

## 0. One conflict has to be declared before any table means anything

Committed records disagree on the Google page count, on **different** `document.xml`:

| reading | 041122 | Fillable | Prakashan | file |
|:--|--:|--:|--:|:--|
| engine `ee5a5b45773ee07f`, measured 2026-12-14T10:12–10:27Z | 12 | 12 | 13 | `benchmarks/GOOGLE-PAGES.json` |
| engine `7cef7b3b4a2da27c`, `at` 2026-12-15T16:01 / 16:14 | 12 | 12 | 12 | `benchmarks/gverify/*.json` |
| `gpage.py` suffixes `arma` and `armb`, 15 Dec | 14 | 14 | 19 | `FINDINGS/15DEC-GOOGLES-OWN-INK-…` |
| HEAD column of the 16 Dec run, same engine as the store | 12 | 12 | 12 | `tools/p2w-bench/LAST-MESSAGE.md` |

`FINDINGS/16DEC-PAGE-COUNT-ARMS-…` calls this **UNVERIFIED** and lists it under "Not verified here". The store's census runs from page `want+1` to the end (`tools/p2w-bench/gverify.py:359-389`, called with `first_extra=want`), so it describes **pages 10-12 of a 12-sheet render only**, and is structurally blind to sheets 2-9 — it can neither confirm nor refute an *interior* empty sheet. If 14 is right, sheets 13-14 are uncensused; if 19 is right for Prakashan, 13-19 are. Everything below is the 12-sheet reading and says so.

## 1. What is on each surplus sheet, and what class it is

Words / chars / drawings / images are the store's own per-page read of the kept export (`benchmarks/gverify/<name>.json`, `extra_pages`). Classes: **(a)** height overflow of a section, **(b)** a displaced hard page break, **(c)** a trailing sheet emitted by a drawing/anchor.

| document | src | Google | sheet | words | chars | drawings | images | class |
|:--|--:|--:|--:|--:|--:|--:|--:|:--|
| 041122-Account_Opening_Form | 9 | 12 | 10 | 143 | 624 | 5 | 0 | **(a)** |
| | | | 11 | 125 | 259 | 142 | 665 | **(a)** |
| | | | 12 | 0 | 0 | 1 | 15 | **(c)**, produced by (a) |
| Account_Opening_Form_Fillable_filled | 9 | 12 | 10 | 143 | 624 | 5 | 0 | **(a)** |
| | | | 11 | 125 | 259 | 142 | 665 | **(a)** |
| | | | 12 | 0 | 0 | 1 | 15 | **(c)**, produced by (a) |
| Prakashan_Print_Fidelity_Handbook | 10 | 12 | 11 | 170 | 852 | 27 | 19 | **(a)** |
| | | | 12 | 0 | 0 | 1 | 22 | **(c)**, produced by (a) |

**Why (a) for the text-bearing sheets.** The mechanism with a positive control is the 0.05 pt line box: **777 / 774 / 403** paragraphs in the three `word/document.xml` are declared `w:line="1" w:lineRule="exact"` (0.05 pt) under 1 pt runs (`THE-THREE-BIG-FORMS-…-14DEC-agent.md` §1). Google does not implement `exact`, so each becomes a real line; a per-box charge δ of **0.274–0.395 pt** is the one number whose window reproduces 12/12/13 from a single construct (same file, §3(e)). Positive control: applying **only** the `exact`→`auto` rewrite in LibreOffice takes Prakashan **10 → 13**, Google's measured 13 to the sheet. Sheets 10 and 11 carry the tail of a form section (143 and 125 words against source pages of 818 and 570 words, measured here) — a spill, not a break in the wrong place.

**Why (c) for the last sheet, and why it is not a second defect.** It carries **no words at all** (0 words, 0 chars); its marks are furniture (1 drawing, 15 / 22 images). The audit explains the shape: a 041122 page's visible content *is* the anchored furniture, and furniture travels with the paragraph it is anchored to, so when a section's last flow line crosses 842 "the 1 pt line and the shapes anchored to it go to the next sheet — so the new sheet has no text and the old one loses the tail of its drawing" (`THE-THREE-BIG-FORMS-…` §3(e)). (c) is the *appearance* of (a). Two caveats: the store's `images` counts image XObjects the export references, not pictures placed — the Prakashan **source** references **30 images on every one of its 10 pages** (measured here, `benchmarks/corpus-extra/Prakashan_Print_Fidelity_Handbook.pdf`), so it discriminates nothing there; and the 15 Dec ink instrument reads sheet 12 at **122.0 pt of ink** (`15DEC-GOOGLES-OWN-INK-…`), not the "1.1 pt of text" of `THE-THREE-BIG-FORMS-…` §2.1, which is arithmetic on a total rather than a per-page read.

**(b) is refuted, not merely unsupported.** The writer emits 8 / 8 / 9 `w:br w:type="page"` breaks and they sit **exactly** on the source page boundaries: each of the 9 / 9 / 10 sections matches one source page at 73–100 % shingle overlap and no other, and each section's last block is that page's own last block (`THE-THREE-BIG-FORMS-…` §3(a); arm #49 of `16DEC-PAGE-COUNT-ARMS-…`).

## 2. The 12 Dec claim, checked part by part

`tools/p2w-bench/FIXER-BRIEF.md`, 12 Dec block: *"their extra pages are **not** height: the `041122` export fills page 1 to 463 pt of 842, emits two EMPTY sheets, then resumes. That is a hard page break landing in the wrong place on a document with 2,653 anchored drawings."*

* **"2,653 anchored drawings" — CONFIRMED.** `wp:anchor` 2 653 / 2 656 / 502, `wp:inline` 0 (`THE-THREE-BIG-FORMS-…` §1).
* **"a hard page break landing in the wrong place" — REFUTED** by the shingle mapping above.
* **"not height" — REFUTED.** Height is the only surviving mechanism (§1), and Prakashan's `exact`→`auto` control is a pure height change that moves LibreOffice 10 → 13. What the block got right is the *direction*: the document is not over-full, it is **over-sheeted** — the writer emits more sheets of flow than the source page drew (`MULTI-SHEET-PAGECOUNT-ARM-SPEC-15DEC-agent.md` §0).
* **"two EMPTY sheets" — NOT CONFIRMED, and the store cannot confirm it** (§0). The surplus sheets carry 143 and 125 words, so at most one of the three is wordless. The audit does reproduce the shape by surgery — inlining exactly **one** full-sheet anchor gives 12 sheets with the first two empty of text (1.3 pt and 0.0 pt), "the same shape as the old observation" — but that is an edit to the bytes, not a property of HEAD (`THE-THREE-BIG-FORMS-…` §3(c)).

**Verdict: the 12 Dec mechanism is refuted; its symptom is explained** — a per-paragraph line-box drift Google charges and LibreOffice does not, whose last sheet looks empty because the page's visible content is anchored furniture that travelled with the spilled line.

## 3. Are 041122 and Fillable one document converted twice? — Yes. Two defects, not three.

Measured here from the two sources in the clone:

* `benchmarks/realworld/041122-Account_Opening_Form.pdf` — 9 pages, sha256 `755c0a9a9481a2c9…`, title *SBI-Branding of Savings Bank Account Opening Form_27_07_22*, Illustrator 24.2, created D:20220727160028, modified D:20220808123749.
* `benchmarks/realworld/Account_Opening_Form_Fillable_filled.pdf` — 9 pages, sha256 `d1029ec7aa2e79f2…`, title *Account Opening Form (Resident Individual) - Fillable*, **same creator, same creation and modification timestamps**.
* Pages 2–9 extract **identical text**; per-page words / chars / drawings / images are identical on all nine pages except page 1 (602 / 2960 against 616 / 3044).
* The page-1 difference is exactly **14 added tokens** — `12/01/2000 jalapur 89 hsjw862 3 8469164578494949 jsw246444946 3 726bwksii Gautam 25/10/1999 3 3 3` — the filled field values, and nothing else.
* Their store records are identical field for field, down to the `665` and `15` image counts, and were written 13 minutes apart on one engine.

**One template, two exports. The three documents carry two distinct defects**: the Account-form defect (041122 and Fillable — one defect, two documents) and Prakashan's. Any arm measured on Fillable transfers to 041122 by construction; the 14 Dec arm measured Fillable and never collected 041122's verdict (`AUTO-CELL-BOX-…-14DEC-agent.md`), which is why 041122 is the one document here with no measurement of its own.

## 4. Where in the engine a trailing empty page could be emitted

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, this tree (10,935 lines).

**Empty trailing paragraph after the last page break — RULED OUT.** The break carrier is emitted at the **top** of the page loop, `2206-2210` (`<w:p>`, `w:line="1" exact`, `sz=2`, `<w:br w:type="page"/>`), and by `breakPage()` `1661-1666`. Nothing is appended between the last page's content and the final `<w:sectPr>` (`3041→3044`), and for a multi-page document `writeBody` returns at `3048` before `footPart`/`foldTopGapIntoMargin`. Empirically refuted too: deleting all 25/27/13 empty body paragraphs *and* all 4/4/1 empty table rows leaves LibreOffice at 10/10/10 (arm #48). The empty-source-page branch in `2206-2210`'s `else` is a genuine empty-sheet emitter, but none of these sources has an empty page (measured here: every source page carries ≥ 215 words).

**Anchored drawing with `wrapNone` — SUPPORTED as the carrier, RULED OUT as the cause.** `anchorShape()` `8195-8218`, `shapeRun()` `5073-5091`, `anchoredPicture()` `4699-4719` all write `wp:positionH/V relativeFrom="page"` + `wp:wrapNone`; a page's unjoined shapes are flushed as **one trailing paragraph per page** by `flushShapes()` `5051-5055` (ppr `SHAPE_PARA_PPR` `5024-5029`) and as one paragraph at `3467-3469`. Supported: the code's own comment at `3458` — a carrier left to `flushShapes` "is written after the page's last paragraph, which is exactly where a full page has no room left". Ruled out as the mechanism: inlining all 2,653 → **36 sheets**, the 18 full-sheet ones only → **27**, stripping every drawing → **12 → 11** (§3(c); arm #50). The furniture is `behindDoc="1"`, takes no flow, and LibreOffice lands on 10 sheets with it. Arm #51 tested a trailing paragraph, a carrier merge and seven other anchor constructs on `401`: all 2 pages, 0 anchors → 1.

**Section break emitted at end of body — RULED OUT, by measurement.** The mid-body break is `2183-2190` (`<w:sectPr>…<w:type w:val="nextPage"/>`) and fires only when `|Δw| > 0.5 pt` or `|Δh| > 0.5 pt` or the column count changes (`2176-2177`); the final `sectPr` at `3044-3045` carries **no** `w:type`, so it starts nothing. Measured here: 041122/Fillable pages 1-5 have MediaBox `595.276 × 841.890` and pages 6-9 `595.526 × 842.140` — Δ = **0.25 pt** on both axes, **below the 0.5 pt tolerance**, so the branch never fires. Consistent with the census: 8 `w:br` in body, 9 sections, i.e. 8 transitions and no section break.

## Recommendation

**Build `MULTI-SHEET-CELL-BOX` scoped to `docSourcePages > 1`** — the per-page rewrite's auto cell box, applied only where the source has more than one sheet. It is the one arm in this family with a **Drive-measured sheet recovery on these exact documents**: Fillable **12 → 11** and Prakashan **13 → 11**, on engine `ee5a5b45773ee07f` (`AUTO-CELL-BOX-ON-A-REWRITTEN-PAGE-…-14DEC-agent.md`). It was refused on its LibreOffice leg — 7 documents worse — and **the scope removes exactly that refusal**: 6 of the 7 (`electricity-bill`, `mobile-bill`, `invoice-line-items-qty-rate-amount`, `property-tax-receipt`, `64_newspaper_uneven_columns_ad_boxes`, `price-list-right-aligned-amounts`) have **source = 1** in `benchmarks/GOOGLE-PAGES.json` (verified in this pod, not copied), so the scope makes them byte-identical. The seventh, `mutual-fund-statement` (2 source / 2 Google / not refused), is the one cost the scope does **not** remove and is the kill criterion.

Exact sites, current tree (the 15 Dec spec's numbers are stale by +158 in the body — `docSourcePages` is set at **1703**, not 1545):

1. **`282`** `autoCellBoxes()` = `LINE_MODE == 2 && autoScopeOk()`; add `autoCellOnRewrite(Ctx)` beside `autoScopeOk()` at **`277-281`**, scoped on `docSourcePages` (field **`276`**, set **`1703`**).
2. **`10060`** `.append(spacing(cellBeforeTw, cellBoxTw, cellSz, autoCellBoxes(), false))` — the ordinary row path: `autoCellBoxes() || autoCellOnRewrite(ctx)`.
3. **`10044`** `cellParaXml(inner, cp, …)` — the multi-paragraph cell path (signature/spacing at `9947`): thread the same boolean, as the 14 Dec patch does.
4. Rebase, do not rewrite: `PATCHES/14DEC-AUTO-CELL-ON-REWRITE-CLOSES-5-REFUSALS-COSTS-7-LO.patch` (base `b76b0652c`; hunks mechanically rebasable, no logic change).

**Honest ceiling: this arm does not close the family.** It is a 1–2 sheet recovery; the residual is 2 sheets per document. Two cautions the evidence forces:

* **Run a HEAD control in the same session, same bytes, unique `gpage.py` suffix.** The target is "≤ its own control", not "11", because §0's conflict is unresolved; `gpage.py` records a `docx_content_sha256` per render, and without it the comparison is against another day's bytes.
* **The gate is a risk.** The rule fires only where `ctx.autoPage` is true — where the engine's own model says the page is over. On 041122 the model is over on pages 5 and 6 (18 511 / 18 241 tw against a 16 836 budget, `MULTI-SHEET-PAGECOUNT-ARM-SPEC-15DEC-agent.md` §6.5) while the modelled spills are sections 3, 8 and 9. If the rewrite does not fire on the sections that spill, the arm cannot reach them — consistent with it recovering one sheet and stopping. Read `-Dp2w.debugFlow=1` per page before believing the prediction.

**The one measurement that would change this recommendation — not a render.** A probe that decides whether Google's drift is charged **per paragraph** or **per line box**. The 14 Dec audit's cheaper lever — coalesce each page's 1 pt text layer into one paragraph with `<w:br/>`, "n falls from 157 to 1, δ·n falls from ~47 pt to ~0.3 pt" (`THE-THREE-BIG-FORMS-…` §5) — is worth 2 sheets **only if** the charge is per paragraph; if it is per line box, a `<w:br/>` inside one paragraph still lays its own box and the merge buys nothing. One synthetic document, two variants (157 paragraphs of one 1 pt line vs one paragraph of 157 `<w:br/>` lines), one Drive round trip, page count and last-ink y read from the export. That settles whether the residual is reachable at all, and it is cheaper than the arm above.

## Not recorded / what would overturn this

* **Which sections** sheets 10-12 belong to. The audit **models** sec3/sec8/sec9 (041122) and sec2/sec3/sec6 (Prakashan) from the δ window; no file records a per-sheet word count of the 14- and 19-sheet exports. **Not recorded.**
* **Whether today's HEAD is 12 or 14 sheets** (§0). Overturned by one `gpage.py` HEAD control with its `docx_content_sha256` recorded.
* **Prakashan's five wordless sheets in the 19-sheet reading** — which sheets, and whether any carries text: **not recorded**; `15DEC-GOOGLES-OWN-INK-…` names only sheet 16 (ink 134.6) as near-empty.
* **An instrument inconsistency left open:** the 15 Dec ink narrative says sheets **4 and 5** of the 14-sheet 041122 export carry "0 and 0 words" while its own table reads 583.5 pt and 839.8 pt of ink on those sheets. Both cannot hold; neither this audit nor `16DEC-PAGE-COUNT-ARMS-…` resolves it.
