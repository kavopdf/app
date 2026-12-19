# P2W Fixer - Run Report

**19 Dec 2026 · slot 09:14 → running IST · 41 min**

> **Two measurement-path defects found and fixed; the pipeline's "244 of 244 current" was not reading the bytes. Google refused 3 (among the 235 rows current on the tree's bytes), LibreOffice 0 of 244. No engine arm landed - one measured in Google and refuted.**

## The run in one block - STAGE A, and the stage's own number was not true of the tree

**Stage A**, decided by the two counts read from the tool that owns them:

    gverify.py --report   Google refused 3   (235 of the 244 rows are current on the tree's bytes)
                          LibreOffice refused 0 of 244
    Clean                 Google 13 pass every check offered | LibreOffice 62 (gverify.py --matrix, 241 pairs)

Both above zero, so no pending row and no new class was taken, and none was.

## 1. LANDED - the measurement path was scoring a document the pipeline does not ship

`corpus-convert.py` folds anchor carriers and same-baseline fragments **after** the conversion, so the
shipped `.docx` is not the engine's raw output. `probe-docx.sh` - the route every arm in this class has
been measured through - uploaded the raw build.

    041122-Account_Opening_Form, same engine, same PDF, both renders through Drive:
        raw ConvertOne build   1452 <w:p>   Google 14 pages
        corpus-convert build   1273 <w:p>   Google 11 pages     source 9
        raw + postpass.py      1273 <w:p>   Google 11 pages     byte-identical on word/document.xml

`tools/p2w-bench/postpass.py` (new) runs those two post-passes on one file; `probe-docx.sh` now calls
it before uploading. Verified end to end: the same raw build that rendered 14 through the old script
rendered **11** through the patched one.

## 2. LANDED - "244 of 244 current" was an engine-hash claim, not a measurement

`gverify._record_current()` returned True on a matching engine hash and never consulted the row's own
`docxml`. Five rows carried the tree's engine hash and a `docxml` the tree does not emit - including
`Prakashan_Print_Fidelity_Handbook`, one of the three page-count refusals. The rule now: a row that
names its bytes is current only if those are the bytes this build emits.

    before: 244 verified | 3 refused of 244 | "google 244 of 244 current"
    after : 235 verified | 3 refused | 9 rows named as not about this build

## 3. Re-measurement - 24 stale rows rendered through Drive, 15 landed, 9 held back by the gate

None of the 24 was a refusal, so the refusal count did not move. Fifteen landed. Nine were reverted
because the tree's bytes fail **more** of Google's 47 checks than the bytes their row was measured on
(322 +2, 600 +2, gst-invoice-horizontal-rules-only +3, six more at +1; both rows carry total 47, so it
is not a check-set artefact). `regress.py --check` refused them, correctly. They are named in
`BLOCKERS.md` with the bisect that would clear them.

## 4. REFUTED - pinned table growth may open the page rewrite: Google 11 -> 11

The engine keeps a table's Google growth outside the page test, so a page whose whole overflow is cell
content reads `extra=0` and no rewrite arm fires. Property-gated arm (`-Dp2w.pinnedcharge=1
-Dp2w.pinnedmin=400`, default off, tree byte-identical):

    page 7  written=16922 extra=0 pinned=1335 budget=16841
            HEAD: nothing fires   ARM: AUTOPAGE exact=16922 auto=16922
    Google: HEAD 11 pages, ARM 11 pages, source 9

The rewrite re-lays *flow* lines; the overflow is *cell* content the row's `atLeast` height already
floors - `auto` is `exact` to the twip. Attempt **205** recorded, `reverted`, engine reverted to HEAD.

## What remains, in order

1. Bisect which engine commit between `48c802cb` and HEAD costs the nine held-back documents their
   Google checks, then re-measure the nine - an engine regression that was invisible while the
   currency test refused to read the bytes.
2. Stage A's row: `041122` and its twin at Google 11 against a source of 9 (the surplus sheets are the
   Annexure table's last row and the Instruction table's last row), `Prakashan` at 11 against 10.
   Every row of both tables is `hRule="atLeast"`, so declarations are content-floored and lowering
   them changes nothing. The construct left is the one the findings name: cell text declared at 1 pt,
   clamped to 2.25 pt by Google, wrapping into line boxes the page never declared. Measure any arm
   through `probe-docx.sh`, which now measures what the pipeline ships.




## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 44 documents |
| 3 or more | 135 documents |

## Progress

| Check-instances passing | **9693** of 10498 (92.3%) on 241 documents |
| Check-instances still failing | **805** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify engines: 1 engine over the 9 row(s) that are not this tree's document vs 235 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 227 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **241** re-measured on this engine - **0** of the 241 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **3** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:40 | **reverted** | 0/244 | pinned growth opens the page rewrite (-Dp2w.pinnedcharge=1 -Dp2w.pinnedmin=400): 041122 page 7 rewritten in the auto construct, Google 11 -> 11 (no change), because the auto construct re-lays flow lin |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>
>
>
>
>
>
>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-19 09:16** |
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
| Slot window | 09:14 → running · 41 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 0 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 0 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 4c4ab5349244b4f2 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (12 for 9), Account_Opening_Form_Fillable_filled (12 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). MEASURED 19 Dec relay, on the shipped bytes, Google numbers from Google's own export: (1) w:cantSplit IS INERT - stripped from all 88 rows: Google 12 unchanged and the export's text identical page by page on all 12, LibreOffice 9 unchanged. The recorded arm reading 'cantSplit OFF -> 11/12/11, LO 8/8/10' DOES NOT REPRODUCE; do not build on it. (2) THE BLANK LAST PAGE IS A TRAILING SPACER, and the '~2 pt collapse' claim is WRONG: -40 twips (2 pt) leaves Google at 12 with p12 still empty; -120 twips (6 pt) gives 12 -> 11 on BOTH forms with LibreOffice 9 -> 9 and no other page moving (p11 ink 789.6 -> 783.6, exactly the 6 pt). The shortfall is between 2 and 6 pt, above 18_displacement's clamp(0.35*size,1.5,4.5), so the rule must be measured on the other 41 checks and on the full corpus - that is the next arm, and it is worth one page on two documents, never 9. (3) PRAKASHAN IS NOT A PAGE-COUNT ROW: Google's import of our .docx carries 11,693 of its 29,331 characters (60% text loss) and 480 images in place of 1,280 drawings. Do not arm on its page count until that loss is explained; the test is to export the same file with the media parts removed and compare the surviving character count. (4) STILL TRUE from earlier runs: the break-run charge is refuted; the anchor charge buys 11 and costs 8 documents a check; font family names are not the wrap count; nine explicit page breaks lock Prakashan at 10 in LibreOffice. FINDING: FINDINGS/THE-BLANK-LAST-PAGE-IS-A-SPACER-AND-THE-SEGMENTS-ARE-THE-REAL-DEBT-19DEC-relay.md

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
