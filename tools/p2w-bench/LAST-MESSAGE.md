# P2W Fixer - STAGE B, one row worked, two arms refuted, three tool defects fixed

**Stage B.** Both refusal counts are zero - Google refused **0 of 244**, LibreOffice refused
**0 of 244** - read off `gverify.py --report` this run, not carried from a note. Stage A is clear, so
the work is the pending list and `pending.py` prints **167** rows. Stage C has not started.

**23 Dec 2026 · slot 02:58 → 03:34 IST · 35 min**

**The two clean counts, side by side, both engine bases:** Google **26 of 244** on the engine in the
tree (8 measured on this engine + 18 carried on the byte proof) and **26 of 244** across all engines;
LibreOffice **70 of 244** on the engine in the tree and **70 of 244** across all engines. Google is
the primary renderer and the worse of the two, so 26 is the number that matters.



## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **26** |
| Clean across **all** engines | **26** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 126 documents |

## Progress

| Check-instances passing | **9787** of 10638 (92.0%) on 244 documents |
| Check-instances still failing | **851** |
| Kept attempts vs documents clean | **22** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 57 restamped row(s): 57 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:39 (109 h ago); gate watermark: 21 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **26** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:20 | **reverted** | None/None |  |
| 03:20 | **reverted** | 0/1 | ARM A REFUTED ON LIBREOFFICE - -Dp2w.lineRule=auto (autoScope=single, autoEm=1.15) on 401_trifold_brochure. Built with javac on engine 64b0ff96fafdab9b, converted by ConvertOne, rendered by soffice, baselines read with PyMuPDF and matched to the source PDF by span text. HEAD: 24/24 runs matched, LO  |
| 03:20 | **reverted** | 0/1 | ARM B REFUTED ON LIBREOFFICE - a NEW construct (-Dp2w.lineBox=natural): write the face's NATURAL line height in w:line (20*natural twips, lineRule stays exact) and take exactly that box out of w:before, so before+line/20 is invariant and LibreOffice cannot see the parameter while Google stops substi |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>
>
> Row 1 of the pending list, `txt:Prakashan_Print_Fidelity_Handbook`, was worked twice and neither
> attempt landed, and the reason is not that the writer is hard: it is that the row's four failures
> are not writer failures.
>
> MEASURED FIRST. `verify_txt.py` at HEAD: t01 98.3 (source 100), t03 421 vs 390, t07 1171 vs 1120,
> t12 23240 vs 88. Then per-page non-space character counts put the whole of t12's surplus on page 10
> (src 1865, txt 1961, +96), and the PDF draws those cells once (`DATE OF ISSUE` is one span at
> [306.1, 162.0, 358.2, 170.7] by get_text, rawdict and get_texttrace; 0 widgets, 0 annotations, the
> one Form XObject is an image). The produced .docx has the same text twice, in `tables[9]` (8x2,
> correct) and `tables[10]` (6 rows, the same right-hand column as label-over-value cells plus the
> seal caption). So page 10's duplicate is a MODEL defect and it is in the primary product, not in
> `TxtWriter`.
>
> The other cause, t03/t07/t01, is the 31 missing Latin-Extended/IPA/Greek characters that sit inside
> the correct Urdu and Arabic paragraphs of page 8: `QXPZAC+Noto-Nastaliq-Urdu` maps `<00e8> <>`,
> `<03cd> <>`, `<0118> <>`, and PyMuPDF prints the CODE as a character when the CMap will not name it,
> so the text layer reads `όʂض طوط` for a line that prints clean Urdu. PDFBox emits nothing for an
> empty destination, so the .txt is the more faithful of the two sides. `_unnameable_codes()` already
> handles the U+FFFD spelling of that statement and explicitly skips the empty one.
>
> BOTH ATTEMPTS WERE MEASUREMENT FIXES, NOT WRITER FIXES, AND BOTH MADE TWO CHECKS WORSE.
>
> attempt 1, global count-based removal:  t03 421->392  t07 1171->1134  t01 98.3->97.9  t12 88->121
> attempt 2, ordinal-based removal:       t03 421->421  t07 1171->1171  t01 98.3->97.5  t12 88->158
>
> Both improve t03 and t07 and both make t01 and t12 worse, so both were reverted with
> `git checkout --` and the tree is at HEAD with no .txt changed. Attempt 1 fails because code 0x0022
> maps to nothing and the same page prints real quotation marks from another face, so a count-based
> removal takes the real characters; attempt 2 fails because the ordinals do not align - for this face
> the declaration and the glyph trace disagree about the span boundaries themselves (declaration
> `όʂض` is 3 characters, the trace span is 6), so the substitution lands on legitimate characters.
>
> WHAT THIS RUN LEAVES: the row is not closed, and the reason it cannot be closed from the writer is
> now measured rather than guessed. The next attempt is in `PdfToWord` - find the builder that emits
> table B, which is provably not the row-table detector (`buildRowTable` cannot return a one-column
> table: `if (columns.size() < 2 || columns.size() > 24) return null;`; `keyValuePanels` returns `t`
> below 4 columns; `i = Math.max(j, i + 1)` makes overlapping runs impossible) - and hoist the
> detector's own `claimed` glyph set, which its input filter never consults, to per-page state.
>
> PRIOR ART, FOUND LATE AND MORE IMPORTANT THAN THE ABOVE. ATTEMPTS.json
> `page-count:Prakashan_Print_Fidelity_Handbook` records a 2026-12-18 12:35 attempt: "row ink dedupe: a
> table row whose glyphs another table already writes is not written again. Removed the record panel's
> second copy (8 tokens, 8865 tw of duplicated flow) on Prakashan p10. ... Gate refused: 4 extra
> hairline anchors (3168000x6350 EMU) on the page. Reverted." The mechanism this run proposed was
> therefore written once already, it WORKED, and it died on four hairline anchors rather than on the
> duplicate. And an earlier arm, `sameBlockAcrossGap`, was KEPT on 18 Dec for the same block. So the
> next run narrows the anchor emission instead of rebuilding the rule, and it measures t12, not pages.
>
> A THIRD INSTANCE, MEASURED IN ONE COMMAND. Per-page non-space counts put eq-matrix-05 at +44 on page
> 1 and script-telugu-03 at -9 (a deficit, different cause). The extra-copy family is worth two
> documents, and eq-matrix-05 is a one-page cheap test for a fix.
>
> AND A THIRD ATTEMPT, ON ROW 4, WHICH PRODUCED A DIAGNOSIS RATHER THAN A PATCH. `eq-matrix-05` fails
> t07/t12 by 44 characters. The surplus counter says they are all U+2223, the determinant bars, and
> glyph_truth's source text contains **44 form feeds** and no bar at all: SNOMHW+CMEX10 names code 12
> `vextendsingle` (U+2223) and its /ToUnicode omits the code, so pymupdf prints the code as a character
> and code 12 is U+000C. PDFBox names the glyph correctly, which is why both products carry the bars and
> the source does not. That is the worst instance of this fallback found so far, because the fallback
> character is the page separator the .txt format uses. Widening the `_named_spans` arm to fire on it
> changed nothing at all - the numbers were identical before and after - so it stops at
> `_apply_named_codes`' `if k != total` ordinal check. The next run instruments that line first.
>
> This run also corrected its own record: the eq-matrix-05 attempt reason carried before/after numbers
> that were copied from another row. The true statement is that the patch did not fire.
>
> AND THE DIAGNOSTIC LANDED, WHICH IS THE RUN'S MOST USEFUL OUTPUT. Instrumenting `if k != total` on
> eq-matrix-05 gave "NAMED-DEBUG OK k=419 total=419 replaced=8": the ordinals DO align and the arm DOES
> run, it substitutes 8 characters and never sees the 44 bars, because the loop does
> `if ch.isspace(): continue` and **chr(12) is whitespace in Python**. The bar glyph arrives in the
> declaration as U+000C, so the substitution skips it entirely. That one line is the next run's target,
> and the change must keep the layout's own spaces skipped while not skipping a control character that
> stands for a drawn glyph.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 03:32** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **235** (96.3%) |
| Failing at least one check | **9** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Pending 165 vs 27` | Explore | 03:29 | - | not recorded |
| `Trifold vertical drift` | Explore | 03:29 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 02:58 → 03:34 · 35 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 75 |
| Longest silence | **2.7 min** — from 03:17:15, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **5 min of 17 = 30%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `###########` |
| fix - diagnose and change the engine | **2 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `#######` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `open:401_trifold_brochure -> reverted`
- `two arms built and refuted on LO; finding written; running selfcheck`
- `fixer released (forced)`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 167. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 167 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
## This run, in its own words

