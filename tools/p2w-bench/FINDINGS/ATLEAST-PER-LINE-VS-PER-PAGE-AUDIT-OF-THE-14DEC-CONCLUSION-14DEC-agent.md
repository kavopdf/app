# Is the 14 Dec "per-line growth" conclusion supported?

Reading audit of `tools/p2w-bench/FINDINGS/ATLEAST-LEAD-FIRES-ON-BOTH-PATHS-THE-OFFSET-IS-GONE-AND-THE-LEAD-IS-NOT-ONE-CONSTANT-14DEC-fixer.md`
(henceforth **14DEC**) against the repository's own measurements. Nothing was built, run or modified.
Repo cloned at `/scratch/work/CS`, `main`, HEAD `414492d`.

Note on paths: the repo carries **two** findings directories. `AUTO-BOX-1.45-FIXES-2-GOOGLE-AND-BREAKS-197-LO-13DEC-relay.md`
lives at `FINDINGS/` (repo root), not under `tools/p2w-bench/`; the atLeast findings live under
`tools/p2w-bench/FINDINGS/`. Both are cited by their real paths below.

**Verdict in one line.** The conclusion is **not supported**: on the only one of the four Indic documents
that has any per-line data it is *contradicted* by that data, on the other three it is *untested* (no
line-level measurement exists anywhere in the repo), and its central premise — that the residual is
per-line growth — is arithmetically incompatible with the ink metric it was derived from.

---

## THE TABLE OF MEASURED FACE LINE HEIGHTS

Every recorded measurement of a face's natural line height, in em, with the instrument that took it.
"LO" = LibreOffice; "G" = Google Docs (Drive import + PDF export).

