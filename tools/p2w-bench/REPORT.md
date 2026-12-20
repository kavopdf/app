# Fixer report - 2026-12-20 23:01

```
# P2W Fixer - Run Report

**21 Dec 2026 · slot 23:01 → running IST · 59 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **3** documents - one class fix finishes each outright |
| 2 checks from clean | 2 documents |
| 3 or more | 13 documents |

## Progress

| Check-instances passing | **9746** of 10595 (92.0%) on 243 documents |
| Check-instances still failing | **849** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify engines: 1 engine over the 1 row(s) that are not this tree's document vs 243 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; restamped rows: 1 of 158 restamped row(s) do NOT carry the tree's document bytes: legal-pleading-us-02 vs those verdicts are inherited for a DIFFERENT document and are not true of this engine - re-measure them |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:53 | **reverted** | None/None | p2w.floorSolve=1: DocxWriter spacing() floored branch wrote line=pitchTw under lineRule=auto, so the reader advances pitchTw/240 x its own line height - the pitch is scaled by boxTw/240 (x0.72 at 7.5p |

## Why nothing moved, in this run's own words

> # Why nothing moved: no document became clean this run
>
> **Stage B** — Google refusals 0 of 243, LibreOffice 0 of 244, pending 184 at the claim. So the pending
> list was the work, and row 1 of it was taken.
>
> Row 1 is `regression:06_rect_paid_stamp_red_transparent`, `share5` 0.00 on the 15 Nov baseline and
> 3.66 now, at 4 attempts of 5. The previous run left it deliberately unspent because the general form
> of its fix touched every table that follows prose. This run did not guess at that shape. It read the
> engine's own numbers first:
>
>     P2W_JAVA_OPTS="-Dp2w.traceLines=/scratch/work/trace.tsv" measure1.py 06_rect_...
>
>     1 flowRow     y=350.00  before=314 line=12   Sub Total
>     1 flowFromBox y=356.00  before=109 line=10   Amount in words: Rupees One Thousand Three H
>     1 flowRow     y=363.00  before=129 line=12   Discount 5%
>     1 flowFromBox y=370.00  before=129 line=11   Pharmacist: K. Ramesh, D.Pharm  •  Reg. No.
>     1 flowRow     y=376.00  before=108 line=12   CGST 6%
>     1 flowFromBox y=384.00  before=149 line=10   Store timing: 8:00 AM to 10:00 PM, all days
>     1 flowRow     y=389.00  before=89  line=12   SGST 6%
>     1 flowFromBox y=398.00  before=169 line=10   Prescription No. 4471 dt. 02-09-2025 — Dr. S
>     1 flowRow     y=415.00  before=328 line=13   NET AMOUNT
>     1 flowFromBox y=430.00  before=290 line=10   Goods once sold are not returnable. Keep med
>
> That is the diagnosis, and it is not the one the previous finding guessed. The page's two columns are
> laid as **one flow**, so each line's pitch is the gap to the line *beside* it — 5.95 to 8.95 pt under
> 7.5 to 8.5 pt type. Every one is under one line box, so `DocxWriter.spacing()` floors it and emits
> `w:lineRule="auto"` with `w:before="0"`:
>
>     <w:spacing … w:before="0" w:after="0" w:line="119" w:lineRule="auto"/>   Amount in words …
>
> Under `auto` a reader advances `line/240 × its own line height`, not the pitch in twips. The pitch is
> therefore scaled, once per floored paragraph, and ten of them is the 9 pt compression the pixel
> measurement reads. Word-level positions, source against render: −1.2, −3.3, −4.8, −5.3, −8.2, −8.3,
> −9.2, −9.4, −8.7 pt. Cumulative and uniform, which is what a per-line scaling looks like.
>
> So the attempt was a change, not a reading: solve `lineOut` so the advance equals the pitch the page
> drew. Built, and the row closed —
>
>     06_rect_paid_stamp_red_transparent   share5 0.00  share10 0.00  median 0.96  max 2.40  clean/none
>
> — and then the full corpus was measured on **both** arms, all 244 documents, one JVM per document:
>
>     BETTER 51    SAME 178    WORSE 14
>
> Best movers: `66_two_col_footnotes_bottom` 78.06 → 2.92, `312_affidavit_stamp_paper` 64.13 → 1.99,
> `gst-invoice-horizontal-rules-only` 46.21 → 0.38, `eq-inline-01` 38.86 → 6.16,
> `53_single_space_body_15_headings` 13.10 → 0.00, `322_mutual_fund_factsheet` 7.04 → 0.00.
>
> And the 14 that block it: `46_chart_coloured_labels_body_text` 7.30 → **57.66**, `350_question_paper`
> 58.96 → 66.46, `55_sidebar_box_beside_body` 27.54 → 34.13, `70_magazine_drop_cap_photo_caption`
> 32.69 → 37.00, `journal-2col-with-footnotes` 45.94 → 48.13, `382_architecture_diagram` 9.88 → 11.82,
> `374_org_chart` 5.47 → 7.37, `332_bom_on_drawing` 10.67 → 12.08,
> `report-2col-table-spanning-both-columns` 42.37 → 43.39, `Prakashan_Print_Fidelity_Handbook` 68.08 →
> 68.87, `price-list-2col-dense-right-aligned` 2.66 → 3.32, `353_admit_card` 1.22 → 1.82, `eq-mixed-06`
> 70.67 → 70.86, `price-list-right-aligned-amounts` 2.08 → 2.18. None of the 14 changes page count on
> either renderer, so this is not a Stage A trade — it is a Stage B regression.
>
> Two narrowings were built and measured rather than reasoned about. Gate on the pitch being at least
> half a type size: `46_chart` 57.66 → 29.80. Add `beforeTw > 0` on top: `46_chart` 29.80, unchanged.
> Neither contains it, and diffing `word/document.xml` between the arms says why: non-floored paragraphs
> move too (`w:before` 86 → 91, 442 → 454, 2018 → 2059) because `resync()` re-syncs to what was written,
> so **one solved line moves the `before` of every line after it on the page**. A predicate on the
> floored line cannot contain a cascade that starts there.
>
> Under the 19 Dec hard rule there is no trade to accept, so the engine change was reverted in this run:
> `git checkout` the file, rebuild to `8c70c77ab0a19600`, `06_rect` measures 3.66 again,
> `regress.py --check` **PASS**. The row is recorded at attempt 5 of 5 and SKIPPED — closed by evidence,
> which is one of the two ways a row may close.
>
> **What this run did move is the answer to the question the previous run could not answer.** It is not
> "shrink the over-charged `w:before` chain" and it is not a ratio fitted to five points. It is that the
> floored auto line scales the pitch, and the repository already owns the gate that separates the pages
> this arm may move from the pages it may not: `DocxWriter.loFaceEm()` returns `-1` for an unmeasured
> face, and this file's own comment records that gate being measured to remove `350_question_paper` —
> the second-worst row in the regression list above. The next attempt solves
> `lineOut = round(12 × pitchTw / (em × size))`, gated on `loFaceEm(face) >= 0` with `Arial` mapped to
> Liberation Sans's 1.1509, and corrects `spacingTw` so the solved line is not charged as extra page
> height. Both arms, full corpus, 0 worse, or it does not land.
>
> The honest sentence is: 51 documents better, 14 worse, nothing landed. That is a finding, and it is
> in `FINDINGS/20DEC-FLOORSOLVE-THE-FLOORED-AUTO-LINE-SCALES-THE-PITCH-20DEC-fixer.md`.

### The run before this one said

> # Why nothing moved: no document became clean this run
>
> **Stage B** (google refusals 0 of 244, libreoffice 0 of 244, pending 191 at the claim). No engine
> attempt was made, and the reason is a measurement, not a preference.
>
> 1. **The tree was unbuilt and unmeasured when this run claimed it.** `gverify.py --report` read
> "google 194 of 194, libreoffice 242 of 244" measured against engine `a252139c6eb989ca` while the
> tree hashed `52aee07e3fb0f26f`, and 65 of 244 verdicts carried a `word/document.xml` hash whose
> `.docx` was not on the pod at all. OWNERSHIP 4b is explicit: on an unmeasured tree, re-measuring
> the corpus is the only work, and a run that lands a change on it makes the numbers wronger.
> So the slot went there: `pod-prep.sh` (244/244 converted), `score-slice.py` to DONE (243/243),
> `rank.py`, `corpus-changed.py --record`. Both halves now read 244 of 244 on the tree engine.
>
> 2. **The commit gate refused the first honest result, and the refusal was a real pipeline defect,
> not noise.** `regress.py --check` printed REFUSED on four documents that this run had not touched
> (`scan-form-shadow-06` 0.84 -> 0.90, `scan-tilted-08` 0.17 -> 0.23, `scan-form-clean-05` 1.06 ->
> 1.39, `hand-note-ruled-01` 13.88 -> 14.23). Re-measuring two of them twice with `measure1.py`
> returned the same numbers both times, so the movement is between two pods' LibreOffice runs, not
> within one. The gate already knows how to say that - it excuses a document whose `.docx` content
> this build did not change - but only when `corpus-changed.py --record` has been run, which is the
> step OWNERSHIP 4b names and no cron prompt performs. Recorded: 1 of 244 moved, the gate then
> printed the four as UNCHANGED-BYTES and PASSed. Nothing was silenced; every excused row is printed
> with both numbers.
>
> 3. **Row 1 was left with one attempt and this run did not spend it blind.** `regression:06_rect_
> paid_stamp_red_transparent` stands at 4 of 5. Its last attempt is the only budget it has, the
> general form of its fix (shrink the over-charged `w:before` chain) touches every table that
> follows prose, and the two arms already measured on that shape this week were 4 worse/7 better and
> 3 better/7 worse. Under the 19 Dec hard rule no trade lands, so a fifth build without a mechanism
> that is right on 243 other documents is a wasted attempt, not progress. The mechanism to
> instrument is written down in `FINDINGS/20DEC-ROW1-THE-10.66PT-ENTERS-ABOVE-THE-TABLE-IN-THREE-
> STEPS-20DEC-fixer.md`: read `-Dp2w.debugFlow`'s five boxes above this table and compare them with
> the five measured ones, instead of fitting a ratio to five points.
>
> **What did move is the truth of every number in this repo**: 185 pending rows instead of 191, 160 of
> them patch-closeable instead of 128, Google clean 21 of 244 and LibreOffice clean 70 of 244 both on
> the engine in the tree, and a commit (`ae5659db0`) that says so.
>
>
> # Why nothing moved: no document became clean this run
>
> **Stage B** (google refusals 0 of 244, libreoffice 0 of 244, pending 191 at the claim). No engine
> attempt was made, and the reason is a measurement, not a preference.
>
> 1. **The tree was unbuilt and unmeasured when this run claimed it.** `gverify.py --report` read
> "google 194 of 194, libreoffice 242 of 244" measured against engine `a252139c6eb989ca` while the
> tree hashed `52aee07e3fb0f26f`, and 65 of 244 verdicts carried a `word/document.xml` hash whose
> `.docx` was not on the pod at all. OWNERSHIP 4b is explicit: on an unmeasured tree, re-measuring
> the corpus is the only work, and a run that lands a change on it makes the numbers wronger.
> So the slot went there: `pod-prep.sh` (244/244 converted), `score-slice.py` to DONE (243/243),
> `rank.py`, `corpus-changed.py --record`. Both halves now read 244 of 244 on the tree engine.
>
> 2. **The commit gate refused the first honest result, and the refusal was a real pipeline defect,
> not noise.** `regress.py --check` printed REFUSED on four documents that this run had not touched
> (`scan-form-shadow-06` 0.84 -> 0.90, `scan-tilted-08` 0.17 -> 0.23, `scan-form-clean-05` 1.06 ->
> 1.39, `hand-note-ruled-01` 13.88 -> 14.23). Re-measuring two of them twice with `measure1.py`
> returned the same numbers both times, so the movement is between two pods' LibreOffice runs, not
> within one. The gate already knows how to say that - it excuses a document whose `.docx` content
> this build did not change - but only when `corpus-changed.py --record` has been run, which is the
> step OWNERSHIP 4b names and no cron prompt performs. Recorded: 1 of 244 moved, the gate then
> printed the four as UNCHANGED-BYTES and PASSed. Nothing was silenced; every excused row is printed
> with both numbers.
>
> 3. **Row 1 was left with one attempt and this run did not spend it blind.** `regression:06_rect_
> paid_stamp_red_transparent` stands at 4 of 5. Its last attempt is the only budget it has, the
> general form of its fix (shrink the over-charged `w:before` chain) touches every table that
> follows prose, and the two arms already measured on that shape this week were 4 worse/7 better and
> 3 better/7 worse. Under the 19 Dec hard rule no trade lands, so a fifth build without a mechanism
> that is right on 243 other documents is a wasted attempt, not progress. The mechanism to
> instrument is written down in `FINDINGS/20DEC-ROW1-THE-10.66PT-ENTERS-ABOVE-THE-TABLE-IN-THREE-
> STEPS-20DEC-fixer.md`: read `-Dp2w.debugFlow`'s five boxes above this table and compare them with
> the five measured ones, instead of fitting a ratio to five points.
>
> **What did move is the truth of every number in this repo**: 185 pending rows instead of 191, 160 of
> them patch-closeable instead of 128, Google clean 21 of 244 and LibreOffice clean 70 of 244 both on
> the engine in the tree, and a commit (`ae5659db0`) that says so.
>
>
> # Why nothing moved: no document became clean this run
>
> **Stage B** (google refusals 0 of 244, libreoffice 0 of 244, pending 191 at the claim). No engine
> attempt was made, and the reason is a measurement, not a preference.
>
> 1. **The tree was unbuilt and unmeasured when this run claimed it.** `gverify.py --report` read
> "google 194 of 194, libreoffice 242 of 244" measured against engine `a252139c6eb989ca` while the
> tree hashed `52aee07e3fb0f26f`, and 65 of 244 verdicts carried a `word/document.xml` hash whose
> `.docx` was not on the pod at all. OWNERSHIP 4b is explicit: on an unmeasured tree, re-measuring
> the corpus is the only work, and a run that lands a change on it makes the numbers wronger.
> So the slot went there: `pod-prep.sh` (244/244 converted), `score-slice.py` to DONE (243/243),
> `rank.py`, `corpus-changed.py --record`. Both halves now read 244 of 244 on the tree engine.
>
> 2. **The commit gate refused the first honest result, and the refusal was a real pipeline defect,
> not noise.** `regress.py --check` printed REFUSED on four documents that this run had not touched
> (`scan-form-shadow-06` 0.84 -> 0.90, `scan-tilted-08` 0.17 -> 0.23, `scan-form-clean-05` 1.06 ->
> 1.39, `hand-note-ruled-01` 13.88 -> 14.23). Re-measuring two of them twice with `measure1.py`
> returned the same numbers both times, so the movement is between two pods' LibreOffice runs, not
> within one. The gate already knows how to say that - it excuses a document whose `.docx` content
> this build did not change - but only when `corpus-changed.py --record` has been run, which is the
> step OWNERSHIP 4b names and no cron prompt performs. Recorded: 1 of 244 moved, the gate then
> printed the four as UNCHANGED-BYTES and PASSed. Nothing was silenced; every excused row is printed
> with both numbers.
>
> 3. **Row 1 was left with one attempt and this run did not spend it blind.** `regression:06_rect_
> paid_stamp_red_transparent` stands at 4 of 5. Its last attempt is the only budget it has, the
> general form of its fix (shrink the over-charged `w:before` chain) touches every table that
> follows prose, and the two arms already measured on that shape this week were 4 worse/7 better and
> 3 better/7 worse. Under the 19 Dec hard rule no trade lands, so a fifth build without a mechanism
> that is right on 243 other documents is a wasted attempt, not progress. The mechanism to
> instrument is written down in `FINDINGS/20DEC-ROW1-THE-10.66PT-ENTERS-ABOVE-THE-TABLE-IN-THREE-
> STEPS-20DEC-fixer.md`: read `-Dp2w.debugFlow`'s five boxes above this table and compare them with
> the five measured ones, instead of fitting a ratio to five points.
>
> **What did move is the truth of every number in this repo**: 185 pending rows instead of 191, 160 of
> them patch-closeable instead of 128, Google clean 21 of 244 and LibreOffice clean 70 of 244 both on
> the engine in the tree, and a commit (`ae5659db0`) that says so.
>
>
> # Why nothing moved: no document became clean this run
>
> **Stage B** (google refusals 0 of 244, libreoffice 0 of 244, pending 191 at the claim). No engine
> attempt was made, and the reason is a measurement, not a preference.
>
> 1. **The tree was unbuilt and unmeasured when this run claimed it.** `gverify.py --report` read
> "google 194 of 194, libreoffice 242 of 244" measured against engine `a252139c6eb989ca` while the
> tree hashed `52aee07e3fb0f26f`, and 65 of 244 verdicts carried a `word/document.xml` hash whose
> `.docx` was not on the pod at all. OWNERSHIP 4b is explicit: on an unmeasured tree, re-measuring
> the corpus is the only work, and a run that lands a change on it makes the numbers wronger.
> So the slot went there: `pod-prep.sh` (244/244 converted), `score-slice.py` to DONE (243/243),
> `rank.py`, `corpus-changed.py --record`. Both halves now read 244 of 244 on the tree engine.
>
> 2. **The commit gate refused the first honest result, and the refusal was a real pipeline defect,
> not noise.** `regress.py --check` printed REFUSED on four documents that this run had not touched
> (`scan-form-shadow-06` 0.84 -> 0.90, `scan-tilted-08` 0.17 -> 0.23, `scan-form-clean-05` 1.06 ->
> 1.39, `hand-note-ruled-01` 13.88 -> 14.23). Re-measuring two of them twice with `measure1.py`
> returned the same numbers both times, so the movement is between two pods' LibreOffice runs, not
> within one. The gate already knows how to say that - it excuses a document whose `.docx` content
> this build did not change - but only when `corpus-changed.py --record` has been run, which is the
> step OWNERSHIP 4b names and no cron prompt performs. Recorded: 1 of 244 moved, the gate then
> printed the four as UNCHANGED-BYTES and PASSed. Nothing was silenced; every excused row is printed
> with both numbers.
>
> 3. **Row 1 was left with one attempt and this run did not spend it blind.** `regression:06_rect_
> paid_stamp_red_transparent` stands at 4 of 5. Its last attempt is the only budget it has, the
> general form of its fix (shrink the over-charged `w:before` chain) touches every table that
> follows prose, and the two arms already measured on that shape this week were 4 worse/7 better and
> 3 better/7 worse. Under the 19 Dec hard rule no trade lands, so a fifth build without a mechanism
> that is right on 243 other documents is a wasted attempt, not progress. The mechanism to
> instrument is written down in `FINDINGS/20DEC-ROW1-THE-10.66PT-ENTERS-ABOVE-THE-TABLE-IN-THREE-
> STEPS-20DEC-fixer.md`: read `-Dp2w.debugFlow`'s five boxes above this table and compare them with
> the five measured ones, instead of fitting a ratio to five points.
>
> **What did move is the truth of every number in this repo**: 185 pending rows instead of 191, 160 of
> them patch-closeable instead of 128, Google clean 21 of 244 and LibreOffice clean 70 of 244 both on
> the engine in the tree, and a commit (`ae5659db0`) that says so.
>
>
> # Why nothing moved: no document became clean this run
>
> **Stage B** (google refusals 0 of 244, libreoffice 0 of 244, pending 185). One row worked:
> `regression:06_rect_paid_stamp_red_transparent`, attempt 4 of 5 — and it was an ARM, not a reading:
> a real engine change, built, converted, and rendered in Google on every document it touched.
>
> It moved nothing because **the arm was refuted by measurement and reverted in the same run**:
>
> * `p2w.lineFloor=1` (floor a floored auto line box at one em, `DocxWriter.java:412` — the 20 Dec
> finding's section 5c, verbatim) changed the bytes of **63 of the 68** documents that carry a floored
> line.
> * All 63 were rendered in Google through the real Drive loop (`gcheck.py` against release
> `p2w-arm-linefloor-20dec-fixer`, 63 assets, instrument `gverify.collect()`).
> * **9 documents lost a check**, **11 were REFUSED** (page count changed — they are page-count clean
> today), 6 gained a check, 37 were unchanged.
>
> Two rules refuse that, and neither admits a trade: hard rule 4d (19 Dec — no document gets worse on
> any check, ever) and the final order's stage A (a refusal means the page the user opens is the wrong
> number of pages; refusals are 0 today and this arm makes them 11). So the change came out: the engine
> was rebuilt to `52aee07e3fb0f26f`, the corpus re-converted (244), `regress.py --check` prints **PASS**,
> and the tree was pushed.
>
> **What this run bought is a third refutation of the same lever.** The 15 Dec variant (the floored line
> as a full line) cleared 3 LO refusals and made 6 Google ones; the 16 Dec variant (the floor's unit
> corrected from twips to 240ths) improved 9 and worsened 2; this one is 9 worse / 11 refused / 6 better.
> Three variants, three trades — the record is in
> `FINDINGS/20DEC-06_rect_paid_stamp_red_transparent-THE-FLOORED-LINE-BOX-ARM-IS-REFUTED-9-WORSE-11-REFUSED-20DEC-fixer.md`
> section 7, which a fourth run must read before building a fourth variant.
>
> **The one thing that would have changed the answer**: measuring the 63 in Google is what made this a
> refutation instead of a "probably fine" patch. A run that had landed it on the row-1 hand-edit evidence
> (37/42 → 39/42) would have put 11 refusals and 9 worse documents into the corpus.
>
>
> # Why nothing moved: no document became clean this run
>
> **Stage B** (google refusals 0 of 244, libreoffice 0 of 244, pending 185). One row worked:
> `regression:06_rect_paid_stamp_red_transparent`, attempt 4 of 5 — and it was an ARM, not a reading:
> a real engine change, built, converted, and rendered in Google on every document it touched.
>
> It moved nothing because **the arm was refuted by measurement and reverted in the same run**:
>
> * `p2w.lineFloor=1` (floor a floored auto line box at one em, `DocxWriter.java:412` — the 20 Dec
> finding's section 5c, verbatim) changed the bytes of **63 of the 68** documents that carry a floored
> line.
> * All 63 were rendered in Google through the real Drive loop (`gcheck.py` against release
> `p2w-arm-linefloor-20dec-fixer`, 63 assets, instrument `gverify.collect()`).
> * **9 documents lost a check**, **11 were REFUSED** (page count changed — they are page-count clean
> today), 6 gained a check, 37 were unchanged.
>
> Two rules refuse that, and neither admits a trade: hard rule 4d (19 Dec — no document gets worse on
> any check, ever) and the final order's stage A (a refusal means the page the user opens is the wrong
> number of pages; refusals are 0 today and this arm makes them 11). So the change came out: the engine
> was rebuilt to `52aee07e3fb0f26f`, the corpus re-converted (244), `regress.py --check` prints **PASS**,
> and the tree was pushed.
>
> **What this run bought is a third refutation of the same lever.** The 15 Dec variant (the floored line
> as a full line) cleared 3 LO refusals and made 6 Google ones; the 16 Dec variant (the floor's unit
> corrected from twips to 240ths) improved 9 and worsened 2; this one is 9 worse / 11 refused / 6 better.
> Three variants, three trades — the record is in
> `FINDINGS/20DEC-06_rect_paid_stamp_red_transparent-THE-FLOORED-LINE-BOX-ARM-IS-REFUTED-9-WORSE-11-REFUSED-20DEC-fixer.md`
> section 7, which a fourth run must read before building a fourth variant.
>
> **The one thing that would have changed the answer**: measuring the 63 in Google is what made this a
> refutation instead of a "probably fine" patch. A run that had landed it on the row-1 hand-edit evidence
> (37/42 → 39/42) would have put 11 refusals and 9 worse documents into the corpus.
>
>
>
>
> # Why nothing moved: no document became clean this run
>
> **Stage B, refusals 0 on both renderers, pending 184. One row worked: `regression:06_rect_paid_stamp_red_transparent`.**
>
> Nothing moved because the run did not land an engine change, and the reason is not lack of a lead — it is
> the hard rule and the size of the measurement the lead needs.
>
> 1. **The row's defect was localised, with numbers, and the localisation is a measured arm, not a theory.**
> The tree's `.docx` scores 37/42 in Google (`med_dy 10.6`, `n_out 101/108`). A hand-edited copy with three
> `w:before` values cut by exactly the over-charge the two renders measure — 96→60, 85→26, spacer 135→9,
> 221 twips in all — scores **39/42**: `18_displacement` and `59_shape_anchor` both clear, and every span on
> the page comes back to within ±0.4 pt of the source from +10.66 pt.
>
> 2. **The fix cannot be landed as a hand edit, and the general form is a corpus-wide change.** The two
> mechanisms are (a) the engine's per-paragraph line box — a single constant 1.15 em for every face (measured per-face in Google: Arial 1.1500, NotoSans 1.3620,
> NotoSerifDevanagari 1.5550) — and (b) the pre-table spacer's `w:line`, drawn at 4.4–4.6× its declaration here
> and 1.82× on `59_landscape_mixed_portrait`. Neither is a constant, so neither can be landed as a
> coefficient. Both touch every table that follows prose.
>
> 3. **Landing that shape needs a measurement this run did not have**: build, convert all 244, diff the bytes,
> render every changed document in Google, refuse on the first document that gains a check. 19 Dec measured
> exactly this shape at 4 worse / 7 better and reverted it; 20 Dec measured `SPACER_SPEND_FRAC 1.00` at 3
> better / 7 worse and reverted it. The hard rule of 19 Dec admits no trade, so an arm that is right on this
> document and unmeasured on 243 others cannot go in.
>
> 4. **What did move is information.** `pending.py` was describing 65 of the 244 regression rows with only the
> first four of their failing checks — row 1 hid `59_shape_anchor` entirely. That is fixed and committed
> (`c06d5c08f`), and it is why this run could see the check nobody had looked at.
>
> The next run's step 1 is written down in the finding: instrument the engine's own box computation
> (`-Dp2w.debugFlow`) and compare its five boxes above this table with the five measured here, rather than
> fitting a ratio to five points.
>
>
> # Why nothing moved: no document became clean this run
>
> **Stage B, refusals 0 on both renderers, pending 184. One row worked: `regression:06_rect_paid_stamp_red_transparent`.**
>
> Nothing moved because the run did not land an engine change, and the reason is not lack of a lead — it is
> the hard rule and the size of the measurement the lead needs.
>
> 1. **The row's defect was localised, with numbers, and the localisation is a measured arm, not a theory.**
> The tree's `.docx` scores 37/42 in Google (`med_dy 10.6`, `n_out 101/108`). A hand-edited copy with three
> `w:before` values cut by exactly the over-charge the two renders measure — 96→60, 85→26, spacer 135→9,
> 221 twips in all — scores **39/42**: `18_displacement` and `59_shape_anchor` both clear, and every span on
> the page comes back to within ±0.4 pt of the source from +10.66 pt.
>
> 2. **The fix cannot be landed as a hand edit, and the general form is a corpus-wide change.** The two
> mechanisms are (a) the engine's per-paragraph line box — a single constant 1.15 em for every face (measured per-face in Google: Arial 1.1500, NotoSans 1.3620,
> NotoSerifDevanagari 1.5550) — and (b) the pre-table spacer's `w:line`, drawn at 4.4–4.6× its declaration here
> and 1.82× on `59_landscape_mixed_portrait`. Neither is a constant, so neither can be landed as a
> coefficient. Both touch every table that follows prose.
>
> 3. **Landing that shape needs a measurement this run did not have**: build, convert all 244, diff the bytes,
> render every changed document in Google, refuse on the first document that gains a check. 19 Dec measured
> exactly this shape at 4 worse / 7 better and reverted it; 20 Dec measured `SPACER_SPEND_FRAC 1.00` at 3
> better / 7 worse and reverted it. The hard rule of 19 Dec admits no trade, so an arm that is right on this
> document and unmeasured on 243 others cannot go in.
>
> 4. **What did move is information.** `pending.py` was describing 65 of the 244 regression rows with only the
> first four of their failing checks — row 1 hid `59_shape_anchor` entirely. That is fixed and committed
> (`c06d5c08f`), and it is why this run could see the check nobody had looked at.
>
> The next run's step 1 is written down in the finding: instrument the engine's own box computation
> (`-Dp2w.debugFlow`) and compare its five boxes above this table with the five measured here, rather than
> fitting a ratio to five points.
>
>
> # Why nothing moved: no document became clean this run
>
> **Stage B, refusals 0 on both renderers, pending 184. One row worked: `regression:06_rect_paid_stamp_red_transparent`.**
>
> Nothing moved because the run did not land an engine change, and the reason is not lack of a lead — it is
> the hard rule and the size of the measurement the lead needs.
>
> 1. **The row's defect was localised, with numbers, and the localisation is a measured arm, not a theory.**
> The tree's `.docx` scores 37/42 in Google (`med_dy 10.6`, `n_out 101/108`). A hand-edited copy with three
> `w:before` values cut by exactly the over-charge the two renders measure — 96→60, 85→26, spacer 135→9,
> 221 twips in all — scores **39/42**: `18_displacement` and `59_shape_anchor` both clear, and every span on
> the page comes back to within ±0.4 pt of the source from +10.66 pt.
>
> 2. **The fix cannot be landed as a hand edit, and the general form is a corpus-wide change.** The two
> mechanisms are (a) the engine's per-paragraph line box — a single constant 1.15 em for every face (measured per-face in Google: Arial 1.1500, NotoSans 1.3620,
> NotoSerifDevanagari 1.5550) — and (b) the pre-table spacer's `w:line`, drawn at 4.4–4.6× its declaration here
> and 1.82× on `59_landscape_mixed_portrait`. Neither is a constant, so neither can be landed as a
> coefficient. Both touch every table that follows prose.
>
> 3. **Landing that shape needs a measurement this run did not have**: build, convert all 244, diff the bytes,
> render every changed document in Google, refuse on the first document that gains a check. 19 Dec measured
> exactly this shape at 4 worse / 7 better and reverted it; 20 Dec measured `SPACER_SPEND_FRAC 1.00` at 3
> better / 7 worse and reverted it. The hard rule of 19 Dec admits no trade, so an arm that is right on this
> document and unmeasured on 243 others cannot go in.
>
> 4. **What did move is information.** `pending.py` was describing 65 of the 244 regression rows with only the
> first four of their failing checks — row 1 hid `59_shape_anchor` entirely. That is fixed and committed
> (`c06d5c08f`), and it is why this run could see the check nobody had looked at.
>
> The next run's step 1 is written down in the finding: instrument the engine's own box computation
> (`-Dp2w.debugFlow`) and compare its five boxes above this table with the five measured here, rather than
> fitting a ratio to five points.
>
>
>
> Accounts share 5% of their significant words - a different account (the cut is 50%).
>
> Accounts share 95% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 92% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 19% of their significant words - a different account (the cut is 50%).
>
> Accounts share 55% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 29% of their significant words - a different account (the cut is 50%).
>
> Accounts share 53% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 53% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 53% of their significant words - **the same blocker, named twice** (the cut is 50%).

Accounts share 22% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 22:36** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 23:01 → running · 59 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 39 |
| Longest silence | **30.1 min** — from 23:18:55, after `p2w.py: scoring 08_two_overlapping_stamps (8 in this pass)` |
| Silences over 2 min | 6 |
| Time with no tool call | **50 min of 57 = 87%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `#` |
| build - compiling the engine | **10 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **39 min** | `###############` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 46 min, last heartbeat`
- `stage B, row 1 regression analysis`
- `floorSolve fix: row1 3.66->0.00, full-corpus regression now`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 183. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 183 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
