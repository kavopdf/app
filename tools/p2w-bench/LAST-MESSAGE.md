# P2W Fixer - 29 Dec 2026

slot 16:55 → running IST · 34 min

**Stage: C (new document fixing).** Google refused **0 of 244**, LibreOffice refused **0 of 244**.
The Stage B gate snapshot is **CLEAR** (68 frozen, 0 still open), so Stage C is open.

**Google clean 36 of 244. LibreOffice clean 77 of 244.** Google is the number that counts.
`.txt` 242 of 244 (2 documents fail `t01_word_accuracy`).

## What this run did - two attempts, both built and measured, both REVERTED

No change was committed to the engine. Engine `3fd8de454c1d069e` is unchanged, the corpus is
244/244 warm on it and `docx-moved.py` reads **0 moved**; `regress.py --check` **PASS**.

**Attempt 1 - the startcluster gutter bound (`txt:eq-inline-01`, attempt 4).**
The 19 words eq-inline-01 loses are cut off by a FALSE COLUMN GUTTER: the fallback detector that
exists for "a page where the columns are already separate lines, so no line spans anything" had
never enforced that premise. On this one-column page it clustered equation fragments into two
"columns" and put a gutter at 378.17 that 11 of the page's 36 lines cross; the line was cut there,
the tail became a row-mate of a line that is not the first of its paragraph, and
`if (line.mate) continue;` dropped it. Guard: a bound more than a quarter of the page's lines
cross is refused. Engine `38b116aec49e3c35`, 14 of 244 `word/document.xml` moved.
`.txt`: eq-inline-01 `verify_txt.py` **9 passed / 3 abstained PASS** (t01 92.3 -> 100.0); txt gate
"no document worse". **Google** (`gcheck.py`, tag `p2w-guttercross-29dec`, suffix `guttercross29decA`,
13 of 14 measured): eq-inline-01 34->33, 70_magazine_drop_cap_photo_caption 42->41 (CLEAN -> failing),
checkbox-mixed-07 42->41 (CLEAN -> failing), 78_mixed_english_devanagari_line 36->35,
table-of-contents-dot-leaders 40->37; gains 28_value_overflows_cell_txtpos 38->39 and
checkbox-blank-05 39->42 CLEAN. **Reverted - five Google regressions, two of them a clean document
made unclean.** No threshold separates them: the crossing fractions overlap (30.6 % against
30-62 %) and the endNear==0 && startNear==0 signature is shared with checkbox-mixed-07, which
regressed.

**Attempt 2 - the empty ToUnicode entry (`txt:Prakashan_Print_Fidelity_Handbook`, attempt 4).**
Its 5 lost characters are glyphs whose `/ToUnicode` bfchar maps the code to an EMPTY string
(`<0034> <>`); PyMuPDF prints the code point. Fallback: use the character code when the mapping is
empty. It exposed a latent non-transitive comparator at `PdfToWord.parasOfGlyphs` (threw
"Comparison method violates its general contract" and failed the conversion) which was banded; with
both in, Prakashan converts but the `.txt` **fails `t07_symbol_counts` (1117 vs 1171) and
`t12_word_invention` (23189 vs 60)** where at HEAD it failed only t01. **Reverted** - the fallback
invents ~60 words. Single-document probe only; the corpus was not converted with it.

Both attempts are recorded in ATTEMPTS.json (attempt 4/3, row skipped again) and written up in
FINDINGS/29DEC-THE-GUTTER-IS-THE-MECHANISM-THAT-LOSES-THE-19-WORDS-AND-THE-CROSSING-THRESHOLD-DOES-NOT-ISOLATE-IT-29DEC-fixer.md.

## Sub-agents: 2 of 2 deployed

1. **Record question on the trHeight arm.** A trHeight-lowering arm WAS tried: 18 Dec arm B
   (`rowbucket.py`, atLeast trHeight -15 tw) - LO 9/9/10 unchanged, refused because blanket
   application moves LibreOffice ink 0.75 pt a row; 19 Dec row-lattice took Google refusals 3->6
   (refuted); 20 Dec and 21 Dec probes showed lowering the declared height does not pull the row
   down. Also returned the solo-18 set: 48 documents, 26 carry a drawn insideH, 11 are LO-clean.
2. **Prakashan t01 diagnosis.** 57 lost tokens are mostly word-boundary artifacts; the character
   deficit is 5 (3x '4', 1 'H', 1 '.') and those characters are absent from the docx too - a
   model-side glyph with an empty /ToUnicode, dropped at PdfToWord.processTextPosition:2346.

## What remains

Google clean 36 of 244 against a target of 243; `18_displacement` still holds 200 of 244. `.txt`
242 of 244, both remaining failures engine-side. Both `txt:eq-inline-01` and
`txt:Prakashan_Print_Fidelity_Handbook` are back at the 3-attempt skip limit.

# P2W Fixer - Run Report