| # | Family (as the repo names it) | em | Where measured (file:line) | Instrument / reader |
|---|---|---|---:|---|
| 1 | Noto Serif Devanagari | **1.555** | `tools/p2w-bench/FINDINGS/PAGE-COUNT-ATLEAST-WITH-THE-READER-FACE-GUARD-CLEARS-SIX-AND-AWAITS-THE-INK-CHECK-13DEC-fixer.md:20`; `.../ATLEAST-IS-THE-CONSTRUCT-GOOGLE-HONOURS-AND-THE-GUARD-IS-THE-READERS-FACE-13DEC-fixer.md:67,75`; patch `:92,112` | G, 5 independent advances identical to 0.001 em (`13DEC-GOOGLE-DISCARDS-W-LINE-ON-EXACT-AND-R-IS-1.55-ON-DEVANAGARI-agent.md:49,50,67`) |
| 2 | Noto Serif Devanagari | **1.552** | `.../THE-ATLEAST-ARM-MEASURED-ON-THE-INK-GATE-19-WORSE-AND-ITS-PAGE-FIRST-LEAD-IS-DEAD-13DEC-relay.md:81,82,129` | LO: `atLeast` floor probe, 16.30 pt at 10.5 pt, flat 16.3–16.4 pt for every `w:line` 9–15 pt (probe unnamed) |
| 3 | Noto Serif Devanagari | **1.55** | `FINDINGS/THE-AUTO-BOX-IS-THE-FACES-OWN-LINE-HEIGHT-NOT-A-CONSTANT-11DEC-fixer.md:96,99,100` | LO: four-ratio sweep on `script-devanagari-heavy-08` (share5 93.89 / 81.27 / **9.36** / 72.67 at r = 1.15/1.35/1.55/1.75); equals the face's own descriptor `(1150+400)/1000` |
| 4 | Liberation Serif / "times" | **1.277** | `tools/p2w-bench/calibrate.py:31,32`; `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:200,201,5777,9139`; patch `:113,114` | G only, 10 pt, `w:line` sweep. **No LibreOffice measurement of 1.277 is recorded.** |
| 5 | Liberation Sans | **1.164** | `.../PAGE-COUNT-ATLEAST-...-13DEC-fixer.md:22`; `.../ATLEAST-IS-THE-CONSTRUCT-...-13DEC-fixer.md:75,76`; patch `:115,117` | no number recorded against this family alone; inherited from row 8 |
| 6 | Arial | **1.164** (table) vs **1.150** vs **0.9583** vs **1.20 LO / 1.10 G** | table `.../PAGE-COUNT-ATLEAST-...:22`; 1.150 at `13DEC-GOOGLE-DISCARDS-...:11,48`; 0.9583 at `calibrate.py:31`; LO 12.00 pt at 10 pt = 1.20 and G 11.00 pt = 1.10 at `.../THE-CELL-LINE-BOX-IS-1-125EM-IN-BOTH-RENDERERS-13DEC-fixer.md:32` | four different instruments, four different numbers, none of them 1.164 |
| 7 | Helvetica | **1.164** (table) vs **1.223** | table `.../PAGE-COUNT-ATLEAST-...:22`; 1.223 at `calibrate.py:32` and `DocxWriter.java:200` | G, 10 pt |
| 8 | DejaVu (Sans/Serif) | **1.164** | `DocxWriter.java:8473,8474` — "the renderer expands `atLeast` to the face's 1.164 em", measured on `404_sudoku_grid`, LibreOffice 7.4.7.2 (`DocxWriter.java:8445,8446`), sz=16, **face not named at that line, and the measurement is inside a table row** (`DocxWriter.java:8454,8455`) | LO, cell/row context |
| 9 | DejaVu Sans (descriptor) | **1.1641** | `FINDINGS/ExplA-01-ExplA-02-NO-GOOGLE-FAMILY-IS-WITHIN-13-6-PERCENT-OF-DEJAVU-AND-NO-DOC-IS-CONDENSED-03DEC-fixer.md:29` (ascent 0.9282, descent 0.2358, lineGap 0) | arithmetic on the font program, not a render |
| 10 | DejaVu Sans (font map) | **1.164** | `FINDINGS/FONT-MAP-MEASURED-TABLE-28NOV-subagent.md:159`, column marked "inferred (model)" | model, not a render |
| 11 | DejaVu *as substituted by Google* | **1.215** (→Verdana) / **1.200** (→ArialMT) | `13DEC-GOOGLE-DISCARDS-...:41,42,43,44,45,46` | G, measured advances |
| 12 | Times New Roman | **1.170** (Times-Roman) / **1.149** | `calibrate.py:32`; `13DEC-GOOGLE-DISCARDS-...:11,51` (n=22) | G, 8.5–10 pt. The patch maps "times" to **1.277** (patch `:113`) |
| 13 | All five probed faces, in a CELL | **round(1.15 × size)** — Times 10 pt: LO 11.00 / G 12.00; Arial 10 pt: LO 12.00 / G 11.00; Liberation Serif 8 pt: LO 9.00 / G 10.00; DejaVu Sans 12 pt: LO 14.00 / G 15.00 | `.../THE-CELL-LINE-BOX-IS-1-125EM-IN-BOTH-RENDERERS-13DEC-fixer.md:24,25–46` | `probe-cellbox.py --lo` and `--google`, 5 faces × 5 sizes, both legs — the repo's only per-face, per-size, both-renderer table |
| 14 | "the reader's box", face unnamed | **1.16 LO / 1.20 G** | `tools/p2w-bench/FINDINGS/09DEC-GOOGLE-CHARGES-BEFORE-ON-TOP-OF-ITS-OWN-LINE-fixer.md:56,57` | pitch sweep on `313_power_of_attorney` (LO leg is a flow line) |
| 15 | Latin band, G | **1.149–1.217** | `13DEC-GOOGLE-DISCARDS-...:64,65,66` | G |
| 16 | "anything unmeasured" (default) | **1.20** | patch `:118,119` | **no measurement** — stated as "high enough to cover a Latin face's 1.15-1.17" |
| 17 | `AUTO_LINE_EM` default | **1.15** | `DocxWriter.java:180,181,259,260` | **no measurement** — "Generous: a tight exact height clips" |
| 18 | `GOOGLE_LINE_EM` | **1.18** | `DocxWriter.java:187,192` | one Latin 13 pt run, `41_coloured_headings_white_bg` (15.3 pt = 1.18 em) |

