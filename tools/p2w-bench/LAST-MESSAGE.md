# Fixer report - 2026-12-28 12:04

# P2W Fixer - Run Report

**28 Dec 2026 · slot 12:04 → running IST · 23 min**


## Stage

**STAGE C — new document fixing.** Stage A and Stage B are closed: Google refused **0 of 244** and
LibreOffice refused **0 of 244** on page count, and the gate snapshot is CLEAR (68 frozen, 0 still
open, 130 deferred).

## Patches, rows, attempts

* **Patches in hand: 0. Landed: 0.** No engine change this run; engine unchanged (`2adf93eb9e144e04`),
  0 documents moved.
* **Rows closed: 0.**
* **Attempts this run: 0** — no build attempt was started: every class that can clear a document is
  at its attempt limit or blocked by a gate (see "Why nothing moved").
* **Sub-agents deployed: 2**, both recorded in HANDOFF/RUN with ids and findings in FINDINGS/:
  * `04_cA-01` — the 61 `04_chars_missing` documents: 49 of 61 carry every source character in the
    .docx (loss is Google's export; 48 carry `<w:txbxContent>`), 5 are source-side overprint
    (`dup_chars`), 1 is a real writer loss (eq-inline-01). 0 of 61 fail 04 alone.
  * `txtA-01` — the 2 remaining .txt failures: eq-inline-01 loses 3 lines in PdfToWord's row-mate
    claim; Prakashan's 57 lost tokens are 56 boundary disagreements (cap blocked by a 5-char
    deficit). No narrow TxtWriter change clears either.


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | 2adf93eb9e144e04 |
| Age of that measurement | 433 min |
| Clean across **all** engines | **30** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **53** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9862** of 10639 (92.7%) on 244 documents |
| Check-instances still failing | **777** |
| Kept attempts vs documents clean | **47** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 0 were scored on the check code in the tree (sha1:7f52ee3e2); the other -30 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.08%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> Stage C opened today (refusals 0/0, snapshot CLEAR). This run deployed two sub-agents and
> measured the two classes the gate points at; it landed no engine change, so no document became
> clean.
>
> 1. 18_displacement (206 docs failing, 53 solo). Already at the skip limit (43 attempts, PARKED
>    06 Dec, skipped 23 Dec). A re-classification of the 53 solo documents this run reads 4 ramps
>    (310, 313, 321 at +0.45..0.50 pt/line; legal-pleading-us-01 at -0.17) and 49 constant/scatter.
>    The 3 positive ramps are exactly the documents the per-face autoEm arm cleared on 25 Dec
>    (attempt 9/10, defect-group-big:text-position, skipped at 10/10): 3 gained, 1 lost
>    (315_gazette_notification), refused. The remaining 49 have no untried Google-safe lever in the
>    record.
>
> 2. 04_chars_missing (61 docs failing, the classpick suggestion). Measured by sub-agent 04_cA-01:
>    49 of 61 carry every source character in the .docx, so the loss is in Google's export — 48 of
>    those 49 carry <w:txbxContent> (Google does not export text-box text; the textbox hoist was
>    blocked by the LO proxy on 07 Dec). 5 are source-side overprint (dup_chars: script-kannada-05,
>    script-devanagari-heavy-08, script-telugu-03, script-gujarati-04, script-tamil-01) — verify_txt's
>    t01 subtracts dup_chars, verify_google's 04 does not, but 0 of the 61 fail 04 alone, so clearing
>    it would make no document clean. 1 is a real writer loss (eq-inline-01, the PdfToWord row-mate
>    claim, whose fix already fails t04_structure and the docx ratchet).
>
> 3. .txt (242 of 244; 2 failing on t01_word_accuracy). Sub-agent txtA-01: eq-inline-01 loses 3 whole
>    lines in PdfToWord (row-mate claim) — not a TxtWriter fault, and the fix is gated; Prakashan's 57
>    lost tokens are 56 boundary disagreements (cap blocked by a 5-char deficit) — the best
>    TxtWriter-only outcome is 98.8 against a 99.0 bar.
>
> So: no patch in hand that can land this run. Both sub-agent findings are recorded in FINDINGS/
> with their agent ids so the next run can read them.

### The run before this one said

>

Accounts share 1% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-28 08:06** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `04_cA-01` | characterise the 61 04_chars_missing failures: overp | 12:24 | 12:25 | 1 min |
| `txtA-01` | the two remaining .txt t01_word_accuracy failures: m | 12:25 | 12:25 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 12:04 → running · 23 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 35 |
| Longest silence | **16.7 min** — from 12:07:45, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **16 min of 21 = 77%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **16 min** | `################` |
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


Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.