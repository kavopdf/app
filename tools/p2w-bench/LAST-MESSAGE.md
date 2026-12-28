# P2W Fixer - Run Report

**29 Dec 2026 · slot 00:03 → running IST**

## Which stage, and the two numbers that decide it

**STAGE C — new document fixing.** Google refused **0** of 244 and LibreOffice refused **0** of 244 on
the page count, so Stage A has nothing to work. `snapshot.py` reads **68 frozen, 0 still open** —
CLEAR — so Stage B has nothing to work either. Both gates are open and Stage C is the work.

**Google clean 30 of 244. LibreOffice clean 77 of 244.** Google first, as always: the 30 is the number
the user's phone shows; the 77 is the second gate and is not quoted alone.

## What this run changed: the ceiling was 38 of 244 and is now 244 of 244

`classpick.py` printed, before anything else this run:

    clean now                            : 30 of 244
    ceiling, skipped classes stay skipped: 38 of 244   (goal 243)
    documents held back by a skipped class: 206
        18_displacement              206 document(s)
    NO CLASS classpick CAN HAND OUT REACHES 243.

The gate said CLEAR and the ceiling said the goal was unreachable: `18_displacement` was skipped at
48 attempts, and 206 of 244 documents fail a check it owns. **The run reopened it**
(`skip.py --reset 18_displacement` — state open, 48 of 10 attempts kept). After the reset
`classpick.py` reads **ceiling 244 of 244, 0 documents held back**. That is the only change this run
made that moves the gate, and it is a change to the pipeline, not to the engine.

## Attempts this run: 0 recorded, 0 landed — and that is the honest number

No engine change was built, so no attempt is claimed. `ATTEMPTS.json` is unchanged. What the run did
instead was measure the question that decides whether a 18_displacement attempt is worth building,
with two sub-agents, and both answers are negative and specific:

* `18_dA-05` (finding: `FINDINGS/29DEC-AGENT-NO-ENGINE-VISIBLE-PREDICATE-SEPARATES-PBDR-GAINS-FROM-LOSSES-29DEC-agent.md`)
  — over 50 engine-visible quantities and **2 806** single-threshold predicates, **nothing** separates
  the 4 documents the pBdr arm gained (28 Dec attempt 47) from the 5 it lost. The only separator in the
  whole battery is Google's own `med_dy`: gains **107.4 / 114.7 / 190.8 / 113.2 pt**, losses
  **9.1 / 9.6 / 21.4 / 16.7 / 15.5 pt**. And the arm's row-height term is at most 0.5 pt × Σ(rows−1) =
  **2.0–3.0 pt for three of the four gains** whose displacement is 107–191 pt — so the pBdr gain is
  **not a row-height effect**, which is what every attempt on that class has assumed.
* `18_dB-06` (finding: `FINDINGS/29DEC-AGENT-THE-27-SOLO-18-DOCS-WITH-NO-DRAWN-INSIDEH-18-WHITESPACE-TABLES-9-BODY-ONLY-29DEC-agent.md`)
  — of the 53 documents whose only failing check is `18_displacement`, **27 carry no drawn `insideH`
  table at all** (18 whitespace tables, 9 body-text-only) and are outside the pBdr arm's reach. Their
  dominant dy shape is a **ramp** (12 of 27); the median step is 3.1 % of the PDF pitch.

## The one measured mechanism this run adds

From that second finding, read off the built `.docx` and the source PDF for `313_power_of_attorney`
(`FINDINGS/29DEC-THE-AUTO-LINE-BOX-IS-1-20-EM-AND-THE-0-5-PT-PER-LINE-RAMP-IS-MEASURED-29DEC-fixer.md`):

    source baselines, 10 pt DejaVuSerif          15.00 pt apart
    docx  <w:spacing w:before="70" w:line="240" w:lineRule="auto"/>
    engine model: 3.50 + 1.15 × 10 pt           = 15.00 pt   (AUTO_LINE_EM, DocxWriter.java:323)
    Google: out_runs dy 3.82 … 12.82            = +0.50 pt a line ⇒ its box is 12.00 pt = 1.20 em

78 of the 244 `.docx` this tree builds are `w:lineRule="auto"`-dominant, so the term is not scoped to
the 3 one-sheet forms. The fix is a per-face ratio, not a constant — the 17 Dec per-face table
(NotoSerifDevanagari 1.555, NotoSansTelugu 1.352, NotoSans 1.362, NotoSansDevanagari 1.304,
NotoSansTamil 1.240, Arial 1.150) says one constant cannot be right for all of them.

## Patches in hand: 0. Landed: 0. Rows closed: 0 (the skip was reset, not closed).

## What remains

* `18_displacement` is open again at 48 of 10 attempts and is the only class worth 53 documents.
  The next attempt must not be another pBdr variant (no engine-visible separator exists) and must
  start from the two measurements above: the gain is not the row height, and 27 of the 53 have no
  drawn `insideH` at all.
* The per-face auto line box (1.20 em on DejaVuSerif against the engine's 1.15) is the first
  candidate that is arithmetic rather than a construct sweep, and it is unbuilt.
* Google 30 of 244 → goal 243; LibreOffice 77 → 243; .txt 242 of 244 (2 failing).

# P2W Fixer - Run Report

**29 Dec 2026 · slot 00:03 → running IST · 33 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | d18f7d0f42813e8d |
| Age of that measurement | 293 min |
| Clean across **all** engines | **30** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **53** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9873** of 10639 (92.8%) on 244 documents |
| Check-instances still failing | **766** |
| Kept attempts vs documents clean | **49** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 0 were scored on the check code in the tree (sha1:7f52ee3e2); the other -30 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_dB-05 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (31 h ago) |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **34** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.44%** — mean 6.71 → 14.67 |
| Regressions | **142** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **2026-12-28 21:23** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-05` | is there an engine-visible quantity separating the 4 | 00:29 | 00:29 | not recorded |
| `18_dB-05` | what are the 27 solo-18 documents that carry no draw | 00:35 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 00:03 → running · 33 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 60 |
| Longest silence | **14.4 min** — from 00:15:09, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **24 min of 32 = 76%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **12 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `#############` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 1 distinct beat(s) that matched no phase. They said:

- `stage C; reopening 18_displacement and building the per-row pBdr arm`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 130. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 130 item(s) you can close - run pending.py and take them in its order before the class below. STAGE C: new document fixing, target 243 of 244 clean on Google and LibreOffice and .txt. Google clean 30 of 244. The sub-agent census of benchmarks/gverify/*.json (FINDINGS/28DEC-AGENT-STAGE-C-TARGETS-18_DISPLACEMENT-SOLE-FAILURE-ON-53-OF-244-28DEC-agent.md): 18_displacement fails 206 of 244 and is the ONLY failing check on 53 documents (Google clean 30 -> 83 if cleared); no other check is the sole failure on even one document. 51 documents fail exactly two checks. 18_displacement is PARKED at 43 attempts (state skipped) and the second sub-agent found NO untried google-safe lever on the 53 (all construct families measured and refused; w:position is on google_safe IGNORED). classpick.py suggests 04_chars_missing (open lead). PENDING FIRST is still the live list: 133 rows, deferred, not blocking. Also open: the ratchet row for 51_field_values (kept, 2/243 moved, never ratcheted at corpus scale).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