**What landed, `769e19d24`, pushed** - two defects in the tools that decide what the work IS:

1. `pending.py:199` - `_apply_skip()` returned a **2-tuple** on its early path and a 3-tuple on its
   main path while the text path at line 1808 unpacks three. Reproduced by stubbing `_skipped_ids()`
   to the empty set: `ValueError: not enough values to unpack (expected 3, got 2)`. That empty set is
   the state at the **end of Stage B**, so the tool that defines the work would have crashed at
   exactly the moment its answer mattered. Now returns `(items, 0, 0)`.
2. `classpick.py` refused with `26 item(s) you can close` while `pending.py` printed
   `PENDING (167)`. Verified against `snapshot.status()`: **68 frozen, 26 open, 141 deferred** (rows
   added after the 07 Dec snapshot), dropped by design. Neither counter was wrong - the refusal
   printed one number for a two-number fact. It now prints both, and says *take*, not *close*.

**Landed, `2f65e5dcf`, pushed** - `pending.py` no longer prints a `0` that is not a measurement. The
attempts line read `ATTEMPTS.json` under `open:<doc>`, got nothing for `401_trifold_brochure`, and
printed `attempts: 0 of 3` - for a document whose history holds **five** prior attempts under the class
keys it fails. **My first reading of this was wrong and is corrected in the finding:** I said the key
space could never match. It can and does - `ATTEMPTS.json` holds **87 row-id keys**. The lookup is
right; the history behind it is incomplete, because attempts recorded before the row-id convention
were never carried onto the document row. The data migration is still owed and is named in the finding.

