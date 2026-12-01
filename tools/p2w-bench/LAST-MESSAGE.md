# P2W Fixer - Run Report

**01 Dec 2026 · slot 08:05 → running IST · 44 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8334** of 8833 (94.4%) on 202 documents |
| Check-instances still failing | **499** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; kept change: 1 code commit(s) in this window, first: gvbatch: the fixer's restamp re-scored 214 docum vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 9.6 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **202** re-measured on this engine - **4** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 4 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `t12_word_invention` - taken from the pending list (63 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `t12_word_invention` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:48 | **lead** | 1/None | annotationRuns: FreeText/Stamp only + drawnByAppearance dedupe. 600 .txt 7/8->8/8 (t12 83->0), corpus .txt 209->210 of 214, 0 worse. Engine commit refused by regress.py --check: .docx table on old eng |

## What moved, and why it did not land

`600_reviewed_invoice_with_annotations` is clean in the `.txt`: 7/8 -> **8/8**, `t12_word_invention`
83 -> **0** invented characters, `.docx` paragraphs 14 -> 12. All 214 documents were converted on the
engine in this tree and every one scored: the fresh `.txt` count is **210 clean of 214**, one better
than the store above, with no document worse than baseline.

The engine change is `PATCHES/ANNOT-SUBTYPE-AND-AP-DEDUPE-01DEC.patch`: `annotationRuns` hoists
`/Contents` only from `FreeText` and `Stamp`, and not from a `FreeText` whose own `/AP /N` already
draws it (`drawnByAppearance`, the guard the form-value loop has had since 21 Nov).

It did not land because `regress.py --check` refuses, and it is right to: the `.docx` table was
measured on `a05b20eb05fe0fc8`, the tree is `ad594630d66a853b`, and the Google leg is **BLIND** - no
Google result is newer than the engine source (blocker 9: the upload call needs an `s3key` the sandbox
cannot mint). Every content leg passed: "docx: no document got worse", "txt: no document worse than
baseline", "google-safe: no construct Google ignores has spread". `--stamp` would have written
"measured" over a blind Google leg, which is the silent pass the gate exists to refuse.

The pod was cold: no JDK, no libs, no corpus. A JDK was installed from Adoptium, `pod-prep.sh`
fetched the 214 PDFs and built the engine, and two `corpus-slice.py` calls converted all 214 on the
new engine. That is where the first 40 minutes went - and it is why the run is one attempt and not
four: the measurement answered the question before a second patch was worth writing.

## The txt

| | |
|:--|:--|
| Measured | **9.6 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

**Two deployed**, both in HANDOFF.json before they ran: `t12_C-01` (narrow the annotation patch; its
proposal was superseded by this run's measurement) and `txt-D-01` (root-cause the other four `.txt`
failures; wrote `FINDINGS/TXT-REMAINING-4-01DEC.md` - two are the check, two need two changes). Both
ran inline, neither could build, and both said so.

## Timing

| | |
|:--|:--|
| Slot window | 08:05 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 5 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| report - the report and the chain | **0 min** | `######################` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

THE ONE THING THAT UNBLOCKS EVERY ENGINE PATCH: an instrument that scores a NEW engine's `.docx` in
Google (blocker 9). Until it exists, every measured engine change in `PATCHES/` stops at the gate.

To land `ANNOT-SUBTYPE-AND-AP-DEDUPE-01DEC.patch`: install the gate FIRST (`bash
tools/install-gate.sh` runs `pod-prep.sh`, which fetches the JDK, the libs and the 214 PDFs), apply
the patch, `corpus-slice.py --budget 250 -j 6` twice, score the `.txt` with `verify_txt.py` (expect
210 clean), then earn the `.docx` leg in Google and `regress.py --check`. A warm pod does that in 25
minutes; this one paid 40 for the cold start.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
