# Audit — was a "hairline floor / exact line at a normal value" arm ever built and measured?

Repo: `/scratch/work/CS` (clone of `kavopdf/app`, HEAD as of 26 Dec 2026). Read-only; nothing in the
repo was modified.

**Question asked:** has anyone kept `w:lineRule="exact"` and RAISED `w:line` to a normal,
honour-able exact height (240 tw / 20 tw / the font's own line height) while reducing `w:before` by
the same amount so that `before + line` is still the source pitch?

## Answer: YES — repeatedly, at four different scales, and it is the most-measured unlanded lever in the record

### 1. One document, LibreOffice only (28 Nov) — the arm exactly as described, Google leg blocked

`FINDINGS/18d-WLINE-GOOGLE-MEASURED-AGENT-28NOV.md` (commit `f98bd32c9`).
Document `35_four_typefaces_one_page`, the 35 table-cell paragraphs rewritten by raw zip edit:

| id | w:before | w:line | rule | advance (before+line)/20 |
|---|---|---|---|---|
| v0 (shipped) | 368 | 12 | exact | 19.00 pt |
| Va | 0 | 380 | exact | 19.00 pt |
| **Vb** | **140** | **240** | **exact** | **19.00 pt** |
| **Vb2** | **164** | **216** | **exact** | **19.00 pt** |
| Vc (diagnostic) | 368 | 240 | exact | 30.40 pt |

Vb is literally "240 twips = 12 pt, before reduced by the same amount". Measured in LibreOffice
(`soffice` + PyMuPDF, dy = render − source): v0 +6.12, Va +2.42, **Vb +3.82**, Vb2 +4.02, Vc
+15.22 → +84.42. Row pitch 19.00 pt for v0/Va/Vb/Vb2, 30.40 for Vc. The finding states the Google leg
was **not measured** ("§3 THE BLOCK: no `.docx` can reach Drive from this task"; the table in §6
marks Va/Vb/Vb2/Vc "**not measured**"). It also derives the general rule: any variant that keeps
`before + box` but changes the box height moves the baseline by `(1 − LINE_BASE) × Δbox` = 0.2 ×
11.40 = 2.28 pt predicted, 2.30 pt measured.

### 2. Ten documents, LibreOffice (16 Dec) — "raise w:line to 1.15 em and cut w:before by the same"

`tools/p2w-bench/FINDINGS/THE-LINE-RAISE-RULE-IS-REFUTED-BECAUSE-ONE-EM-CONSTANT-CANNOT-EXPRESS-A-FACE-16DEC-fixer.md`
(commit `33010a3e4`). Post-pass over 276 paragraphs in 10 documents (`/scratch/work/raise_line.py`,
`EM = 1.15`, `w:line` raised to `1.15 × w:sz`, `w:before` cut by the difference, floored at 0):

- **4 of 10 LibreOffice-neutral, 6 of 10 not**, and `300_prescription_rx` goes **1 → 2 pages**.
- Worst: `eq-matrix-05` median shift 139.90 pt / max 207.60; `script-devanagari-heavy-08` 9.60.
- Reason recorded: one em constant cannot express a face — measured per-face naturals span
  **1.117 to 1.555 em** (the 11 pt Devanagari body's natural is 17.10 pt = 1.555 em, not 1.15 em).

The tool that implements this in the bench is `tools/p2w-bench/raise-line-probe.py`
(`nat = round(1.15 * max(1,sz) * 20)`, `nb = before + line - nat`, floored at 0, only where
`lineRule="exact"` and `line < nat`); it is listed in `TOOL-INDEX.md:141` but has no measurement of
its own in the record.

### 3. Full corpus, both legs (09 Dec) — box at Google's laid height (1.18 em), `-Dp2w.hairline=1`

`FINDINGS/09DEC-LINE-BOX-AT-GOOGLE-LAYS-IT-FIXES-23-IN-GOOGLE-REFUTED-ON-LO-fixer.md`
(commit `8866114e4`; patch `FINDINGS/09DEC-LINE-BOX-1P18EM.patch`).
`hairlinePt()` replaced by `max(4, GOOGLE_EXACT_EM * size)` with `GOOGLE_EXACT_EM = 1.18`, the
difference taken out of `w:before`:

- Arm A (tall box document-wide), 243 scored: **107 documents worse, 19 better, net share5 +983.1**.
- Arm B (box clamped to the pitch), 243 scored: **100 worse, 20 better, net +749.4**.
- Google, `364_event_ticket`, real Drive round trip: **37/42 → 38/42**, `23_line_pitch` flips to PASS.
  Not landed; refuted on the LibreOffice leg.

### 4. Full corpus, Google page counts (16 Dec) — the re-parameterisation, `-Dp2w.lineBox=1`

`FINDINGS/THE-LINE-BOX-REPARAMETERISATION-CLEARS-TWO-OF-THREE-GOOGLE-REFUSALS-16DEC-relay.md`
(commit `e36515ced`). `before' = before − (natural − line)`, `line' = natural`,
`before' + line' = before + line`, `natural = GOOGLE_LINE_EM * size` (1.18 em), gated OFF:

- Google, control in the same session: `script-devanagari-heavy-08` **2 → 1 (CLEARED)**,
  `price-list-right-aligned-amounts` **→ 1 (CLEARED)**, `itr-computation-with-slab-table` 2 → 2.
  Two of three refusals cleared.
- Blast radius: `word/document.xml` changes on **112 of 244** documents (byte-identical on 132).
- Pixel screen on the first 6 changed documents: **6 measured, 6 same, 0 better, 0 worse**.
- Not landed: the corpus pass (`score-slice.py`, ~43 min) was never run.
- §7 correction: `FINDINGS/AUDIT-LINE-BOX-REPARAMETERISATION-16DEC-agent.md` refuted the
  layout-neutrality rationale (`LINE_BASE = 0.8` ⇒ residual `(1 − LINE_BASE) × delta` ≈ 1.89 pt at
  8.5 pt, 2.35 pt at 10.5 pt) and notes the writer had already rejected the same invariant at row
  level (`DocxWriter.java:9769-9775`: "writing `before = rowLineTw - box` … moved every cell 0.2 ×
  row pitch lower and 18_median_dy went 64 → 100 documents").

### 5. Corpus-wide with Google's measured floor (21 Dec → 25 Dec) — `tools/p2w-bench/linebox.py`

`FINDINGS/21DEC-THE-LINE-BOX-FLOOR-IS-1-15X-THE-FONT-SIZE-AND-THE-ARM-IS-NOT-LO-NEUTRAL-21DEC-fixer.md`
(commit `e45e8e887`). This is the arm in its purest form: **keep `lineRule="exact"`, raise `w:line`
to Google's floor `F = 11.5 × size_halfpoints` (1.15 × size), take `before' = before − (F − L)` so
`before' + L' == before + L`.**

- Mechanism, measured live: `415_inline_images` control line dy **+11.68 / +23.69**, rendered pitch
  32.01 pt against a 20.00 pt source; `12.66 pt = 1.15 × 11 pt` is what Google laid the 0.65 pt box as.
- Google, same document: control **41/42 FAIL** → arm **42/42 PASS**, dy −0.32 / −0.31, pitch 20.01 pt.
- LibreOffice, whole corpus, three forms:

| form | changed | measured | BETTER | WORSE | IDENTICAL | worst |
|---|---:|---:|---:|---:|---:|---|
| tier 1 + tier 2 | 135 | 134 | 25 | **78** | 31 | 0.00 → 79.90 |
| tier 1 only, clamped | 135 | 134 | 21 | **76** | 37 | 0.38 → 98.63 |
| payable only | 112 | 111 | 21 | **53** | 37 | 19.50 → 34.17 |

- Residual diagnosed: LibreOffice clamps an exact line box to ~0.93 × size while Google floors it at
  1.15 × — `415_inline_images` payable-only variant `w:before` 387 → 147, `w:line` 13 → 253 moved the
  line up 2.40 pt, i.e. LO advanced 205 twips (10.25 pt), not the 253 declared.
- **Landed DORMANT**: `linebox.py` wired into `corpus-convert.py` and `measure1.py`, active only with
  `P2W_LINEBOX=1` (tier 2 needs `P2W_LINEBOX_TIER2=1`; tier 2 refuted at corpus scale, 29 of 244 LO
  docs lose a check — commit `3d8e1502e`).

Then the corpus-wide Google measurement:

- `tools/p2w-bench/FINDINGS/22DEC-LINEBOX-TIER2-WAS-DEAD-CODE-ONE-DOC-CLEAN-IN-GOOGLE-AND-THE-CLASS-IS-19-NOT-47-22DEC-fixer.md`
  (commit `62eb3c5db`): the reachable class is **19** of the 47 solo-`18_displacement` documents (28
  have no exact line box at all); tier 2 implementation clears `415_inline_images` 41/42 → 42/42; on
  the six heaviest, magnitude drops but none clears (purchase-order med_dy 32.0 → 24.4 etc.).
- `tools/p2w-bench/FINDINGS/25DEC-TEXT-POSITION-ATTEMPT-10-THE-EXACT-LINE-BOX-PASS-DEFAULT-ON-GAINS-35-CHECKS-AND-COSTS-4-25DEC-fixer.md`
  (commit `9d5921319`) — the pass as a **default**, whole corpus, Google measured on all 99 changed
  documents: **99 of 99 measured, 0 refused**; clean **28 → 29**; **35 documents gained a check, 4
  lost one** (76_devanagari_table 44 → 43, balance-sheet-and-profit-loss 45 → 44,
  checkbox-acroform-08 39 → 38, script-telugu-03 36 → 35); LibreOffice 4 gain, **3 lose one**.
  Reverted; row closed at attempt 10/10.
- The remaining 13 of the 19 were measured the same day: **2 of 19 cleared** (`415_inline_images`,
  `41_coloured_headings_white_bg`), 0 lost, 0 refused.

### 6. One-document probes of the same construct (22–23 Dec)

- `tools/p2w-bench/FINDINGS/22DEC-THE-BODY-LINE-BOX-IS-THE-CONSTRUCT-GOOGLE-IGNORES-41-OF-42-MEASURED-fixer.md`
  (commit `c3026bab9`): `415_inline_images` **40/42 → 41/42** in Google, LO unchanged, not landed; a
  gated writer patch exists as `tools/p2w-bench/PATCHES/22DEC-body-line-box-gated.patch`
  (commit `91985c709`), reverted.
- `tools/p2w-bench/FINDINGS/GOOGLE-EXACT-LINEBOX-IS-2.29X-ITS-ASK-22DEC-fixer.md` (commit `65aa3b999`):
  Google delivers an exact box at **2.288 × L/20 pt** (L 115 → 175 delivered +6.86 pt; 115 → 415
  delivered +34.33 pt); both follow-on patches (auto-rule + autoEm, and moving the box into
  `w:before`) improve Google and wreck LO (n_out 5 → 68 of 88).
- `tools/p2w-bench/FINDINGS/23DEC-EXACT-RULE-HAIRLINE-CHARGED-AS-A-FULL-LINE-BOX-413-414-415-fixer.md`
  (commit `40d81e548`): the hairline exact box is charged as a full line box on 413/414/415.
- `tools/p2w-bench/FINDINGS/21DEC-THE-LINE-BOX-FLOOR-IS-1-15X...` also names `w:position` as the
  only remaining construct that moves ink inside an unchanged box.

## What was NOT this arm (do not confuse)

- `tools/p2w-bench/ARM-LINEFLOOR-20DEC.csv` + `20DEC-06_rect_paid_stamp_red_transparent-THE-FLOORED-LINE-BOX-ARM-IS-REFUTED-9-WORSE-11-REFUSED-20DEC-fixer.md`
  (commit `30be85b22`) is the **auto-branch floor** (`w:lineRule="auto"`, `-Dp2w.lineFloor=1`,
  `lineOut = max(round(size*20), lineOut)`): 63 documents, **9 worse, 11 page-count refused, 6
  better**, reverted. Its §7 records it as the third refutation of the "floored line" lever
  (15 Dec full-line, 16 Dec unit correction, 20 Dec one em).
- `FINDINGS/14DEC-FLOORED-BOX-DECLARED-EXACT-...` and `15DEC-FLOORED-EXACT-COSTS-17-GOOGLE-REFUSALS-...`
  declare the floored auto box `exact` at the *small* floored twip value, not raised to a normal one.
- The "auto box" arm (`w:line="240" w:lineRule="auto"` + `w:before` + top-margin) — the 24 Dec / 25 Dec
  arms the caller already knows; `-Dp2w.lineRule=auto|autoflow`, `-Dp2w.autoEm`, `-Dp2w.autoBox=advance`.
- `-Dp2w.pitchinline=1` (whole pitch into `w:line`, `w:before=0`) is a different construct.

## HAIRLINE_EM and clamping

- Definition: `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:288` —
  `private static final float HAIRLINE_EM = 0.069f;` (doc block above it explains the 0.069 em box).
- Use: `hairlinePt(float size)` at `DocxWriter.java:6750-6762`, returning
  `Math.min(HAIRLINE_EM * Math.max(1f, size), 0.6485f)` — i.e. **a ceiling of 0.6485 pt and a size
  floor of 1 pt**; there is **no minimum clamp on the line box**.
- The exact branch of `spacing()` (`DocxWriter.java:347-370`) writes `w:before="<beforeTw>"
  w:line="<lineTw>" w:lineRule="exact"` with `lineTw` coming straight from `hairlinePt`; the only
  other minimum anywhere is `Math.max(1L, round(hairlinePt(cellSz) * 20))` at `:10366` (one twip).
- In the auto branch the floor is `lineOut = (int) Math.max(1L, (long) beforeTw + lineTw)` (`:411-415`)
  — again one twip, not a normal line height.
- The only "hairline floor" that exists in the record is the external post-pass
  `tools/p2w-bench/linebox.py` (`F_FACTOR = 11.5`, raise `w:line` to `F = 11.5 × size_halfpoints`
  twips and subtract the same from `w:before`), and it is **off at HEAD**: `enabled()` returns
  `os.environ.get("P2W_LINEBOX", "0") == "1"` (`linebox.py:98-99`).
- Removing the 0.6485 ceiling was tested and refuted: `FINDINGS/04_cB-02-HAIRLINE-UNCLAMP-REFUTED-ON-303-1610-fixer.md`
  (70_magazine goes 6 → 17 runs out).