**No number recorded** for: Kannada, Telugu, Bengali, Malayalam, Tamil (`13DEC-GOOGLE-DISCARDS-...:68`
states Tamil explicitly as "not measured"), Gujarati, Gurmukhi, Oriya/Odia, Sinhala; the Lohit faces the
corpus actually uses (`.../THE-HEAD-CONTROL-ON-ALL-16-REFUSALS-...-14DEC-fixer.md:172`: Lohit-Devanagari,
Lohit-Bengali, Lohit-Gurmukhi); Noto Sans Devanagari (written by `script-devanagari-heavy-08` alongside
NotoSerifDevanagari, `.../THE-HEAD-CONTROL-...:173`); Effra; Courier New (G 1.049 at `calibrate.py:31`
only).

---

## QUESTION A — is there any recorded measurement that separates per-line growth from per-page offset
on the four Indic documents?

**No.** Not on four; on **one**, and it points the other way. On the other three: **no number recorded**.

* `script-devanagari-heavy-08` — two line-by-line measurements exist, both against it:
  1. **Pre-lead arm**, `.../THE-ATLEAST-ARM-MEASURED-ON-THE-INK-GATE-...-13DEC-relay.md:61–76`: line 1
     −6.70, line 2 −7.00, line 3 −6.70, line 4 −7.00, **last ink 631.40 → 624.70 = −6.70**. The finding's
     own reading at `:74–76`: *"the advance per line is identical in both … the offset is one per page and
     it does NOT accumulate."* A first-line delta equal to the last-line delta over a whole page is the
     definition of no accumulation.
  2. **Post-lead arm (14DEC)**, `:47–53` and `:176–181`: deltas −0.10, −0.50, −0.10, −0.50, −0.10. The
     five `y` values are `58.20/93.70/145.50/176.90/208.40` (HEAD) and `58.10/93.20/145.40/176.40/208.30`
     (arm). **Total advance over the four intervals is 150.20 pt in BOTH builds** — net per-line growth
     0.00 pt; the first-line delta (−0.10) and the fifth-line delta (−0.10) are identical. The individual
     advance deltas are −0.40 / +0.40 / −0.40 / +0.90, alternating in sign on a readout quantised to
     0.1 pt: that is jitter, not a slope.
* `script-telugu-03`, `script-bengali-02`, `script-malayalam-06` — **no number recorded at any line level.**
  They appear in the repo only as `share5` scores: `benchmarks/RANKING.csv` rows 118 / 124 / 107 (HEAD
  3.67 / 2.84 / 5.29), 14DEC `:67,68,69`, `13DEC-relay:44,45,47`, and `FINDINGS/THE-ONE-SHEET-AUTO-BOX-IS-NOT-FREE-ON-THE-FULL-CORPUS-15-DOCUMENTS-WORSE-12DEC-relay.md:42,45,46`. No render-pair
  diff, no advance measurement, no pitch table exists for any of the three.
