# STAGE A - refusals zero. One route closed by proof, one gate hole closed, nothing landed for a document.

**11 Dec 2026, fixer slot 06:57 → running IST. Google is primary, LibreOffice secondary.**

The two numbers that decide the stage, read from the tools on engine `689aeca8027c0078`: **Google
refused 28 of 244**, **LibreOffice refused 8 of 244**. Both above zero, so Stage A is the only work
and the only row I may take is `[page-count]`.

| | |
|---|---:|
| **Stage** | **A - refusals zero on both renderers** |
| **Google page-count refusals** | **28** of 244 (`gverify.py --report`) |
| **LibreOffice page-count refusals** | **8** of 244 (`benchmarks/gverify-lo/`, same engine) |
| **Google clean, every check offered** | **13** of 244 |
| **LibreOffice clean, every check offered** | **64** - the 42-check matrix scores 216 |
| Pending rows | 254 (`pending.py`), 45 blocked on a Google measurement |
| Patches in hand | 2 - the tab-run arm (unlanded) and the gate fix (**landed**) |
| Rows closed this run | **0** |
| Attempts this run | **5** on `defect-group-big:page-count` (now 9/10): 4 refuted, 1 a lead |

All eight LibreOffice refusals are also Google refusals, so nothing hides behind the second gate.

## What landed

One patch, and it is the instrument, not a document: **`regress.py`'s Google leg now reads the engine
fingerprint instead of the newest `.java` mtime.** It printed
`BLIND - no Google result is newer than the engine source (newest result 0.4 h older than the newest
.java)` on a tree that had changed nothing, because a run that edits `DocxWriter.java` for an arm and
reverts it leaves a newer mtime behind with the same source hash - all 244 records carried
`689aeca8027c0078` at that moment. A leg that only pretends to be blind is the same defect as a PASS
that did not look, one turn further round: it tells a run to re-measure 244 documents in Google for
nothing. The records already say which engine measured them, so the leg asks them, exactly as the
LibreOffice leg was corrected to do on 08 Dec. Falsified before landing: foreign stamps still print
BLIND (3 of 3), unstamped records still print BLIND, a mixed store prints the partial count.

## What did not land, and the two proofs

**Attempt 5 - the tab separator run.** Nineteen of the 28 Google refusals carry a tab run with no
`w:rPr`: it takes the 11 pt document default and Google lays that line at 1.18 x 11 whatever type is
on it. Sizing the run fixes the height and moves the space's advance, which is the four documents' x
checks of 10 Dec. This run tried to decouple them - declare the row's size on the run and give the
advance back as `w:spacing` character spacing. Built, 15 documents converted, byte diff exactly 27
run-rPr insertions. LibreOffice, 8 documents: seven unchanged, `305_vaccination_certificate` 45/47 ->
44/47. **Refuted before the Google round trip** by this repo's own Google-safe detector: `w:spacing`
in `w:rPr` is the `w:spacing-letter` IGNORED entry, measured in
`FINDINGS/GOOGLE-IGNORES-CHARACTER-WIDTH-2424.md` (`<w:spacing w:val="19"/>` returns the same 380.1 pt mean long-line width as no
spacing at all). The gate refused the commit on seven carriers. The
advance and the line box are the same number; no Google-honoured control separates them.

**Attempt 6 - the foot gap.** `363_warranty_card`'s last flow line carries `w:before="7505"`
(375.25 pt), the largest gap in the file. Measured through Drive, two arms in one branch: control
**2 pages**, the same bytes with the gap zeroed **2 pages**. The `300_prescription_rx` shape does not
generalise.

**Attempt 7 - the cell line box.** The 06:38 arm's mechanism (the cell's `w:line` is what Google
charges) was the next lead on the same document, whose eighteen `w:lineRule="auto"` paragraphs are the
ones the writer emits for cells. Measured the same way: control **2 pages**, all 18 auto line boxes
set to the hairline **2 pages**. Two candidate terms eliminated on this document. Note for the next
run: `370_offer_letter` did respond to the cell line box and `363` does not, so page-count is not one
defect - name the document and prove the term on it before building.

**Attempt 9 - classification, no arm.** Three more refused documents exported from Google and compared
with their source PDFs, page by page: `401_trifold_brochure` 1 page / 24 lines -> 2 pages / 21 + 1, and
that page 2 is a single **blank** paragraph; `370_offer_letter` 1 page / 37 -> 2 pages / 37 + 1
(`Director - Human Resources`); `360_restaurant_menu` 1 page / 69 -> 2 pages / 70 + 3. Nothing is lost
and nothing rewraps: **each page is over by about one line**, the same signature attempt 8 found on
`363_warranty_card` by another route. So the class is not "an element is too tall" - it is "every line
costs Google a little more than the engine charged, and the page had under a line of slack". Two cheap
next steps, neither needing a new construct: charge `1.18 x size - hairline` for exact flow lines on a
page that also carries auto paragraphs and see whether the existing rewrite fires; if the residue is
still under the budget, shave the last flow paragraph's `before` by the Google line excess - on `401`
that paragraph is blank and carries no advance at all, so shaving it cannot move any x, which is exactly
the decoupling the tab run could not have.

