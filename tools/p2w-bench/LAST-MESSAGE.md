# P2W Fixer - Run Report

**16 Dec 2026 · slot 03:53 → running IST · 49 min**

## Which stage, and the two numbers that decide it

**STAGE A.** Google refused **9**, LibreOffice refused **0** - read live off `gverify.py --report` on the
engine in the tree, `7cef7b3b4a2da27c`, 244 of 244 measured on it. While Google reads above zero the only
legal row is `[page-count]`, and that is the only kind this run took. **Neither count moved: 9 and 0 before,
9 and 0 after.**

| | pass every check offered |
|---|---:|
| **Google Docs** - `gverify.py --report` | **13** of 244 |
| LibreOffice - `gverify.py --matrix` | **68 of the 235 pairs it measured** |

Google is quoted first and it is the number that matters.

## Patches in hand, and what landed

**Engine patches landed: 0. Rows closed: 0. Documents moved: 0** (`report.py`: "4 attempt(s), 0 kept").
Two arms were built, measured on both renderers, and refused by their own measurement.

| arm | Google | LibreOffice | verdict |
|---|---|---|---|
| auto construct, `lineRule=auto autoBox=advance autoFirst=0 autoScope=single` | **9 -> 6** refused (300 2->1, price-list 2->1, script-dev 2->1 CLEARED; 330/eq-matrix/itr unchanged; 041122/Fillable/Prakashan byte-identical) | refusals 0 -> 0, but baselines move on **24 of 24** sampled changed documents, median 0.7-23.8 pt, max **64.20 pt** | **REFUTED - it moves every line it touches** |
| line-raise (`w:line -> 1.15*sz`, `w:before` cut by the same), 276 paragraphs, 10 documents | not rendered - refused on the other leg first | neutral on **4 of 10**, moves 6 of 10 (eq-matrix 207.60 pt, script-dev 9.60, itr 4.70, admit-card 2.20, 330 2.20) and takes **300_prescription_rx 1 -> 2 pages** | **REFUTED - it breaks the renderer that was right** |

Attempts recorded in `ATTEMPTS.json` with their numbers: `page-count:300_prescription_rx` (auto construct)
and `page-count:330_cad_drawing_sheet` (line-raise). **0 of 9 refusals cleared, and the two arms that would
have cleared 3 of them are now closed with a measurement instead of a guess.**

## What did land: two defects in the measurement layer

Both were found by trying to measure an arm, and both made every arm's page count describe a document the
pipeline never ships.

1. **`variant-convert.py` could not carry a `-D` flag at all**, and it did not run `corpus-convert`'s
   `_merge_carriers()` pass - so an arm built by it differed from the product on **44 of 244 documents** and
   by **two Google pages on `041122-Account_Opening_Form` (raw 14, product 12)**. My own first comparison
   this run "found 44 stale documents" and they were not stale; the instrument was. Fixed: it now carries
   `P2W_PROPS` and runs the same pass.
2. **`corpus-convert.py --ensure` trusted a fingerprint over the `.java` and a readable zip** and could not
   tell a cache built by a different binary from one this engine wrote. The stamp now records
   `word/document.xml` per document, and the warm path compares all 244 against it plus a 12-document stride
   sample reconverted **through the real pipeline**. **Proven to fire:** one document was tampered with in
   place and `--ensure` named it and rebuilt it.

Both gates re-run after: `regress.py --check` **PASS** on the full corpus, `google-safe` PASS, txt gate
**PASS** (244 compared against 244).

## Two audits, and what they measured

Both read **Google Docs' own PDF export** against the source PDF - the first per-line accounting this class
has had. Extra height Google inserted, per document: `300_prescription_rx` 83.69 pt,
`script-devanagari-heavy-08` 202.29 pt, `price-list-right-aligned-amounts` 50.66 pt,
`330_cad_drawing_sheet` 93.71 pt, `itr-computation-with-slab-table` 52.99 pt, `eq-matrix-05` 873.02 pt.
Four of the six are **not** the line box: `330` is structural, `itr` is `w:trHeight` bucketing, `eq-matrix`
is 59 extra baselines (30 -> 89) because the matrix grid was serialised into the flow.

## What remains

9 Google refusals, 0 LibreOffice. 213 rows pending. Every one of the nine now has a per-line accounting in
`FINDINGS/GOOGLE-EXPORT-GROWTH-*.md`, which is more than it had this morning. The next attempt is named and
sized: **the face's own natural line height, per face, from the font file** (`probe-face-em.py` exists for
exactly this) - not a constant, because the naturals measured here span 1.117 to 1.555 em, which is also why
`-Dp2w.autoEm=1.18` failed on 15 Dec.

## Findings committed

* `FINDINGS/THE-AUTO-CONSTRUCT-CLEARS-THREE-GOOGLE-REFUSALS-AND-MOVES-EVERY-BASELINE-IT-TOUCHES-16DEC-fixer.md`
* `FINDINGS/THE-LINE-RAISE-RULE-IS-REFUTED-BECAUSE-ONE-EM-CONSTANT-CANNOT-EXPRESS-A-FACE-16DEC-fixer.md`
* `FINDINGS/GOOGLE-EXPORT-GROWTH-300-AND-SCRIPTDEV.md`, `FINDINGS/GOOGLE-EXPORT-GROWTH-FOUR-DOCS.md`

## The txt

| | |
|:--|:--|
| Measured | **7.0 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 03:53 → running · 49 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 50 |
| Longest silence | **32.5 min** — from 03:53:53, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **41 min of 48 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| fix - diagnose and change the engine | **9 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **32 min** | `###############` |
| record - attempt, handoff, class rows | **2 min** | `#` |