* **The arithmetic that kills the premise.** `share5` is the share of source ink more than **5 px** from
  any ink in the render (`benchmarks/p2w.py:104` `SWEEP=[1,2,3,5,10]`, `:103` `DPI=150`, `:113` "150 DPI
  is 0.48 pt"), i.e. a displacement threshold of **5 × 0.48 = 2.40 pt**. Every offset 14DEC recorded on
  this document after the lead fix is **≤ 0.50 pt**. A ≤0.5 pt offset cannot move ink past a 2.40 pt
  threshold, so the recorded 1.69 → 5.58 (14DEC `:65`) is **not explained by the recorded y-deltas at
  all** — neither as per-line growth nor as a page offset. Nothing in the repo locates the ink that costs
  3.89 points on that page.
* One more piece of evidence *against* per-line growth, internal to 14DEC: the lead is applied to **one
  paragraph per page only** (patch `:159,160,161`: `pageFirst ? … : 0`, and `pageFirst` is captured at
  `DocxWriter.java:6497`/`:5535` per the patch `:197,219`). A single page-first lead cancelled the offset
  on lines 2–5 as well as line 1 (14DEC `:47–53`). A per-page quantity can only do that if the residual is
  per-line **constant**; if it were per-line growth, one page-first lead could not have zeroed it.

---

## QUESTION B — what per-family values does the repo actually have, and are any inconsistent with the
patch's 1.555 / 1.277 / 1.164 table?

The table is at patch `:91–95` and `:106–120`, repeated verbatim at
`.../PAGE-COUNT-ATLEAST-...-13DEC-fixer.md:19–24`. Its own header says *"Measured 13 Dec, per family, on
the reader both legs use"* (patch `:91`). **Six inconsistencies:**

1. **The Indic number is not the LibreOffice number.** 1.555 is a **Google** measurement (five advances,
   `13DEC-GOOGLE-DISCARDS-...:49,50,67`); the LibreOffice probe of the same face gives **1.552** and the
   finding that took it says so explicitly — *"the probe confirms 1.552 em for Noto Serif Devanagari
   against the table's 1.555"* (`13DEC-relay:129`). The 11 Dec LO sweep's optimum is **1.55**
   (`.../THE-AUTO-BOX-IS-THE-FACES-OWN-LINE-HEIGHT-...-11DEC-fixer.md:96`). Spread 1.550 / 1.552 / 1.555
   = 0.055 pt at 11 pt, 0.013 pt on `D = 0.4 em` — too small to explain anything, but the table is
   presented as one reader's number and is a blend of two.
2. **Two instruments in one table.** 1.277 is Google (`calibrate.py:31,32`); 1.164 is LibreOffice
   (`DocxWriter.java:8473`). Neither was re-measured on the other reader.
3. **Arial: 1.164 in the table, but 1.150 measured on Google** (`13DEC-GOOGLE-DISCARDS-...:11,48`,
   `bus-timetable`), **0.9583 at 10 pt** on Google (`calibrate.py:31`), and **1.20 LO / 1.10 G** at 10 pt
   in the cell probe (`.../THE-CELL-LINE-BOX-...:32`). Four numbers, none of them 1.164.
4. **Helvetica: 1.164 in the table, 1.223 measured** (`calibrate.py:32`; quoted again at
   `DocxWriter.java:200`). The table's own guard matches `helvetica` to 1.164 (patch `:115,116`).
5. **"times" → 1.277 is wrong on every measurement the repo has.** Times-Roman is 1.170
   (`calibrate.py:32`), Times New Roman 1.149 (`13DEC-GOOGLE-DISCARDS-...:11,51`), and in a cell LO 11.00 /
   G 12.00 at 10 pt (`.../THE-CELL-LINE-BOX-...:29`). The patch's `f.contains("times")` branch (patch
   `:113`) therefore over-states the Times family by ~0.11–0.13 em.
6. **DejaVu 1.164 is the source face's own descriptor, and the patch says that is the wrong quantity.**
   `1.1641` is DejaVu's `(ascent − descent)` (`ExplA-01-...:29`) and is labelled "inferred (model)" in the
   font map (`FONT-MAP-MEASURED-TABLE-28NOV-subagent.md:159`). Google does not have DejaVu: it lays
   **Verdana 1.215 / ArialMT 1.200** (`13DEC-GOOGLE-DISCARDS-...:41–46`). The patch's own javadoc says
   *"the descriptor is the wrong quantity … what a reader lays is the line height of the family the
   `w:rFonts` names"* (patch `:82–86`) and then keys the map on the PDF's face name (patch `:121`), which
   is the same error one level along. `.../THE-HEAD-CONTROL-...-14DEC-fixer.md:224` records the
   consequence: *"DejaVu is charged less, not more. 1.164 < 1.18."*
