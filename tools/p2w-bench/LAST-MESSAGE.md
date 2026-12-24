# P2W Fixer - Run Report

**24 Dec 2026 · slot 06:54 → running IST · 1h 22m**


## This run: the stage, the row, the measurement

**STAGE B.** Google refused **0** of 243 and LibreOffice refused **0** of 244 on the page count, so
Stage A is closed. `snapshot.py` reads **68 frozen, 23 still open, 3 undecided, 136 deferred** - NOT
CLEAR - so `classpick.py` refuses `PENDING FIRST` and Stage C is closed. Google clean **28** of 244
and LibreOffice clean **74** of 244, both on the engine in the tree `f909929be1cbc03c`.

**Row worked: `defect-group-big:text-position`, attempt 6 of 10.** The change is a property-gated
per-face auto line height (`-Dp2w.autoEmFace=Face=em`): `autoEmFor(face)` replaces the single
`AUTO_LINE_EM` in `spacingFace(...)`, and all four call sites pass the paragraph's face. With no
property the bytes are identical to HEAD (verified on three documents by `word/document.xml`
sha256). Arm `DejaVuSerif=1.20`, whole corpus converted (73 s), **63 of 244 .docx moved**, all 63
measured in Google (`gcheck.py --tag p2w-autoemface-24dec --suffix aemface24 --build-from`):

| | count | documents |
|---|---:|---|
| **gained clean** | **3** | 310_court_judgment, 313_power_of_attorney, 321_auditors_report |
| **lost clean** | **1** | 315_gazette_notification |
| **page-count refusals (0 before)** | **5** | 041122-Account_Opening_Form, Account_Opening_Form_Fillable_filled, Prakashan_Print_Fidelity_Handbook, eq-matrix-05, 370_offer_letter |
| lost a check | 11 | 23_line_pitch, 59_shape_anchor, 25_invisible_text, 43_within_10pt_x, 47_margins, 60_text_column_right_edge, 17_matched_runs |
| gained a check | 5 | 322_mutual_fund_factsheet, 352_certificate_ornate_border, 371_experience_certificate, 405_sheet_music_lyrics, 600_reviewed_invoice_with_annotations |

**Refuted and reverted**: 0 -> 5 refusals is a Stage A breach whatever the clean count does. Measured
caveat: `ConvertAll` with and without the property emits the same `word/document.xml` for 041122,
Fillable, Prakashan and eq-matrix-05 (no DejaVuSerif run), so **370_offer_letter is the only refusal
the property itself produced** (AUTOPAGE rewrite dropped, +314.6 pt). Against attempt 5's global
`autoEm=1.20` (3 gained, 20 lost, 4 refused) the face is the right axis: 3 gained, 1 lost, 1 refused.
Source restored, engine rebuilt `f909929be1cbc03c`, corpus re-converted 244, Google store restored
from the pre-arm copy, `regress.py --check` PASS.

**Patches in hand: 1. Landed: 0. Frozen rows closed: 0. Attempts recorded: 1**
(`defect-group-big:text-position`, 6 of 10). **Two sub-agents deployed**, both read-only and both
run inside the turn: one on the per-face refusal mechanism (the em changes the writer's own page
sum and re-decides fit/shave/rewrite; 4 of the 5 refusals carry no DejaVuSerif run), one on the
undecided `defect-group:colour` row (`13_text_colours` fails 34 in Google and 1 in LibreOffice
because Google's importer does not export the text of an anchored `wps:txbx`; candidate edit
`DocxWriter.java:5943` `anchorAt` -> `flowParagraph`).

**Remaining**: 23 frozen rows open, 3 undecided (`defect-group:audit`, `defect-group:colour`,
`defect-group:header-footer`); 44 documents fail `18_displacement` and nothing else. The slot was
re-claimed by another fixer at 02:33 UTC while this run was still measuring; the rebase that
followed replayed a stale `ROUND.json` over that claim and a commit restores it.


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 44 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9815** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **824** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 28 were scored on the full 47-check set; the other 28 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 4 deployed vs no FINDINGS filename carries deferead-01, closread-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       0 clean of 14 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       28 clean of 212 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:17 (26 h ago); gate watermark: 21 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:00 | **reverted** | None/None | ATTEMPT 2 (24 Dec, this run) - THE MATE-ATTACH FIX RECOVERS ALL 19 LOST TOKENS AND PUSHES t01 92.3 -> 100.0, AND THE .txt STILL FAILS ON t04_structure. Change: PdfToWord.toParagraphs - record which row-mates addRowMates() actually attaches (new Line.mateAttached) and let the grouping loop skip a lin |
| 07:21 | **lead** | None/None | ATTEMPT 5 (24 Dec, this run) - THE RELEASE GATE READ ONE OF THE SNAPSHOT'S TWO COUNTS. Change: snapshot.py main() printed the 'N frozen row(s) carry no attempt record' block only in an elif, i.e. only when open_ids was empty, so with 23 open + 3 undecided the line round.py:_snapshot_open() parses wa |
| 08:14 | **reverted** | None/None | ATTEMPT 6 (24 Dec, this run) - THE AUTO LINE HEIGHT KEYED ON THE FACE IS ALSO REFUTED, BUT IT IS THE FIRST ARM THAT CLEARS THREE DOCUMENTS. Change: DocxWriter gained a property-gated per-face table (-Dp2w.autoEmFace=Face=em,...): autoEmFor(face) replaces AUTO_LINE_EM inside spacingFace(), and all fo |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said


## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 08:03** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `deferead-01` | does the frozen audit group have any landable change | 07:05 | - | - |
| `closread-01` | is defect-group-closed:symbol mis-filed against the  | 07:05 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 06:54 → running · 1h 22m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 147 |
| Longest silence | **13.2 min** — from 07:05:48, after `pending.py: reading the pending gate` |
| Silences over 2 min | 9 |
| Time with no tool call | **51 min of 78 = 65%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **35 min** | `###########` |
| build - compiling the engine | **5 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **28 min** | `#########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 25 min, found dead, no beat`
- `fixer: dead claim cleared by a new claim - ran 29 min, found dead, no beat`
- `fixer: dead claim cleared by a new claim - ran 8 min, found dead, no beat`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 157. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 157 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
