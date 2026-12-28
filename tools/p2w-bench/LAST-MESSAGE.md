# P2W Fixer - Run Report

**29 Dec 2026 · slot 04:58 → running IST · 23 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | d18f7d0f42813e8d |
| Age of that measurement | 577 min |
| Clean across **all** engines | **30** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **53** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9873** of 10639 (92.8%) on 244 documents |
| Check-instances still failing | **766** |
| Kept attempts vs documents clean | **50** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 0 were scored on the check code in the tree (sha1:7f52ee3e2); the other -30 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_dA-09 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (36 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **34** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.44%** — mean 6.71 → 14.67 |
| Regressions | **142** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:19 | **kept** | 0/None | INSTRUMENT FIX, not a class attempt - attempt 1. COMMIT 2a5f6c1e8. pending._google_before_rung() reads the git history of benchmarks/gverify to split a share5 regression into 'lost a Google check since the 27 Nov rung' (regression) and 'lost nothing' (regression-proxy). A --depth 1 clone has no such |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said


## The txt

| | |
|:--|:--|
| Measured | **2026-12-29 02:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `stagA-01` | does benchmarks/PRE-RUNG-GOOGLE.json reproduce the g | 05:19 | 05:20 | 1 min |
| `18_dA-09` | is there an untried Google-safe lever after attempts | 05:20 | 23:49 | cross-day |

## Timing

| | |
|:--|:--|
| Slot window | 04:58 → running · 23 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 55 |
| Longest silence | **8.0 min** — from 05:10:17, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **8 min of 22 = 36%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **14 min** | `##############` |
| measure or build - a conversion, screen or compile writes no beacon | **8 min** | `########` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 129. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 129 item(s) you can close - run pending.py and take them in its order before the class below. STAGE C: new document fixing, target 243 of 244 clean on Google and LibreOffice and .txt. Google clean 30 of 244. The sub-agent census of benchmarks/gverify/*.json (FINDINGS/28DEC-AGENT-STAGE-C-TARGETS-18_DISPLACEMENT-SOLE-FAILURE-ON-53-OF-244-28DEC-agent.md): 18_displacement fails 206 of 244 and is the ONLY failing check on 53 documents (Google clean 30 -> 83 if cleared); no other check is the sole failure on even one document. 51 documents fail exactly two checks. 18_displacement is PARKED at 43 attempts (state skipped) and the second sub-agent found NO untried google-safe lever on the 53 (all construct families measured and refused; w:position is on google_safe IGNORED). classpick.py suggests 04_chars_missing (open lead). PENDING FIRST is still the live list: 133 rows, deferred, not blocking. Also open: the ratchet row for 51_field_values (kept, 2/243 moved, never ratcheted at corpus scale).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

---

# STAGE C - what this run did, in its own words

**Stage C, new document fixing.** Google refused **0** of 244 and LibreOffice refused **0** of 244
(page count), so Stage A has nothing to work. `snapshot.py` reads **68 frozen, 0 still open, CLEAR**
- once the clone has history - so Stage B has nothing left to work either. The gate that said
otherwise was a clone-depth artefact, and fixing it is this run's landed patch.

| | |
|---|---:|
| Google refused (page count) | **0** of 244 |
| LibreOffice refused (page count) | **0** of 244 |
| Stage B frozen rows still open | **0** of 68 (snapshot CLEAR) |
| Google clean, on the engine in the tree | **30** of 244 |
| Google clean, across all engines | **30** of 244 |
| LibreOffice clean, on the engine in the tree | **77** of 244 |
| LibreOffice clean, across all engines | **77** of 244 |
| Engine the counts describe | d18f7d0f42813e8d |
| Pending (live, deferred) | 129 - the gate is the snapshot, and it is clear |

## The patch in hand - LANDED (Stage D), commit `2a5f6c1e8`

**The Stage B gate depended on the clone depth, and on this tree it read the gate SHUT.**
`pending._google_before_rung()` reads the git history of `benchmarks/gverify` to split a share5
regression into "lost a Google check since the 27 Nov rung" (a real regression) and "lost nothing"
(a proxy row). A `--depth 1` clone has no such history, and `pending.py`'s own deepen is a network
fetch that a killed tool call leaves a stale `.git/shallow.lock` for - which is exactly what happened
to this run at 04:59, when a 60 s tool timeout killed `round.py --claim-fixer` mid-fetch.

Measured on the SAME tree, before the fix:

| | shallow clone | full clone |
|---|---:|---:|
| `pending.py` | PENDING **183** | PENDING **129** |
| `snapshot.py` | **NOT CLEAR** - 3 frozen rows carry no attempt record, 4 still open | **CLEAR** |

The four frozen rows are all proxy rows - Google lost NO check since the rung:

| frozen row | pre-rung Google | now | lost |
|---|---|---|---:|
| 60_page_border | 35/42 | 39/42 | none |
| itr-computation-with-slab-table | 43/47 | 44/47 | none |
| 332_bom_on_drawing | 43/47 | 44/47 | none |
| 333_datasheet_spec_tables | 45/47 | 45/47 | none |

**Fix:** `benchmarks/PRE-RUNG-GOOGLE.json` (213 documents, generated from the repo's own git history
before RUNG_CUT - immutable, because the cut date is fixed) is the fallback for any document the
history did not answer; git still wins where it can be read; the "could not classify" note is lifted
when the cache answers; and a `shallow.lock` older than 300 s is removed before the deepen fetch.
Verified: with git history disabled in-process (shallow simulation) the list reads count 129,
proxy_docs 68, none of the four frozen docs in the queue, `_RUNG_UNAVAILABLE` False - identical to
the full clone. A sub-agent compared the cache against git for all 213 documents (0 mismatches) and
both runs row by row (identical: 129 items, 68 proxy, 139 pre-rung verdicts). `regress.py --check`
PASS, txt gate PASS, `selfcheck.py --save` exit 0.

## Rows closed

- **4 frozen Stage B rows** are proxy rows: closed by the Google measurement, not by a revert
  (snapshot now CLEAR, 0 open, 0 undecided).
- 0 pending rows closed; 0 document became clean this run.

## Attempts

1 attempt recorded this run, on the pipeline itself: `ATTEMPTS.json` key
`INSTRUMENT_proxy_split_depends_on_clone_depth` (kept, commit `2a5f6c1e8`).
No engine attempt was made: the class the gate hands out is `18_displacement` (skipped at 53
attempts, ceiling 38 of 244), and the second sub-agent found **no untried Google-safe lever** on it
after attempts 49-54 - both candidates the previous run named (an ascent-box form under
`lineRule="exact"`, and a >=24 pt scope) are refused: the first by the two advance identities and a
LibreOffice measurement (LO pitch 14.6 pt against a drawn 15.0), the second inert (no failing run on
the 53 solo documents is >= 24 pt; the sizes run 5.5-22.0 pt).

## Subagents - 2 deployed, both landed

1. `stagA-01` - does `benchmarks/PRE-RUNG-GOOGLE.json` reproduce the git-history pre-rung verdict,
   and does pending read the same with and without history? **Yes: 213 compared, 0 mismatches;
   129 items / 68 proxy / 139 pre-rung identical in both modes.** Caveat it found: the
   "comparable" guard compares only the COUNT of offered checks, never the composition - a
   pre-existing property of the git path, not introduced by the cache (6 proxy rows carry a check id
   that no longer appears in any current record).
   `FINDINGS/29DEC-AGENT-PRERUNG-CACHE-VERIFY-THE-PROXY-SPLIT-IS-IDENTICAL-WITHOUT-GIT-HISTORY-29DEC-agent.md`
2. `18_dA-09` - is there an untried Google-safe lever on 18_displacement after attempts 49-54?
   **No.** The single most testable next step it leaves is a measurement, not a construct: byte-arm
   attempt 53's box-exact bytes onto `370_offer_letter` and `405_sheet_music_lyrics` and compare
   HEAD's LibreOffice pitch against the source gaps per line.
   `FINDINGS/29DEC-AGENT-18-DISPLACEMENT-NO-UNTRIED-GOOGLE-SAFE-LEVER-AFTER-ATT52-53-29DEC-agent.md`

## What remains

- 243 of 244 clean in Google and LibreOffice is the goal; Google is at 30, LibreOffice at 77.
- `18_displacement` is skipped (53 attempts) and holds the ceiling at 38 of 244: 206 documents fail
  it, 53 fail it alone. Reopening it needs a genuinely new angle - the record says there is none
  among the Google-safe constructs tried so far.
- The live pending list is 129 rows (deferred, not blocking).

## How long the run took

Claimed 04:58 IST, released about 05:40 IST - about 42 minutes.

---
*Every number read from the tools that own it: gverify.py --report, snapshot.py, pending.py,
truthnow.py, report.py, regress.py --check, selfcheck.py. Never remembered, never estimated.*
