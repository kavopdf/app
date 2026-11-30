# Can the guarded row-pitch patch land? What it buys, what it costs, document by document
**30 Nov 2026 · measurement only · repo `kavopdf/app` @ `753bb57` (shallow clone, read-only; nothing
built, nothing patched, no Drive call).** Patch: `tools/p2w-bench/PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`.
Every number is a citation into a committed file or a count I ran on committed data (`benchmarks/gverify/*.json`, `benchmarks/DISP-TABLE.csv`).

**Headline.** The Google half of the claim reproduces. The cost half is not what the brief says: the
**8 LibreOffice regressions belong to a different patch** (the 15-twip *unruled* snap). The row-pitch
patch's own committed LibreOffice cost is **28 documents worse**, measured on the **unguarded** form.
**The guarded form has never been scored on the corpus in either renderer.** So: not safe to land as
written, and the honest reason is "the cost is unmeasured", not "the cost is 8".

## 1. The two lists, and one correction to the premise
**1a. "The 9 documents whose rows move more than 15 twips" — not stated in the repo.** No committed file
names 9 documents with a per-document row move in twips. What is committed (`ROW-PITCH-CONDITION-CENSUS-30NOV.md`):

| fact | line |
|:--|--:|
| the patch "changes `w:trHeight` in **34 of 214** documents; text identical in 214 of 214; cell `w:line` shortened in 2" | :11 |
| of the **32** documents the pair path touches, only **4** have every moved row on the rung — `301_lab_report_panel`, `303_discharge_summary`, `326_itr_computation`, `381_incident_report_timeline` | :31-32 |
| the other **28** get −20, −10, −12 or −5 twips | :33 |

The >15-twip movers are a subset of those 28 and are **not named**. I could not re-derive them: no
`.docx` and no corpus PDFs are committed (`find . -name '*.docx'` → 0), so emitted `w:trHeight` cannot
be re-read. The only 9-document table in this patch family (the 29 Nov Google probe set, §2) is a probe
list, not a move census, and I am not relabelling it as one.

**1b. "The 8 that regressed in LibreOffice" — names committed, wrong patch.**
`FINDINGS/18-DISPLACEMENT-UNRULED-SNAP-COSTS-8-IN-LIBREOFFICE-30NOV-fixer.md:40-47`, `rank.py` on
engine `ceb70e4c2c89d5a3`:
```
68_journal_wide_table_spanning          5.29 -> 12.09      itr-computation-with-slab-table        38.49 -> 39.93
marksheet-subject-left-marks-right      2.15 ->  7.93      salary-slip-corporate                   2.45 ->  3.75
purchase-order                         14.34 -> 16.80      370_offer_letter                        7.63 ->  8.58
76_devanagari_table                     6.25 ->  8.04      600_reviewed_invoice_with_annotations  61.86 -> 62.38
```
These are the **15-twip unruled row snap** (51-document blast radius), as `ATTEMPTS.json:880` states in
one line: *"15-twip unruled row snap: 51 documents move, 8 worse in LibreOffice on the guarded variant,
5 still worse on the down-only variant"*. Different construct, different population (unruled tables).

**The row-pitch patch's own LibreOffice cost:** `FINDINGS/ROW-BORDER-PAIR-GATE-REFUSED-30NOV.md:35` —
*"`REGRESSION: 28 document(s) worse than baseline`"*, 30 documents' `share1` up >0.5 pt. Only the ten
largest are named (:39-50): `320_balance_sheet_statutory` 2.65→25.69, `324_loan_amortisation_schedule`
4.09→18.26, `341_shipping_manifest` 1.56→13.76, `311_fir_police_form` 24.47→35.82,
`68_journal_wide_table_spanning` 24.42→35.63, `370_offer_letter` 30.52→41.10, `326_itr_computation`
3.86→13.41, `381_incident_report_timeline` 0.43→9.98, `23_timetable_grid_txtpos` 24.53→33.10,
`314_tender_rfp_boq` 5.55→13.85. The other 18 are named nowhere. That build was the **unguarded** patch.