**29 Dec 2026 · slot 16:55 → running IST · 34 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **36** |
| **Clean - every check offered, derived by truthnow.py** | **36** of 244 |
| Engine the count describes | 3fd8de454c1d069e |
| Age of that measurement | 81 min |
| Clean across **all** engines | **36** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **48** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9880** of 10639 (92.9%) on 244 documents |
| Check-instances still failing | **759** |
| Kept attempts vs documents clean | **53** classes with a kept attempt, **36** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **36** of those 36 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_dA-13 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (48 h ago) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **34** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.48%** — mean 6.71 → 14.67 |
| Regressions | **144** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **36** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:25 | **reverted** | None/None | ATTEMPT (29 Dec fixer, this run) - THE EMPTY ToUnicode ENTRY. Prakashan's t01 character deficit is 5 (3x '4', 1 'H', 1 '.'), all glyphs whose /ToUnicode bfchar maps the code to an EMPTY string (<0034> <> in the Gurmukhi CMap, xref 165) - PDFBox getUnicode() returns empty and PdfToWord.processTextPos |
| 17:25 | **reverted** | None/None | ATTEMPT 4 (29 Dec fixer, this run) - THE STARTCLUSTER GUTTER BOUND: the fallback column detector that exists for 'a page where the columns are already separate lines, so no line spans anything' had never enforced that premise. eq-inline-01's single column of prose has wide-gap equation fragments sta |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> A document DID move this run: Google clean 33 -> 36 of 244.
>
> Attempt 60 took attempt 56's Arial auto-box construct unchanged and changed only its SCOPE.
> Attempts 56-59 built the construct and were reverted on the LibreOffice pixel ratchet; read
> together they prove the lift that clears Google (Google is ~2.5 pt low at HEAD) IS the lift
> that costs LibreOffice (LO puts the first baseline of a 240-auto box at 0.936 em, Google at
> 0.905 em), so no w:spacing attribute separates the two readers. What was wrong was the scope:
> gated on boxExactDocOk alone the arm reached 7 anchor-free documents, and four of them (412,
> 416, 417, 602) pay LibreOffice pixels for no Google gain at all. Scoped to docSourcePages == 1
> - the one-sheet scope widgetAuto() already uses - the blast radius is 3 of 244 word/document.xml
> (410, 413, 414) and all three become 42/42 CLEAN in Google. LO share@5 rose on two of them
> (413 0.38->0.78, 414 0.00->0.06; 410 0.00->0.00), justified in DEBT-JUSTIFIED.json and frozen
> because Google gained on the same document (OWNERSHIP 4t).
>
> What the run could not fix, and wrote down instead: regress.py's "a LibreOffice regression is
> ALLOWED when Google improved on the same document" branch is DEAD for any document whose
> word/document.xml moved - google_failed_committed() puts the row in HEAD_STALE (line 1018) and
> the loop at 1618 pops it out of g_before, so the allowance test at 1758 refuses it before the
> comparison at 1760 is reached. Two sub-agents confirmed it from the code and from history: the
> branch has never fired since HEAD_STALE landed (20 Dec), and OWNERSHIP 4t (23 Dec) cites line
> numbers that are not the branch's. That is a real defect in the gate and it is the next run's
> Stage D work, not something to patch in the same commit as an engine change.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-29 16:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-13` | has a trHeight-lowering arm (0.75 pt per ruled row)  | 17:27 | 17:28 | 1 min |
| `txtB-01` | where does Prakashan_Print_Fidelity_Handbook lose it | 17:27 | 17:28 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 16:55 → running · 34 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 72 |
| Longest silence | **17.7 min** — from 17:05:10, after `Stage C: taking the .txt t01 model-side drop (eq-inline-01) - deployin` |
| Silences over 2 min | 2 |
| Time with no tool call | **20 min of 32 = 61%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **14 min** | `##########` |
| measure or build - a conversion, screen or compile writes no beacon | **17 min** | `############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 120 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 120 item(s) you can close - run pending.py and take them in its order before the class below. Stage C open: Google clean 36 of 244, LibreOffice 77, refused 0/0 both, snapshot CLEAR. 29 Dec attempt 60 LANDED the ARIAL AUTO-BOX arm scoped to a ONE-SHEET anchor-free document (docSourcePages==1 in DocxWriter.arialAutoFace): 3 of 244 word/document.xml moved (410, 413, 414), all three 42/42 CLEAN in Google, Google clean 33 -> 36. LO share@5 rose on 413 0.38->0.78 and 414 0.00->0.06, justified in DEBT-JUSTIFIED.json and frozen; LO clean 77 unchanged. Engine 3fd8de454c1d069e. DO NOT re-run the Arial auto-box family unscoped: the multi-page anchor-free docs 412/416/417/602 pay LO pixels for no Google gain (417 and 602 gain no check at all). NEXT STAGE D DEFECT, proven by two sub-agents: regress.py's 'a LibreOffice regression is ALLOWED when Google improved on the same document' branch is DEAD for any document whose word/document.xml moved - HEAD_STALE (regress.py:1018) pops the row out of g_before at :1618 so the allowance test at :1758 never reaches the comparison at :1760; it has never fired since 20 Dec, and OWNERSHIP 4t cites the wrong line numbers. Fixing that is the highest-value pipeline work in this slot. The .txt half is 242 of 244 (2 t01_word_accuracy).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
