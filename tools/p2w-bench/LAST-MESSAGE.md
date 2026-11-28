# Fixer report - 2026-11-29 03:13

```
# P2W Fixer - Run Report

**29 Nov 2026 · slot 03:13 → running IST · 32 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8482** of 9011 (94.1%) on 213 documents |
| Check-instances still failing | **529** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **58** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - kept change: 1 code commit(s) in this window, first: finding: the ratchet mark is correct at HEAD (21 vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **50** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (62 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **3.8 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 03:13 → running · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 61 |
| Longest silence | **10.7 min** — from 03:19:01, after `relay: ratchet provenance` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `####` |
| build - compiling the engine | **7 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `########` |
| report - the report and the chain | **0 min** | `#` |
| other - not attributed to a tool | **8 min** | `#####` |

The unattributed row is 12 distinct beat(s) that matched no phase. They said:

- `relay: gaps+status`
- `relay: toolbox read`
- `relay: commit-gate status`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 34 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/29NOV-RELAY-THREE-CARRIED-CLAIMS-RE-VERIFIED-AND-ONE-FALSIFIED.md. IT CORRECTS THREE CARRIED ITEMS. (1) Do NOT open 59-C as the 25 Nov file writes it: _box_moved at HEAD (verify_google.py:2494-2496) is a size-class population test, not the extent test the note describes, so 2/45 -> 44/45 says nothing about this code. 59 is still worth 15.6 clean documents and its lever is unknown again. (2) The annotation /Contents instrument fix HAS ALREADY LANDED (verify_txt.py:735-760, FreeText+Stamp). The only open door on 600_reviewed_invoice_with_annotations is its /Text sticky note's 30 characters, and the fix CANNOT be txt-only: PdfToWord.writeTxt (10013-10015) is a one-line delegate with no PDPage, so the comment flag must be set in pageText (scope both), proven docx-byte-identical by scope.py --prove (4 corpus slices, ~450 s) before the .txt re-convert. Filtering annotationRuns() is still wrong - it would remove the string the .docx check 50_annotation_text asks for. Worth 1 document. (3) The 8 page_count_refused documents are two signatures: four add a page with 0 words + 1 drawing + 16-29 images, four are real text overflow. FALSIFIED: no anchored picture crosses the page box (worst 22.8 pt inside). The one live suspect is 401_trifold_brochure, whose picture is exactly page height (595.3 pt on a 595.3 pt page) - one Google round trip on that one document settles it. ALSO TRUE AT HEAD: 206 scored, 50 clean, 31 documents fail exactly one check (19 on 18 alone, 5 on 60 alone, 3 on 47 alone, 2 on 59 alone). 12 of those 31 are one check from clean on a class that is not 18. POD: a cold pod costs 4 corpus slices (53+53+53+6, ~450 s) after corpus-fetch + jdk-fetch + pod-prep; regress.py --check PASSED on this tree (b030e6edde531cbf).

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

## The handoff was wrong, and following it would have cost two documents

The 02:22 run told the next run to re-record `w:before-first-para` at "its true pre-change level of
212". I built the whole corpus on this pod (214 documents, engine `a05b20eb05fe0fc8`) and counted:

| | carriers of `w:before-first-para` |
|:--|--:|
| corpus at HEAD | **210** of 214 |
| `GOOGLE-SAFE-MARK.json` | **210** of 214 |
| `600_reviewed_invoice_with_annotations` | **0** - not a carrier |

The mark is correct. The 213 that run measured was a **post-change** number, taken from a corpus it
built with its own patch applied. Re-recording 212 would have written a looser mark over a correct
one, permanently.

## The gate is not blocked at HEAD

`regress.py --check` with the corpus present - so `google-safe` actually runs - prints:

```
txt : no document worse than baseline
google-safe : no construct Google ignores has spread
PASS
```

The carried blocker *"no engine change can be committed by anyone"* is false at HEAD. What is true is
narrower and correct: an engine change that **spreads** the construct is refused.

## The patch spreads it by exactly one, and that is why it cannot land

`patches/29nov-600-annotation-overlay.patch`, rebuilt with javac (0 errors), `ConvertOne` on 600:

| 600 | `w:before-first-para` | first two body strings | last two |
|:--|--:|:--|:--|
| HEAD | **0** | `Rate for HSN 8536 confirmed with PO.`, `Approved` | `Amount in words: ...`, `APPROVED` |
| + patch | **1** | `TAX INVOICE`, `Invoice No.` | `Rate for HSN 8536 confirmed with PO.`, `Approved` |

The hoist does what it claims. It also uncovers the page's own first paragraph, `TAX INVOICE`, which
carries a direct `w:before="1190"` - **99.17 pt**, not the 102 pt the handoff quotes. 210 -> 211
against the mark at 210, refused correctly.

The repair is **not** to move the mark: Google drops `w:before` at a page top (55.15 pt asked, 0.33
rendered), so the gap is a construct Google ignores and emitting it buys nothing. It has to be
suppressed where the hoist creates it. My guard for that compiles and **did not fire** - 600 still
measured 1 carrier with the first paragraph still at `w:before="1190"`. The engine is reverted to
HEAD and nothing is committed from it. `FINDINGS/29NOV-RELAY-RATCHET-MARK-MEASURED-AT-HEAD.md` names
the suspect: whether `result.pages.get(0)` is the same `Page` object `addAll(annotationParas)` wrote to.

## Honesty notes

- **No Google measurement this run.** Every number above is XML and a local conversion, not a Google
  export. I did not re-run the 100.5 -> 4.9 pt displacement figure and it is not claimed here.
- The 600 patch's Google gain is the **previous** run's measurement, carried, not reproduced.
- The corpus is built and stamped for engine `a05b20eb05fe0fc8` on this pod, so the next run starts
  warm and `regress.py --check` gates immediately.
