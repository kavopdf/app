# P2W Fixer - Run Report

**02 Dec 2026 · slot 14:00 → running IST · 47 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8413** of 8927 (94.2%) on 204 documents |
| Check-instances still failing | **514** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **62** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; run window: RUN.json says this run began at 14:00 vs TIMELINE.jsonl records the claim at 13:16, so the window was reset and the duration is short; subagents: 2 deployed vs no FINDINGS filename carries 60_tdejavu-font-, texttxtbx-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **204** re-measured on this engine - **2** of the 206 scored are still on an older engine, and **2** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 2 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `60_text_column_right_edge` - taken from the pending list (62 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `60_text_column_right_edge` by hand instead |

## What was tried
| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 14:52 | **lead** | 2/None | dejavuserif -> Libre Baskerville rebuilt from the 01 Dec finding and re-measured through Google: 313_power_of_attorney and 321_auditors_report go 41/42 -> 42/42, max right edge 480.1 -> 544.8 / 538.7 pt, 30/30 and 34/34 line texts identical |
| 15:12 | **lead** | 0/None | benchmarks/p2w.py builds the engine it scores from /scratch/work/p2w/repo, a separate clone with 0 occurrences of the patch - so no fixer patch can earn the docx score table. P2W_ENGINE_SRC is the switch |

## Why nothing moved, in this run's own words

**The fix was already measured and was never committed.** `grep -rn librebaskerville app/ tools/` on main this
morning returned nothing. The 01 Dec run measured `dejavuserif -> Libre Baskerville` at 5 documents clean in
Google and wrote it up; the change never landed, so the corpus still renders DejaVu Serif as Arial and 29
documents still fail `60_text_column_right_edge` for a reason that was solved three days ago. This run rebuilt
it, rebuilt the engine (28 s), converted the five solo-60 documents and pushed two of them through Drive.

    313_power_of_attorney   source max right 538.6 pt   Google before 480.1 pt   after 544.8 pt   42/42
    321_auditors_report     source max right 538.6 pt                            after 538.7 pt   42/42

Both measured with PyMuPDF on the exported PDF, not with the instrument that was just edited, and all line
texts identical in both - advance width, not a re-break. The `.docx` for all five now declares
`Libre Baskerville` where it declared `DejaVuSerif`; 302, 316 and 370 still carry `DejaVuSans`, which is
correct and is the next piece of work (Work Sans, 2.47 % mean absolute against Arial's 11.16 %, 69 documents).

**Then the gate refused, and the refusal is the finding.** `regress.py --check` wants the docx score table
re-earned on the new engine. The corpus was converted on it - 214 documents, stamp written, 37 `.docx` now
declare the new face, the same 37 the 01 Dec run counted - so conversion is not the blocker.
`benchmarks/p2w.py` is: it builds the engine it scores from `REPO = ROOT + "/repo"`, a separate clone of
origin/main, and that clone has none of the patch.

    [09:11:15] engine -- building from /scratch/work/p2w/repo
    grep -c "Libre Baskerville" /scratch/work/p2w/repo/.../DocxWriter.java  ->  0

So the publisher scored the OLD engine and wrote a table that cannot certify the new one. That is the
mechanical reason a fixer's engine patch is unlandable, and it is a different cause from PENDING-NOW item 5
(the missing RANKING.csv producer). **The publisher already has the switch** - `p2w.py:101`,
`ENGINE_SRC = os.environ.get("P2W_ENGINE_SRC") or REPO`, with a comment at line 1742 recording this same
defect being fixed once before. This run started the scoring pass without it, watched 36 documents
score from the stale clone, and had 11 minutes left when it caught the path.

The honest miss, second: 25 minutes went to two sub-agents that ran *inside* the turn. `background=true` was
passed and both returned `note: "Ran inside this turn, not in the background (an unattended run has no one to
answer later)"` after 1,376 s and 1,489 s. Their work was real and is in FINDINGS and in this report - the
corpus census (68 DejaVu-only documents, 8 partial, 138 none), the advance-width tables, and the finding that
SETTLED.md's "53.2 % of text is in textboxes" is one document's number (Prakashan_Print_Fidelity_Handbook),
not the corpus: the corpus figure is 8.1 %, and 90.5 % of it comes from a single line, `DocxWriter.java:3192`,
where one line that misses by 6 pt flips a whole page to `positioned`. But PENDING-NOW items 6, 7 and 12 said
this would happen and it cost a third of the slot. **A scheduled run should not delegate.**

### The run before this one said

> The 5 documents I picked all fail exactly one Google check, `60_text_column_right_edge`, so "if this works,
> which documents become CLEAN" had a clean answer: five. What I found instead is that the check is correct
> and the documents are genuinely wrong - Google renders their text 15 % narrower than the source because the
> engine names a face Google does not have.

That was right, and the answer to it was already in `FINDINGS/` from the previous day. The chain was broken
at the commit, not at the measurement.

## The txt

| | |
|:--|:--|
| Measured | **1.3 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `60_tdejavu-font-01` | which Google-available face matches DejaVu Serif/San | 14:47 | - | - |
| `texttxtbx-01` | where body text becomes a wps:txbx and what it costs | 14:47 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 14:00 → running · 47 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 68 |
| Longest silence | **25.8 min** — from 14:01:00, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **12 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **30 min** | `##############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 30 item(s) you can close - run pending.py and take them in its order before the class below. 302_radiology_report is a 60_text_column_right_edge document, not 53: its stored row was stale. Next run: check 53 after any face rename on 313/316/321/370, and 53 reads the .docx so it needs no Google trip. 59-C (check-side, worth 15.1 clean) is still the largest unlanded move.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
