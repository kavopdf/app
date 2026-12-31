# Risk check: `w:lineRule="exact"` on the AUTO-branch floor path

Read-only feasibility study. Repository cloned at `--depth 1` from
https://github.com/kavopdf/app into a scratch directory; nothing in it was modified,
nothing was committed or pushed, and no Google Drive call was made.

## 1. What reaches the auto branch and the floor

`DocxWriter.spacing(int beforeTw, int lineTw, float size, boolean auto, boolean pageFirst, float boxExactEm)`
— `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, line 658.

`auto == true` comes from the two `spacing(...)` call sites (lines ~6945 and ~8034), both of which pass:

```
autoFlowLines() || ctx.autoPage || arialAutoFace(p, size)
```

| term | definition | when it is true |
|---|---|---|
| `autoFlowLines()` (line 354) | `LINE_MODE != 0 ? autoScopeOk() : widgetAuto()` | With the default `-Dp2w.lineRule=exact` (`LINE_MODE == 0`, line 316) this is `widgetAuto()` only: a **one-sheet form document** (`docWidgets > 0 && docSourcePages == 1`). With `-Dp2w.lineRule=auto`/`autoflow` (`LINE_MODE != 0`) it is `autoScopeOk()` = true by default. |
| `ctx.autoPage` | set true at line ~3274 for a page rewritten in the exact mode (a page whose Google excess made it overflow), cleared at 3037/3468/3492 | the exact-mode page-retry path |
| `arialAutoFace(p, size)` (line 640) | `arialAutoOn() && boxExactDocOk && !boxExactWideOnly && LINE_MODE == 0 && docSourcePages == 1 && size >= 9.5` and the tallest run is Arial/Helvetica/Liberation Sans/Arial Narrow | the one-sheet Arial arm (attempt 60) |

Inside the `auto` branch there are two places that can emit the construct in question, and **both floor the pitch into `w:line`**:

* **The widgetAuto arm** (lines 730–762). `wline = round(240 * takeTw / lhTw)` with
  `takeTw = WIDGET_BOX_EM*size*20 + (1-LINE_BASE)*lineTw` (`WIDGET_BOX_EM = 0.905`),
  `lhTw = WIDGET_LINE_EM*size*20` (`WIDGET_LINE_EM = 1.14`). If `wb < 0`:
  `wline = max(1, beforeTw + lineTw)`, `wb = 0`, `autoFloorHits++`, and it returns
  `<w:spacing w:before="0" w:line="<wline>" w:lineRule="auto"/>`.
* **The generic auto arm** (lines 764–798). `boxTw = round(1.15 * size * 20)` (or `240` when
  `-Dp2w.autoBox=advance` and `autoScopeOk()`). `b = beforeTw + lineTw - boxTw`; if `b < 0`:
  `lineOut = max(1, beforeTw + lineTw)`, `b = 0`, `autoFloorHits++`, and it returns
  `<w:spacing w:before="0" w:line="<lineOut>" w:lineRule="auto"/>`.

Two earlier returns in the same branch already emit `lineRule="exact"` (the `boxExactEm > 0 && !widgetAuto()`
arm at lines 694–703, and, on the `!auto` side, the box-exact arm at 662–669), so a paragraph that
takes those never reaches the floor.

**In both floor sites the emitted `w:line` is exactly `beforeTw + lineTw`**, so the proposed
guard `beforeTw + lineTw > 240` is precisely `emitted w:line > 240`.

## 2. Affected paragraphs already committed in the repository

Scanned every `*.docx` in the clone (325 files) for `<w:spacing>` with `w:lineRule="auto"` and
`w:line > 240`:

* **46 paragraphs in 24 files** across all XML parts.
* **30 of them are in `word/document.xml` — the engine-written body paragraphs — in 20 files.**
  The remaining 16 sit in `word/styles.xml` / `word/stylesWithEffects.xml` of the four
  hand-built `tools/p2w-bench/FINDINGS/evidence-07DEC-wline/PROBE-*.docx` probes.
* All 30 body paragraphs carry `w:before="0"`, i.e. they are the floor-path output exactly.

The 20 files are 12 distinct documents (several are duplicated across benchmark directories):

| w:line | run size | files (distinct docs) | text |
|---|---|---|---|
| 673 | 33 pt | `benchmarks/gv-auto/Prakashan_Print_Fidelity_Handbook.docx` (4.3 MB) | "Handbook" |
| 521 | 31 pt | `benchmarks/gv-auto/newspaper-2col-fullwidth-headline.docx`, `tools/engine-verify/--help/…` (1.57 MB each) | "THE MORNING LEDGER" |
| 477 | 26 pt | `benchmarks/gv-auto/300_prescription_rx.docx`, `benchmarks/gverify-stage-12dec-bodgap/…`, `tools/engine-verify/--help/…` (14–16 KB) | "Rx" |
| 441 | 23 pt | newspaper (2×), `tools/engine-verify/--help/312_affidavit_stamp_paper.docx` (7.7 KB) | "Metro eastern corridor…", "Rs. 100" |
| 440 | 23 pt | newspaper (2×) | "hurdle, work to begin…" |
| 346 | 28.5 pt | Prakashan | "S" |
| 283 | 13 pt | `341_shipping_manifest.docx` (3 copies), `361_product_catalogue_grid.docx`, `381_incident_report_timeline.docx` | "CARGO MANIFEST…", … |
| 260 | 11.5 pt | `305_vaccination_certificate.docx` (2 copies) | "ANANYA RAO" |
| 249 / 245 | 11 pt | `77_arabic_rtl_document.docx` (6 paragraphs, 6 KB) | Arabic cell labels |
| 245 | 10.5 pt | `tools/engine-verify/--help/eq-mixed-06.docx` | "∑" |
| 243 | 13 pt | `390_wide_data_appendix.docx` (3 copies), `375_attendance_register.docx` | "APPENDIX B…", "ATTENDANCE REGISTER…" |

Sizes: 30 paragraphs, all single-line, run sizes 10.5–33 pt (none below 10.5 pt).

## 3. LibreOffice measurement

Toolchain: LibreOffice 7.4.7.2 (`soffice --headless --convert-to pdf`), PyMuPDF for baseline
positions. Two experiments.

**(a) Purpose-built probes** — six stacked single-line paragraphs, Liberation Sans, `w:before=0`,
`w:after=0`; advance = baseline-to-baseline distance.

| probe | w:line | size | measured advance | prediction |
|---|---|---|---|---|
| auto | 477 | 26 pt | **59.2 pt** | (477/240) × 29.9 pt (1.15 em at 26 pt) = 59.4 pt |
| exact | 477 | 26 pt | **23.8 pt** | 477 twips = 23.85 pt |
| auto | 240 | 26 pt | 29.9 pt | 1.00 × 29.9 pt |
| auto | 477 | 11 pt | 25.0 pt | (477/240) × 12.65 pt = 25.1 pt |
| auto | 200 | 26 pt | 24.8 pt | (200/240) × 29.9 = 24.9 pt |
| auto | 120 | 26 pt | 15.0 pt | (120/240) × 29.9 = 14.95 pt |
| auto | 240 | 8 pt | 9.2 pt | 1.00 × 9.2 pt |
| exact | 400 | 8 pt | 20.0 pt | 400 twips = 20.0 pt |

**Confirmed:** LibreOffice lays `w:lineRule="auto"` as `(w:line / 240) × its own line height`
(measured 1.1499 em for Liberation Sans — exactly the engine's `AUTO_LINE_EM = 1.15`), and lays
`w:lineRule="exact"` as `w:line` twips literally, to the twip.

**(b) Real repository documents** — the three worst plus the RTL one, rendered as committed
(`auto`) and with only the affected `w:spacing` rewritten to `lineRule="exact"`:

| document | pages auto → exact | affected pitch: advance auto → exact |
|---|---|---|
| `300_prescription_rx.docx` | **2 → 1** | 477: 64.1 → 32.9 pt |
| `newspaper-2col-fullwidth-headline.docx` | **2 → 1** | 521: 70.5 → 27.3; 441: 48.4 → 22.1; 440: 40.7 → 18.2 pt |
| `Prakashan_Print_Fidelity_Handbook.docx` | 11 → 11 | 673: 112.4 → 28.6; 346: 79.5 → 96.1 pt (the following paragraph is a different box) |
| `77_arabic_rtl_document.docx` | 1 → 1 | 245: 21.0 → 21.9 pt |

(advance here is to the next PDF line, which may belong to the next paragraph, so it is an upper
bound on the box, not the box itself — the isolated probes above give the box.)

Line-collision check on all four pairs (consecutive baselines closer than 0.75 × font size):
auto 0/0/4/0, exact 0/0/3/0 — the change **removed** one overlap in Prakashan and created none.

## 4. Is `beforeTw + lineTw > 240` the right boundary?

**Yes — but only because the floor has already bounded the pitch from above.**

The floor fires only when the pitch is below the auto box, i.e. `beforeTw + lineTw < 1.15 × size × 20`
(generic arm; the widget arm's threshold is `≈ 0.905 em + 0.2 × lineTw`, which is smaller still).
So a paragraph that is both floored **and** above 240 twips must satisfy

```
240 < pitch < 1.15 * size * 20   =>   size > 10.435 pt
```

which is exactly the size at which the reader's own line height (1.1499 em for Liberation Sans)
equals 12 pt = 240 twips. That is the crossover: `auto advance / exact advance = lineHeight / 12 pt`,
so **exact is tighter than auto for every size above ≈10.4 pt and looser below it**, and the
240-twip guard plus the floor condition together exclude every below-crossover case. The guard is
therefore not a heuristic here; it is the crossover, for the face and the `autoEm` the engine assumes.
Corroboration in the corpus: all 30 affected paragraphs are 10.5 pt or larger, and for every one
of them the predicted auto advance exceeds the exact one (e.g. 26 pt / 477 tw: 59.4 pt vs 23.85 pt).

### Would a floored pitch at or below 240 twips be made worse by exact?

In principle yes — **but it cannot be reached with the guard in place, and it would not be worse
in the regime the engine runs in.** Two facts:

* For a floored pitch ≤ 240 twips the run is ≤ ~10.4 pt, where `exact` gives a *looser* line than
  `auto`. Measured: 8 pt type, `w:line=400` auto = 15.3 pt vs exact = 20.0 pt (+4.7 pt a line);
  `w:line=1000` auto = 38.4 pt vs exact = 50.0 pt (+11.6 pt a line). The guard correctly keeps
  these out.
* Where `exact` would be *tighter* at a small pitch (large type, e.g. 240 twips at 26 pt:
  auto 29.9 pt vs exact 12.0 pt) the box is shorter than the glyphs and LibreOffice overlaps the
  lines — verified by rasterising that probe. The guard keeps those out too, at the cost of
  leaving the 2.5× over-advance in place. That is the correct trade: a page that is too long is
  recoverable, overlapping text is not.

The boundary is exact only for the engine's assumed face. If `-Dp2w.autoEm` is raised, or the run's
face has a line height materially above 1.15 em, the crossover moves; the shift is small
(at 1.164 em, DejaVu Serif, the crossover is 10.31 pt vs 10.435 pt, and at the boundary the two
forms differ by well under 0.1 pt a line), so the fixed 240 does not need to become
font-dependent. Note also that under `-Dp2w.autoBox=advance` `boxTw` is pinned to 240, so the
floor can only fire at pitch < 240 and the guard makes the change a no-op on that path.

## 5. Risks

1. **Both floor sites must be changed.** The guard as described is one condition, but the code has
   two `autoFloorHits++` sites (line ~759 in the `widgetAuto()` arm, line ~795 in the generic arm).
   Patching only the generic one leaves the one-sheet form path (the very documents `widgetAuto()`
   exists for) over-advancing.
2. **Google Docs is unverified and is not affected the same way.** Google ignores `lineRule="exact"`
   and lays its own `r*size` box. That still improves on `auto` (26 pt: ~30 pt instead of 59.4 pt),
   but the improvement is not the pitch, and no Google run was possible here. Expect a *tighter*
   page than today, never a looser one, in the sizes present in the repo — but the page-count
   effect on Google is not measured.
3. **Word is unverified.** Word honours `exact` the same way LibreOffice does. No Word is available
   in this sandbox, so the claim rests on LibreOffice alone.
4. **First-baseline lift.** `exact` puts the baseline at `LINE_BASE = 0.8` of the box while `auto`
   puts it at the ascent, 0.905 em. Measured first-baseline shift on the real documents:
   −5.4 pt (300_prescription_rx), −8.4 pt and −8.1 pt (Prakashan, newspaper). A floored paragraph
   has `w:before="0"`, so its first line rises into the space the *previous* paragraph left.
   No collision appeared in the four documents tested, but a floored paragraph sitting directly
   under a tight previous line is the place it would show.
5. **Multi-line floored paragraphs.** An `exact` box below ~1.15 em overlaps its own lines in
   LibreOffice (demonstrated). All 30 affected paragraphs in the repo are single-line, so the
   corpus does not exercise this; the wider corpus (not committed) might. A cheaper safety valve
   than the twip guard would be to also require `pitch >= size * 20` (i.e. box ≥ 1 em), which
   keeps `exact` from ever being shorter than the type.
6. **Pre-existing `boxExactEm` arm interaction.** If `boxExactAutoEm(p, size) > 0` and `nb >= 0`,
   `spacing()` already returns `lineRule="exact"` and never reaches the floor; the change must not
   reorder those returns.
7. **`autoFloorHits` is a reported statistic** (exposed by `autoFloorHits()`); the change alters
   the emitted construct for those hits but should leave the counter semantics alone.

## Summary of measured numbers

| quantity | value |
|---|---|
| paragraphs in repo with `w:lineRule="auto"` and `w:line > 240` | 46 in 24 files (30 in `word/document.xml`, 20 files, 12 distinct documents; 16 in `styles.xml` of 4 PROBE files) |
| LibreOffice advance, `auto`, `w:line=477`, 26 pt run | 59.2 pt (predicted (477/240)×29.9 = 59.4) |
| LibreOffice advance, `exact`, `w:line=477`, 26 pt run | 23.8 pt (477 twips = 23.85 pt) |
| page counts, real docs | 300_prescription_rx 2→1, newspaper 2→1, Prakashan 11→11, 77_arabic 1→1 |
| guard `beforeTw + lineTw > 240` | correct — it is the auto/exact crossover, given the floor already caps the pitch at 1.15 em |