## 2. Before/after Google check counts already recorded
| document | before | after | source (file:line) |
|:--|:--|:--|:--|
| `303_discharge_summary` | 46/47, `18_displacement` | **47/47 CLEAN** | `ROW-BORDER-PAIR-30NOV.md:41`, re-measured `:84`; `ROW-BORDER-PAIR-GATE-REFUSED-30NOV.md:26`; `18-DISPLACEMENT-GUARD-THREE-VARIANTS-30NOV-fixer.md:17`; patch `:17` |
| `342_packing_list` | 46/47, `18_displacement` | **47/47 CLEAN** | `ATTEMPTS.json:696` (guarded); `18-DISPLACEMENT-RULED-PERROW-BORDER-29NOV.md:65` (29 Nov patch); patch `:17` |
| `314_tender_rfp_boq` | 44/47 — `42`, `60`, `63`; **`18` PASSES** | **44/47 unchanged** (shipped guard); **41/47** under guards A and C (gains `18`+`25`) | `ATTEMPTS.json:696`, patch `:19-24`; worse: `GUARD-THREE-VARIANTS…md:17,19` |
| `325_demat_holdings_statement` | 46/47, `18` | **47/47 CLEAN** | `ROW-BORDER-PAIR-30NOV.md:42` |
| `320_balance_sheet_statutory` | 46/47, `18` | **47/47 PASS** | `ROW-BORDER-PAIR-GATE-REFUSED-30NOV.md:28` |
| `326_itr_computation` | 43/47, `18`+`59`+`60`+`63` | **44/47**, `18` gone, same three | `ROW-BORDER-PAIR-30NOV.md:85` |
| `324_loan_amortisation_schedule` | 44/47, `18`+`27`+`59` | 44/47, same three | `ROW-BORDER-PAIR-30NOV.md:86` |
| `electricity-bill` (the bound) | 47/47 CLEAN | **47/47 CLEAN** | `ROW-BORDER-PAIR-30NOV.md:44,87` |
| `341_shipping_manifest` | 46/47, `18` | 46/47, `18` — **not this construct** | `ROW-BORDER-PAIR-30NOV.md:43` |

The 9 >15-twip movers have **no recorded before/after** — `n/a`, not stated.

## 3. Of the moved documents, how many are "not clean, only `18_displacement`"?
**The 129-name intersection cannot be computed (§5).** What I ran on `benchmarks/gverify/*.json`
(214 files, 206 `ok`, 8 `page_count_refused`, engine `f4ce54f257d15f1c`, 29 Nov):

| population | count |
|:--|--:|
| clean (`failed: []`) | 48 |
| fail `18_displacement` at all | 111 |
| **not clean, `18_displacement` the ONLY failing check** | **26** |
| not clean, `18` + only the checks that travel with it (`59_shape_anchor`, `60_text_column_right_edge`) | **47** |
| not clean, `18` + `59`/`60` + at least one other check | **85** |

26/47/85 agree with the census's committed table (`18-DISPLACEMENT-CENSUS-26-SOLO-ROW-HEIGHT-29NOV-agent.md`
§2.1, §2.3: 12+8+1+38 = 59 companions). The 26 solo documents, current `passed/total`:

`16_right_aligned_amounts_txtpos` 41/42, `22_invoice_four_columns_txtpos` 41/42, `303_discharge_summary` 46/47,
`306_clinical_protocol_synopsis` 46/47, `30_mixed_font_sizes_one_baseline_txtpos` 41/42, `320_balance_sheet_statutory` 46/47,
`325_demat_holdings_statement` 46/47, `341_shipping_manifest` 46/47, `342_packing_list` 46/47, `351_omr_answer_sheet` 41/42,
`362_price_list_dense` 41/42, `403_crossword_puzzle` 41/42, `70_magazine_drop_cap_photo_caption` 41/42,
`71_invoice_space_aligned_no_rules` 41/42, `72_bank_statement_no_rules_right_amounts` 41/42, `73_marksheet_subject_marks_grade` 41/42,
`79_inr_indian_digit_grouping_table` 41/42, `eway-bill` 46/47, `gst-invoice-3line-items` 46/47, `landscape-page-inside-portrait-document` 46/47,
`marksheet-subject-left-marks-right` 46/47, `marksheet-university-consolidated` 46/47, `price-list-2col-dense-right-aligned` 41/42,
`table-inside-two-column-page` 46/47, `table-with-no-header-row` 46/47, `two-tables-stacked-with-no-gap` 46/47.

**Measured as "could go clean": 4 of the 26, all solo-18** — `303` 46/47→47/47, `320` 46/47→47/47,
`325` 46/47→47/47, `342` 46/47→47/47 — plus `326` gaining one check without clearing (§2). The repo's
own prediction is higher and partly falsified: `18d-15TWIP-RUNG-LAW-AGENT-30NOV.md` §(f) predicts 7
CLEAN (`303`, `320`, `341`, `325`, `306`, `342`, `351`), and `341` was measured **not** to clear
(`ROW-BORDER-PAIR-30NOV.md:43`).

Two bounds the patch states itself (`PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch:23`): the guard
*"blocks 5 of the 78 documents the correction engages, four of which fail `18_displacement` today
anyway"* — so the guard deliberately leaves **4** currently-`18`-failing documents untouched. Code at
`:104`: `pitchBinds && !ctx.tableFollows && borderPairTw > 0 && borderPairTw <= 15`.