7. **The only per-face, per-size, both-renderer table in the repo disagrees with all of it.** In a cell,
   every face at every size lays `round(1.15 × size)` in both readers — 21 of 25 pairs identical to the
   point (`.../THE-CELL-LINE-BOX-IS-1-125EM-...-13DEC-fixer.md:40–46,57`). That is ~1.125–1.15 em, not
   1.277 or 1.164. (Caveat: a cell, and the finding itself notes the baseline-in-row differs from the
   baseline-in-line, `:89–93`.)

**What is *not* inconsistent.** The Indic 1.555 is corroborated three times independently (rows 1–3) and
the `D = 0.4 em` lead it drives reproduces the measured offset to 0.14 pt on the one document where both
sides exist: `0.4 × 1.555 × 11 = 6.84` pt against 6.70 measured (14DEC `:83,84,85`;
`13DEC-relay:82,83`).

**What has no measurement at all** and is nonetheless load-bearing for the four Indic documents: any
Telugu, Bengali or Malayalam face, and the 1.20 default. The four documents the conclusion rests on are
three faces the table has never measured.

---

## QUESTION C — is the 14 Dec conclusion supported, contradicted, or untested?

**Contradicted on the one document it has data for; untested on the other three; and unsupported as an
inference from its own numbers.** Four specific defects:

1. **The evidence cited for "per-line growth" is the evidence against it.** 14DEC `:205–208` says *"the
   residual is not the lead. It is the construct: `lineRule="atLeast"` lays `max(face's natural box,
   w:line)`, and on these pages some lines are declared at a pitch slightly below the face's natural box,
   so the reader grows them."* The measurement it puts beside that claim (`:47–53`, `:176–181`) shows
   total advance identical to 0.00 pt over the lines measured, and the first and fifth line off by the
   same −0.10. No line on that page is shown to grow.
2. **Structurally, that growth cannot occur under this patch without a guard mis-read.** The patch refuses
   the `atLeast` declaration whenever `pitchTw < naturalEm(face) × size × 20` (patch `:158`), and those
   paragraphs keep the hairline (`:166`, `atLeastBlocked++`). So growth needs `naturalEm(face)` to be
   *below* the height the reader actually lays. At 11 pt the guard's thresholds are 12.80 pt (1.164),
   14.05 pt (1.277) and 17.11 pt (1.555). The face the guard sees is `cols.get(0).runs.get(0).font` /
   `b.runs.get(0).font` (patch `:207,229`) — **the first run's face**, and `.../THE-HEAD-CONTROL-...-14DEC-fixer.md:220,222,223`
   records that on this very document *"`dominantFace` hands most of those paragraphs a Latin run (the
   document is NotoSans **and** NotoSerifDevanagari)"*. A Latin name on an Indic line puts the threshold
   at 12.80 instead of 17.11 and lets a 13–17 pt pitch be declared absolutely, where LO then lays 17.11 —
   real growth of up to 4.3 pt/line. That is a **guard** defect, not a property of the construct, and it
   is fixable by keying `naturalEm` on the run's own face.
3. **The step from "the lead cannot pay it" to "the construct is finished" does not follow.**
   14DEC `:201–203` shows the lead table leaves +3.89 / +0.89 / +0.35 / +3.24 standing — but those four
   numbers were measured with the **already-correct** Indic lead (14DEC `:194–197`), so they say nothing
   about whether a corrected *guard* would move them. The strongest claim the data supports is the narrow
   one: *a change to the Latin lead constant cannot pay the Indic four* — which is true and is what
   `gst-invoice` alone demonstrates (14DEC `:84,85,198`).
4. **The ink numbers are unexplained by the geometry that was measured.** 3.89 points of `share5` needs
   >2.40 pt of displacement (Question A); the recorded displacements are ≤0.50 pt. Until that gap is
   closed, "per-line growth" is a hypothesis with no measured support and one measured contradiction.

