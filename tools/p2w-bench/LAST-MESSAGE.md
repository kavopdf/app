# P2W Fixer - Run Report

**16 Dec 2026 - slot 02:51 -> 03:22 IST - 31 min - 1 attempt, 0 landed**

## Which stage, and the two numbers that decide it

**STAGE A.** Google refused **9**, LibreOffice refused **0**, read live off `gverify.py --report` on the
engine in the tree, `7cef7b3b4a2da27c`, 244 of 244 measured on it. While Google reads above zero the only
legal row is `[page-count]`, and that is the only kind this run took. **Neither count moved: 9 and 0 before,
9 and 0 after.**

| | pass every check offered |
|---|---:|
| **Google Docs** - `gverify.py --report` | **13** of 244 |
| LibreOffice - `gverify.py --matrix` | **68 of the 235 pairs it measured** |

Google is quoted first and it is the number that matters. LibreOffice reads five times better because it is
the renderer the user does not open, which is why every arm below that looked clean there was still broken
where it counts.

## Patches in hand, and what landed

**Patches landed: 0. Rows closed: 0.** One arm was built in four forms and every form was refused by a
measurement of its own. The tree is back on `7cef7b3b4a2da27c` and `regress.py --check` passes on the full
corpus:

    PASS - nothing got worse in the .docx only, and the table matches this engine.

| arm | LibreOffice | Google | verdict |
|---|---|---|---|
| `w:trHeight hRule="exact"`, blanket | pages identical, **4 of 9 lose characters** (eq-matrix-05 695->642, Fillable 51615->51568, 041122 51501->51486, Prakashan 23426->23404) | not rendered | **REFUTED - it clips** |
| `hRule="exact"`, narrowed to four row guards | pages identical, **0 characters lost**, all 9 docx changed | **041122 12->14, Fillable 12->14, Prakashan 12->19 - worse**; other six unchanged | **REFUTED - it pushes rows** |

The arm is the one two findings named as next (`12DEC-THE-CELL-LINE-BOX...` and `AUTO-SLACK-ARM...-16DEC`
4b): `w:trHeight hRule="exact"` is honoured by both readers, so capping the row should stop Google growing
it without moving a LibreOffice baseline. The LibreOffice half of that promise holds exactly. The Google
half does not: **a `cantSplit` row that cannot fit its content inside the declared height is not clipped by
Google, it is moved whole to the next page.** And Google lays a declared row height at
`(round(pt/0.75)+1)*0.75` - always the bucket above - so no declaration can reproduce a drawn pitch that is
not a multiple of 0.75 pt. `atLeast` drifts Google, `exact` pushes Google, the rung costs LibreOffice half a
point a row: **there is no third value of `w:hRule`, and that family is now closed rather than parked.**
Written up in `FINDINGS/ROW-HEIGHT-EXACT-16DEC-fixer.md` and recorded at the top of `FIXER-BRIEF.md`.

**Attempts: 1**, on `page-count:300_prescription_rx`, outcome `reverted`, `moved: 0`, recorded in
`ATTEMPTS.json`. Nine Google renders through Drive this run (one upload per document, fresh export each),
nine LibreOffice renders, four engine builds.

## What remains

The nine are **Google-only refusals** - LibreOffice refuses none of them - so every one is a page Google
lays taller than the source. The measured accounting for `300_prescription_rx`, the one with a full
per-element audit: 30.8 pt from the `w:line=477 auto` floor (the `w:lineRule` family the 15 Dec finding
closed), 22 pt from two paragraphs that draw nothing in LibreOffice and a full line in Google, and 10.4 pt
from a column sized to the drawn text width with 1 pt of slack. **The column is the only one of the three
that is a width fix and so does not move a LibreOffice baseline**, and at 10.4 pt it cannot clear a refusal
on its own.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 128 documents |


## Progress

| Check-instances passing | **9452** of 10226 (92.4%) on 235 documents |
| Check-instances still failing | **774** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - gate snapshot: taken 2026-12-07 17:06 (202 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.34%** — mean 6.71 → 13.92 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **0** of the 235 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |


## The txt

| | |
|:--|:--|
| Measured | **5.5 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |


## Timing

| | |
|:--|:--|
| Slot window | 02:51 → running · 26 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 46 |
| Longest silence | **6.7 min** — from 03:01:50, after `reading cell/row construct findings; picked the trHeight arm` |
| Silences over 2 min | 4 |
| Time with no tool call | **15 min of 25 = 61%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `####` |
| build - compiling the engine | **10 min** | `#########` |
| fix - diagnose and change the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `######` |

## Slot window

**Claimed 02:51, released 03:22 IST - 31 minutes, one attempt, no document moved.** Nothing was landed
because nothing measured better, and the arm that was measured is now closed with its numbers rather than
left for the next run to rediscover.