## 4. Verdict: safe to land as written? **No.**
1. **The win is real but narrow:** 4 solo-18 documents measured CLEAN in Google, 1 improved, 0 probed
   Google documents worse under the shipped guard. That is the whole proven benefit.
2. **The set of documents it makes worse is neither empty nor known.** In Google it is empty over the 9
   documents ever probed (§2); on the corpus it has never been measured in Google. In LibreOffice the
   only corpus measurement of this patch is the **unguarded** form: **28 documents worse**
   (`ROW-BORDER-PAIR-GATE-REFUSED-30NOV.md:35`), of which exactly one (`320`) was probed in Google and
   found clean (:59-60) — so ≥1 of the 28 is a proxy artefact and ≤27 are unmeasured accusations.
3. **The guarded form's corpus score does not exist.** No committed `rank.py` verdict for
   `ROW-BORDER-PAIR-GUARDED-30NOV.patch`. The guard was chosen to protect `314` on a Google argument
   (`:19-24`); its LibreOffice cost has never been read. **"Is the worse-set empty under the guarded
   variant?" — unmeasured, therefore not empty.**
4. **It cannot land even if clean:** the restamp needs 129 documents, 3 over the ~120 KB upload ceiling
   (`ATTEMPTS.json:696`, `BLOCKERS.md:2676`) — a tool ceiling, not a code problem.
5. **Rule 3 is "no document gets worse", and the only number against it is a renderer the user does not
   open.** The two renderers disagree in both directions on identical bytes: 69 of 111 Google-`18`
   failures pass `18` in LibreOffice (`18-DISPLACEMENT-CENSUS-26-SOLO-ROW-HEIGHT-29NOV-agent.md` §2.4).
   A LibreOffice refusal of a Google-true change is possible — just not yet proven for these 28.

**Smallest set that must be measured first:** the 28 LibreOffice regressions probed in Google
(`probe-docx.sh`, 16-21 s each — `THREE-OPEN-ITEMS-FOR-THE-FIXER-30NOV-agent.md` §2 already prescribes
exactly this), **plus** one `rank.py` pass on the guarded build. If all 28 are clean in Google the
blocker is the gate's first leg; if any is worse, `borderPairTw <= 15` is the wrong bound and the patch
is dead.

## 5. The blast radius is reported three ways — settle this before anything else
| number | what it counts | where |
|--:|:--|:--|
| **34** of 214 | documents whose emitted `w:trHeight` changes | `ROW-PITCH-CONDITION-CENSUS-30NOV.md:11` |
| **78** engaged, 5 blocked | documents the correction engages, per the patch's comment | `PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch:23` |
| **129** | `.docx` whose bytes move; "3 of them exceed the 120KB upload ceiling" | `ATTEMPTS.json:696` (`:880`, `:1038`), `BLOCKERS.md:2676` |

34 row-moves and 129 byte-changes cannot both describe a patch that touches nothing but `w:trHeight`
(and, in 2 documents, a cell `w:line`). The 129 comes from `corpus-changed.py --record`, the instrument
the repo has already caught rotating its own manifest — *"0 changed since the last record … the engine
did not move a single document"* on an unchanged tree
(`MANIFEST-ROTATES-PAST-UNMEASURED-CHANGES-30NOV-fixer.md:13-23`). **Whichever is right, item 3's
"129 moved documents" is not a number I can defend, and the landing plan built on it (129-document
restamp, 3 exemptions) may be over-scoped by ~95 documents.** One `--record` on a guarded build, read
once with the names kept, settles it.

*Scope note: no Drive call, no upload, no folder created, no build, no patch applied — corpus PDFs and
`.docx` are not committed, so the mover list cannot be re-derived here. Every store score is engine
`f4ce54f257d15f1c` (29 Nov) while the tree's engine is newer, so each "current score" is a claim about
the last measurement, not about the tree (`THREE-OPEN-ITEMS-FOR-THE-FIXER-30NOV-agent.md:62-69`).*

## Open questions
1. The 9 >15-twip movers are named in no committed file — which run measured them, and where is its output?
2. 18 of the 28 LibreOffice regressions are unnamed (`ROW-BORDER-PAIR-GATE-REFUSED-30NOV.md:35`).
3. Has `rank.py` ever run on the guarded patch? No verdict is committed, so "the guarded variant makes
   nothing worse" is an assertion, not a measurement.
4. Which of 34 / 78 / 129 is the reach? Item 3's denominator and the restamp plan both depend on it.
