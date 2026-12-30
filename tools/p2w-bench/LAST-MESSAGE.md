# P2W Fixer - Run Report - 30 Dec 2026, slot 10:55 IST

**Stage C is open** (Google refused 0 of 244, LibreOffice refused 0 of 244, snapshot CLEAR, .txt 243 of 244).
**Google clean 39 of 244, LibreOffice clean 76 of 244.** Two Stage D patches landed; no document
became clean this run. 2 sub-agents deployed, both landed findings.

# Fixer report - 2026-12-30 10:55

```
# P2W Fixer - Run Report

**30 Dec 2026 · slot 10:55 → running IST · 36 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **39** |
| **Clean - every check offered, derived by truthnow.py** | **39** of 244 |
| Engine the count describes | 5ff76e96bfc1f1db |
| Age of that measurement | 357 min |
| Clean across **all** engines | **39** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **76** on the engine in the tree, **76** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **51** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 103 documents |

## Progress

| Check-instances passing | **9912** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **727** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **39** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **39** of those 39 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (66 h ago) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.69%** — mean 6.71 → 14.68 |
| Regressions | **149** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **39** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:28 | **kept** | 0/244 | STAGE D instrument fix (30 Dec, commit 84b9b21e3): 0 of 244 LibreOffice store records carried `docxml`, so gverify._record_current could only compare the engine string and every engine change made the whole LO store stale (after the 47_margins attempt-3 landing: google 244/244 current on the tree en |
| 11:28 | **kept** | 0/244 | STAGE D measurement catch-up (30 Dec, commit 1a7dce016): re-measured the LibreOffice half of all 244 documents on the engine in the tree 5ff76e96bfc1f1db with gverify.py --lo-stale (244 of 244 current, was 0 of 244). LO clean 76 measured on THIS engine + 0 carried (was 0 measured + 76 carried), 0 re |

## Why nothing moved, in this run's own words

No document became clean this run, and the reason is named: the two landed changes are Stage D
(pipeline), not document work. Stage C is open (Google refused 0, LibreOffice refused 0 of 244,
snapshot CLEAR, .txt 243 of 244) but the class that holds 51 documents one check from clean is
`18_displacement`, and its construct space is exhausted after 67 attempts: the 30 Dec census
(FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md) shows 48 of the 51
violate the single-run clause with 100-566 pt outlier runs, and the only construct ever to clear a
solo-18 document (the linebox arm) costs 29 LibreOffice checks.

What this run did instead - two Stage D fixes, both measured and committed:

1. **The LibreOffice store never recorded `docxml`** - 0 of 244 LO records carried it, so
   `_record_current` could only compare the engine string and every engine change made the whole LO
   store stale (after the 47_margins attempt-3 landing: google 244/244 current, libreoffice 0/244).
   `collect_lo` wrote its row through `verify_google.py --json` and never stamped the bytes; the
   Google half does. Patched `gverify.py` collect_lo to stamp `docxml` over the .docx actually
   converted (commit 84b9b21e3). Verified on 06_rect_paid_stamp_red_transparent.
2. **Re-measured the LibreOffice half of all 244 documents on the tree engine 5ff76e96bfc1f1db**
   (`gverify.py --lo-stale`): 244 of 244 current, was 0 of 244. LO clean 76 measured on THIS engine
   + 0 carried (was 0 measured + 76 carried), 0 refused. Old vs new LO verdicts: 0 worse, 0 better.
   `regress.py --check` went from **CANNOT CERTIFY** (76 clean documents unmeasured on this engine)
   to **PASS** (commit 1a7dce016).

Also: the report's own self-check flagged the charter line (`FIXER-BRIEF.md` said 242 clean of 244
in txt, the store says 243) - fixed with `charter.py --write`; and the two sub-agent findings were
renamed so their filenames carry the agent ids.

## Subagents - what each found

* **13_tA-01 - `13_text_colours` (32 of 244 Google, 0 LO, no attempts in the ledger).** Real
  construct defect, not a bad check: 26 of the 32 have a colour that exists only inside
  `w:txbxContent`, and 32/32 also fail `04_chars_missing` - Google's export drops the anchored
  `wps:wsp` text-box text. It is a second charge for one defect and never fails alone. The hoist
  arms were measured four times and reverted (page-count refusals, LO losses). No new lever.
* **45_cB-01 - `45_char_accuracy` (45 of 244 Google, 2 LO, no attempts in the ledger).** 34/45 is the
  same text-box loss; 7/45 is the source's own text layer disagreeing. **4/45 is an instrument
  fault**: `verify_google.py:4539` (`_glyphs`) does not strip `\u200b`, while `norm_text()` (:378)
  documents that Google's PDF export writes one U+200B per `<w:tab/>` and strips it - so 45 charges
  a zero-width space its own sibling checks define as not a character. The one-line fix clears 4 of
  the 45 and makes 0 documents clean. **NOT LANDED**: editing verify_google.py changes the
  check-code sha, which retires the verdict of all 244 documents - it needs a full Google re-measure
  in the same run. That is the first thing the next run should pick up.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-30 10:17** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `13_tA-01` | what is the measured cause of 13_text_colours failin | 11:30 | 11:30 | not recorded |
| `45_cB-01` | what is the measured cause of 45_char_accuracy faili | 11:30 | 11:30 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 10:55 → running · 36 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 78 |
| Longest silence | **11.9 min** — from 11:05:19, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **24 min of 34 = 70%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **14 min** | `#########` |
| fix - diagnose and change the engine | **9 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `#######` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 112 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 112 item(s) you can close - run pending.py and take them in its order before the class below. Stage C open: Google clean 36 of 244, LibreOffice 77, refused 0/0 both, snapshot CLEAR. 29 Dec attempt 60 LANDED the ARIAL AUTO-BOX arm scoped to a ONE-SHEET anchor-free document (docSourcePages==1 in DocxWriter.arialAutoFace): 3 of 244 word/document.xml moved (410, 413, 414), all three 42/42 CLEAN in Google, Google clean 33 -> 36. LO share@5 rose on 413 0.38->0.78 and 414 0.00->0.06, justified in DEBT-JUSTIFIED.json and frozen; LO clean 77 unchanged. Engine 3fd8de454c1d069e. DO NOT re-run the Arial auto-box family unscoped: the multi-page anchor-free docs 412/416/417/602 pay LO pixels for no Google gain (417 and 602 gain no check at all). NEXT STAGE D DEFECT, proven by two sub-agents: regress.py's 'a LibreOffice regression is ALLOWED when Google improved on the same document' branch is DEAD for any document whose word/document.xml moved - HEAD_STALE (regress.py:1018) pops the row out of g_before at :1618 so the allowance test at :1758 never reaches the comparison at :1760; it has never fired since 20 Dec, and OWNERSHIP 4t cites the wrong line numbers. Fixing that is the highest-value pipeline work in this slot. The .txt half is 242 of 244 (2 t01_word_accuracy).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