**Attempt 8 - the row heights, and what it found.** The same document's two `hRule="exact"` rows
(78.7 pt and 403.8 pt) released to `atLeast 0`: still **2 pages**. Three element candidates eliminated.
The renders then say what the overflow actually is, and it needed no round trip once the exports were
in hand: source **1 page, 30 text lines**; Google **2 pages, 30 lines on page 1 and 3 on page 2** - the
same 33 lines, nothing rewrapped, about three lines spilling uniformly. That is a **per-line** excess,
and it is a model defect, not a construct one: the page carries both eighteen `w:lineRule="auto"`
paragraphs and sixteen `exact` ones, so the page-level rewrite (which sets `autoPage` for the whole
page) never fired, and the sixteen `exact` lines still cost Google `before + 1.18 x size` against the
`before + hairline` the engine charged, without `googleExtraTw` crossing `pageBudgetTw`.

## Where the next attempt belongs

The nine refusals with **no** tab run: `300_prescription_rx`, `341_shipping_manifest`,
`360_restaurant_menu`, `363_warranty_card`, `370_offer_letter`, `390_wide_data_appendix`,
`401_trifold_brochure`, `80_gstin_pan_cin_ifsc_table`, `script-devanagari-heavy-08`. Several carry
zero `w:lineRule="auto"` paragraphs, so the engine's own Google-height model says the page fits while
Google answers with two sheets. On `363` the foot gap, the cell line box and the row heights are all
measured not to be the term. The falsifiable next step is on the model, not on a construct: charge
`1.18 x size - hairline` for every `exact` flow line on a page that also carries `auto` paragraphs,
and see whether `writtenTw + googleExtraTw` then crosses `pageBudgetTw` and the existing rewrite
fires. If it does, no new construct is needed. `370_offer_letter` did respond to the cell line box and
`363` does not, so the class is not one defect. Attempt 9 then showed the class overflows by about one
line on every document it looked at, which makes the residue small enough to shave: start with
`401_trifold_brochure`, whose last flow element is a blank paragraph carrying no advance.

Written up in `tools/p2w-bench/FINDINGS/THE-TAB-RUN-CANNOT-BE-DECOUPLED-11DEC-fixer.md`, and the
brief's page-count section now opens with the closure so no later run re-attempts it.

Tree state: `regress.py --check` **PASS** on the full corpus, `google-safe: no construct Google
ignores has spread`. The staging branch the probe used was deleted after collection.

## One process incident, recorded

A delegated sub-agent does **not** get an isolated sandbox - it shares `/scratch/work`, so its
`corpus-convert.py --force` replaced this run's converted corpus with its own patched build. The
`.docx` bytes and the cache stamp disagreed; the corpus was re-converted on HEAD and verified
(12 bare tab runs restored in `301_lab_report_panel`, no `w:spacing` in any `w:rPr`) before any
number was read. Treat `/scratch/work/p2w` as shared state and re-verify the engine stamp first.
# P2W Fixer - Run Report

**11 Dec 2026 · slot 06:57 → running IST · 34 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 35 documents |
| 3 or more | 135 documents |

## Progress