**Also worth recording, because it bears on the alternative explanation:** the two arms 14DEC tried to
narrow the construct (`atLeastCells()` false, and skipping `foldTopGapIntoMargin`) both produced **exactly
5.58 → 12.10** on `script-devanagari-heavy-08` (14DEC `:102,103,109`) — the same number for two unrelated
changes, which reads as a floor in the instrument rather than two separate mechanisms. Neither was run
against `telugu-03`, `bengali-02` or `malayalam-06`.

---

## THE ONE MEASUREMENT THAT WOULD SETTLE IT

**Read the last line, not the first five.** One render pair per document, four documents, no corpus build.

**Documents** (all `pages=1`, so all inside the patch's `SOURCE_PAGES <= 2` scope, patch `:62,63`):
`script-devanagari-heavy-08` (`benchmarks/RANKING.csv:148`), `script-telugu-03` (`:118`),
`script-bengali-02` (`:124`), `script-malayalam-06` (`:107`).

**Builds** — two, nothing else:
1. control: the tree at `a8562a56bb5e7cb3`, no flags;
2. arm: `git apply tools/p2w-bench/FINDINGS/patches/atleast-lead-on-both-flow-paths-AND-LATIN-DESCENT-UNSOLVED-14DEC-fixer.patch`
   (`lineMode()` already defaults to `atleast`, patch `:10`), `bash tools/p2w-bench/build-engine.sh`,
   `ATLEAST_DESCENT_EM = 0.4` left at its default (patch `:126,127`).

**Convert and render:** one document at a time with `measure1.py` (or `ConvertOne`), then render both
`.docx` in the same LibreOffice (`lo-7.4.7.2-c2cb43f9c758a342`, the renderer in `RANKING.csv`) and export
PDF. Pair **every** text line by its text with PyMuPDF span origins — the method already used at 14DEC
`:44,45` and at `FINDINGS/18-ROW-PITCH-DRIFT-NOT-LINE-BOX-04DEC-fixer.md:13–16`.

**Numbers to read off, per document:**
1. `Δ₁` = arm − HEAD for the **first** text line;
2. `Δₙ` = arm − HEAD for the **last** text line on the page (this is the number nobody has taken; the
   closest precedent is the pre-lead `last ink 631.40 → 624.70`, `13DEC-relay:71`);
3. `b` = least-squares slope of `Δ` against line index, in pt/line (the statistic
   `18-ROW-PITCH-DRIFT-NOT-LINE-BOX-04DEC-fixer.md:30–34` uses for exactly this question);
4. the patch's `atLeastBlocked` count and, for each declared-`atLeast` line, the face name the guard
   resolved (`cols.get(0).runs.get(0).font`, patch `:207`), so a Latin name on an Indic line is visible.

**Confirms per-line growth iff** all three hold: `|b| ≥ 0.05 pt/line` **and** `|Δₙ − Δ₁| ≥ 2.40 pt` (one
`share5` pixel at 150 DPI, `benchmarks/p2w.py:103,113`) **and** the sign of `b` matches
`(naturalEm(face) − pitch)` for the lines the guard declared. On `script-devanagari-heavy-08` the
prediction to beat is the recorded `Δ₁ = Δ₅ = −0.10` (14DEC `:180`).

**Refutes per-line growth iff** `|b| < 0.05` **and** `|Δₙ − Δ₁| < 0.5 pt` on a document whose `share5`
still rises (1.69 → 5.58). Then the residual is not line pitch at all, and the ink must be located in the
other two dimensions before any further lead or guard work — most cheaply by re-running the same pairing
on `x` and by counting lines whose guard-resolved face is Latin on an Indic page.

**What this does and does not decide.** It settles per-line versus per-page on all four documents. It does
**not** settle whether the construct can land: if the guard mis-read is the cause, the next build is
`naturalEm` keyed on the run's own face (not `runs.get(0)`), and that arm is unmeasured.