**Landed, `29f835175`, pushed** - the finding for the row, with the arithmetic and the harness.

**In hand and NOT landed: an engine patch.** `-Dp2w.lineBox=natural`:
`before' = before + line/20 - natural`, `line' = 20*natural`, `lineRule="exact"`. It preserves the
page's pitch on LibreOffice by construction for any parameter and makes Google stop substituting its
own line box - and it still measured **worse on LibreOffice** on both variants, so it was reverted to
`64b0ff96fafdab9b` before any commit. A gated-off property still moves the engine hash and would have
blinded all 244 verdicts. `regress.py --check` PASS after the revert.

**The row, `open:401_trifold_brochure`, 2 of 3 attempts, still open.** LibreOffice honours
`lineRule="exact"` and advances by `before + line/20`; Google does not implement `exact`, lays its own
box at the face's natural line height and charges `w:before` on top. Predicted per-paragraph excess
against the verdict's measured excess:

| paragraph | predicted | measured |
|---|---:|---:|
| 8.5 pt flow lines (before 11.4, hairline 0.6, pitch 12.0) | 1.20x8.5 - 0.6 = **+9.60** | **9.60** |
| 7.5 pt `atLeast` 13 pt rows (before 10.0, hairline 0.5) | 10 + 1.215x7.5 - 13 = **+6.11** | **6.11** |

