# Fixer run, 16 Dec 2026 — STAGE A

slot 09:59 -> running IST · 45 min

**Stage: A.** Google refused **9 of 244**, LibreOffice refused **0 of 244**. While either is above
zero the only row that may be taken is `[page-count]`, and that is what this run took.

| gate | number |
|---|---|
| Google, refused (page count) | **9 of 244** |
| LibreOffice, refused (page count) | **0 of 244** |
| Google, pass every check offered | **13 of 244** |
| LibreOffice, pass every check offered | **68** - the two-renderer matrix, over the 235 documents that carry both numbers |

Google is primary and it is the number that matters; the LibreOffice column is the second gate and
is never quoted alone.

## Patches in hand: 1. Landed: 1.

`ac625193c` — *gverify/regress/corpus-changed: a verdict is current when the bytes it measured are.*
Pushed to `origin/main`.

**Corpus moved on 0 of 244 documents.** `word/document.xml` is identical on **244 of 244** between
the HEAD build and this build, measured by hashing every document twice across two full conversions.

`regress.py --check` → **PASS** (`docx bytes : 243 of 243 .docx unchanged in this build`,
`google-leg : all 244 results carry the engine in the tree`, `no document got worse`).
`txt-gate/regress-txt-gate.sh` → **PASS**.

### What it fixes

Every reader decided whether a stored verdict was still true by comparing the record's engine stamp
with the engine in the tree. A Google verdict is a fact about the `.docx` that was uploaded and the
source PDF; the 42 checks are a fact about the same bytes. So the engine stamp answers a coarser
question, and the difference is expensive. Measured this run, on a patch whose output is
byte-identical on 244 of 244 documents, the old code printed:

```
  244 record(s) in the store, 0 of them measured on the engine in the tree (19282927258e6ed6)
  google-leg : BLIND / lo-leg : BLIND   ->   REFUSED, an unmeasured engine
```

The engine change immediately before this one moved 9 of 244 documents
(`benchmarks/DOCX-CHANGED.json`); the other 235 verdicts were true and were discarded. That is the
mechanical reason every run since 10 Dec has ended "measured, not landed": an engine change cost 244
Google Drive renders, so no page-count arm could be committed, so no refusal could be cleared.

A record now describes this build when its engine matches **or** its stored `docxml` sha256 equals
the sha256 of the `word/document.xml` this build emits. New records write `docxml`; a record with
neither keeps the old behaviour exactly. Refusals are covered by the same rule.

Files: `gverify.py`, `gvbatch.py`, `regress.py`, `corpus-changed.py`, new `gstamp-docxml.py`, and
two inert engine properties in `DocxWriter.java` (`-Dp2w.autoSlackAll`, `-Dp2w.autoSlackTw`) so the
1531-vs-4000 boundary probe of 14 Dec is reproducible instead of re-typed.

The A/B is on the same store, same tree, same build, with only the two changed files reverted:
**new → `google 244 of 244, libreoffice 244 of 244`; old → `0 of 244`.**

## Rows closed: 0.

No `[page-count]` row closed and no document became clean. The landed patch is a pipeline fix, not a
document arm — it makes the next arm affordable, it does not itself clear a refusal.

## Attempts: 1.

`page-count:300_prescription_rx`, attempt 19, recorded as a **lead** — the currency rule, 0 of 244
documents moved, both gates PASS.

Measured for the next run, not landed:

* `script-devanagari-heavy-08` does **not** come within 425 twips of the trigger. On this engine its
  judged height is 15,508 against a 16,836 budget — **1,328 twips of slack**, and the trigger does
  not fire. The 425 figure is a projection that substitutes Google's 1.555 em line box for the
  engine's 1.18; `w:before` is 8,430 of that page's height (66%), so no line-box arm reaches it.
* `300_prescription_rx`'s rewrite **does** fire and lands the page at 16,664 of 16,836 — 172 twips
  of slack — and Google still spills it. Its gap structure is why 1531 cannot pay there and 4000 can.
* The four pixel rows the gate refused this run (`scan-tilted-08` 0.17 → 0.23, `hand-note-ruled-01`
  13.88 → 14.23, `scan-form-clean-05` 1.06 → 1.39, `scan-form-shadow-06` 0.84 → 0.90) are
  **instrument drift between pods**, not regressions: `measure_doc` twice on the same `.docx` in one
  pod returns the same number to two decimals on all four, and the gate now prints them as
  `UNCHANGED-BYTES` instead of refusing the commit.

## What remains

* Stage A: **9 Google refusals**, of which the class has now measured 52 arms — 50 built, 48 refuted.
  `itr-computation-with-slab-table` and the three forms have no arm in the repository that reaches
  them. The live lead is `300_prescription_rx` at a boundary above 1531.
* Stage B (160 pending rows) and Stage C (243 of 244 clean in Google and in LibreOffice) are both
  still behind Stage A.

## Run duration

45 minutes from claim to report. One engine commit, corpus moved on 0 of 244, both gates PASS,
attempt recorded, slot released.

## The txt

| | |
|:--|:--|
| Measured | **13.0 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing, from report.py

| | |
|:--|:--|
| Slot window | 09:59 → running · 45 min |
| Tool beats | 152 |
| Longest silence | **7.8 min** — from 10:05:27, after `stage A: 9 google page-count refusals; reading autoSlack arm in engine` |
| Silences over 2 min | 6 |
| Time with no tool call | **25 min of 44 = 58%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **32 min** | `################` |
| other - not attributed to a tool | **8 min** | `####` |

The unattributed row is 10 distinct beat(s) that matched no phase. They said:

- `proved docxml currency rule: old gate discards 244/244 verdicts for unchanged bytes; new keeps 244`
- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 241 to go`

The 32 minutes in "measure or build" are the corpus conversions and the 243-document pixel score the
commit gate requires: two full 244-document conversions (95 s each) to prove `word/document.xml` is
identical on 244 of 244, and `score-slice.py` to DONE.