| Check-instances passing | **8623** of 9393 (91.8%) on 216 documents |
| Check-instances still failing | **770** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.75%** — mean 6.71 → 14.75 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **216** re-measured on this engine - **0** of the 216 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **28** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:23 | **reverted** | 0/None | TAB SEPARATOR RUN, DECOUPLED - refuted by the repo's own Google-safe rule before any Drive round trip. The run that carries the space and the w:tab between two fields of one baseline has no rPr, so it takes docDefaults (Calibri sz=22, 11 pt) and Google lays the line at 1.18 x 11 instead of 1.18 x ro |
| 07:27 | **reverted** | 0/None | FOOT GAP ON 363_warranty_card - refuted by a Google round trip. The document's last flow line ('Customer care: 1800-123-4471') carries w:before=7505 tw = 375.25 pt, the largest gap in the file, and the hypothesis was that Google charges that gap PLUS a full 1.18 x 6.5 pt line box where the engine ch |
| 07:28 | **reverted** | 0/None | CELL LINE BOX ON 363_warranty_card - refuted by a Google round trip. The 06:38 arm's mechanism (the cell's w:line is what Google charges and LO does not) was the next lead, and this file's 18 w:lineRule="auto" paragraphs are exactly the ones the writer emits for cells. Measured through Drive on 689a |
| 07:30 | **reverted** | 0/None | ROW HEIGHTS ON 363_warranty_card - refuted, and it located the real defect. Third arm on this document: its two hRule="exact" rows (1574 tw = 78.7 pt and 8076 tw = 403.8 pt) released to atLeast 0, measured through Drive - still 2 pages against the same control's 2. So the foot gap, the line boxes an |
| 07:31 | **lead** | 0/None | CLASSIFICATION, no arm - the class overflows by about ONE LINE. Three refused documents exported from Google and compared with their source PDFs page by page: 401_trifold_brochure 1p/24 lines -> 2p/21+1 (page 2 is a single BLANK paragraph); 370_offer_letter 1p/37 -> 2p/37+1 ('Director - Human Resour |

## Why nothing moved, in this run's own words

> Nineteen of the twenty-eight Google page-count refusals carry one construct: a run holding
> `<w:t> </w:t><w:tab/>` with no `w:rPr`, so it takes the document default of 11 pt and Google lays
> that line at 1.18 x 11 instead of 1.18 x the row's size. The page runs long and one line or the
> page foot lands on a second sheet.
>
> This run tried to fix the height without moving the x, which is the only thing that has stopped
> this class: sizing the run fixes the height and moves the space's advance, and four documents lose
> an x check because of it. The arm was to declare the row's size on the run and give the advance
> back as `w:spacing` character spacing on the same run. It was built, converted and measured on the
> LibreOffice leg (seven documents unchanged, `305_vaccination_certificate` 45/47 -> 44/47), and it
> was then refuted **before** the Google round trip by this repo's own Google-safe detector: `w:spacing`
> in `w:rPr` is the `w:spacing-letter` entry in `google_safe.py`'s IGNORED list, measured in
> `FINDINGS/GOOGLE-IGNORES-CHARACTER-WIDTH-2424.md` as ignored by Google Docs. Seven documents gained
> the carrier and the pre-commit gate refused the commit.
>
> That closes the route rather than postponing it. The space's advance and the line box's height are
> the same number - the run's declared size. Keep the advance and an 11 pt run stays in the line and
> the box stays 1.18 x 11, which no Google-honoured control can lower (`lineRule="exact"` not
> implemented, `w:spacing` and `w:w` ignored, `w:position` ignored, `w:vanish` removes the advance
> too). Drop the box and the advance goes with it, which is the four x regressions. A tabbed row's
> floor in Google is 12.98 pt against a page pitch of about 10.35 pt at 9 pt type, so the auto-rewrite
> construct that fixed the other 170 refusals cannot pay it either: the floor at `before = 0` stops it.
>
> Nothing landed, and the honest reason is that this class has no fix in the XML. The nine refusals
> with **no** tab run are a different class and are where the next attempt belongs: several of them
> (`344_customs_declaration`, `360_restaurant_menu`, `370_offer_letter`, `401_trifold_brochure`,
> `406_passport_mrz_page`, `52_one_cm_margin_wide_body`, `80_gstin_pan_cin_ifsc_table`,
> `script-devanagari-heavy-08`, `eq-matrix-05`) carry zero `w:lineRule="auto"` paragraphs, so the
> engine's own Google-height model says the page fits while Google answers with two sheets. A model
> that under-counts can be made truthful; a construct that cannot be honoured cannot be fixed.
>
> One process incident, recorded because it cost time and would cost it again: a delegated sub-agent
> does **not** get an isolated sandbox - it shares `/scratch/work`, so its `corpus-convert.py --force`
> replaced this run's converted corpus with its own patched build. The stamp and the `.docx` bytes
> disagreed and the corpus had to be re-converted. Treat `/scratch/work/p2w` as shared state, and
> re-verify the engine stamp before reading any measurement.

## The txt

| | |
|:--|:--|
| Measured | **13 min ago** |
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
| Slot window | 06:57 → running · 34 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 68 |
| Longest silence | **8.1 min** — from 06:57:32, after `pending.py: reading the pending gate` |
| Silences over 2 min | 6 |
| Time with no tool call | **25 min of 34 = 75%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `#####` |
| build - compiling the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **13 min** | `###########` |
| other - not attributed to a tool | **4 min** | `###` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `baseline released`
- `tab-run XML route blocked: gate says w:spacing is a construct Google ignores; moving to the engine's own Googl`
- `closing out: report committed and pushed, releasing the slot`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 253 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