The engine's `HAIRLINE_EM = 0.069` compensation assumes Google's floor is `0.069 * size`. On this
document Google charges **1.20 * size** - seventeen times the floor.

*Attempt 1, `-Dp2w.lineRule=auto` (already in the tree): refuted on LibreOffice.* LO mean |dy|
**1.22 -> 2.26**, every flow run moving up (MERIDIAN -4.30, WHY CHAKAN -2.30). HEAD is already exact
on all 19 flow runs (dy 0.00); only the 5 rotated-textbox runs are off, by 5.42 and 7.52 pt, which is
a different defect. The repo's own instrument agrees: `gverify.py --lo 401_trifold_brochure` reads
`41/42, LO fail: 18_displacement`.

*Attempt 2, the new construct: refuted on LibreOffice.* With the page-first correction only where the
engine's `pageFirst` flag is set: LO mean **2.80**, MERIDIAN -4.60 against a predicted -4.67. With it
on every paragraph: LO mean **7.13**, the 7.5 pt rows +10.00. Diagnosis: the engine places a **flow**
paragraph's first line at `before + LINE_BASE*box` but a **table-cell** paragraph's line at `before`
alone, and `spacing()` is not told which it is writing. The next step is a one-flag change passing
cell/flow into `spacing()`.

Both arms are LibreOffice numbers. **The Google side of both arms is unmeasured** - that is the next
run's first measurement, not a claim. No document became clean in Google this run.

**Sub-agents: 2 deployed, both registered with `round.py --agent`, both answered.** The first resolved
`pending.py` 167 vs `classpick.py` 27 as two different questions rather than a counter bug, and
independently caught the `_apply_skip` 2-tuple/3-tuple mismatch I then reproduced and fixed. The
second measured the trifold's drift and proposed that `w:line` is written in points into a twips field
- **that was wrong**: `w:line = 1.38*size` is deliberate and documented at `DocxWriter.java:275`, and
`FINDINGS/PITCH-IN-LINE-IS-REFUTED-AT-CORPUS-SCALE-18DEC-fixer.md` had already refuted it at corpus
scale. Verifying instead of trusting it is what produced the real mechanism: Google's line box is
**1.20 em**, not the 0.069 em floor the engine compensates for.

**Row 2, diagnosed and NOT attempted.** `txt:Prakashan_Print_Fidelity_Handbook`, 2 of 3 attempts,
`RANKING-TXT.csv` line 162: 11 applicable, 7 passed, 4 failed. Word-multiset diff of the PDF text
layer against the writer's `.txt`: 4005 vs 4051 tokens, 70 missing, 116 extra - and almost all of that
is tokenisation of combining marks, not loss. Two real character losses, both general: **U+00AC appears
2 times in the PDF and 0 in the `.txt`** (NBSP survives 38 of 38, so it is that character, not
non-ASCII), and the eight longest leader-dot runs are 75/72/67/66/56/56/52/39 in the PDF and
73/70/65/64/54/54/50/37 in the `.txt` - every one exactly **2** short, with total dots 783 vs 782, so
the run is re-derived rather than copied. That is `TxtWriter.java`, not the docx engine, and it is not
fixed here: it needs the `.txt` rebuild plus `txt-gate/regress-txt-gate.sh` over all 244.

**Two disagreements in this report, both resolved in this run.** `report.py` flagged the charter as
stale - it said 8 clean over 161 scored documents where the stores say 8 clean over 164; ran
`charter.py --write`. It then flagged that 2 sub-agents were recorded but no FINDINGS filename carried
their ids; wrote `FINDINGS/Pending 165 vs 27 + Trifold verti - SUBAGENT-FINDINGS-22DEC-fixer.md` with
both agents' results, including the two claims of theirs that did not survive re-measurement. The
self-check row now reads *every field agrees with its second source*.
