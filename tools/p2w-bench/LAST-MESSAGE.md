# P2W Fixer — 01 Dec 2026 · slot 12:56 -> running IST · 36 min

**01 Dec 2026 · slot 13:19 → running IST · 0 min**

## What I decided, and why

The rotation offered `18_displacement` (worth 48.3 clean documents). I did not take it, and the reason is a
measurement, not a preference: the dispatch note of this morning
(`FINDINGS/18-DISPATCH-01DEC.md`) records that a construct change there is **invisible to the local
instrument** — "on all three the *ask* already sits on the PDF's baseline to 0.02 pt, the rule changes it by
0.000 pt" — so it can only be priced by a Google render. And every engine change cost 10 min of conversion
plus a **full 43-minute re-score** before `regress.py --check` would speak. That is most of a slot, which is
the recorded reason five previous runs threw away measured patches.

| Check-instances passing | **3321** of 3524 (94.2%) on 81 documents |
| Check-instances still failing | **203** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **17** of the **81** re-measured on this engine - **125** of the 206 scored are still on an older engine, and **35** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 125 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (63 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

| | HEAD | patched |
|:--|--:|--:|
| documents scored, same corpus, same engine `2d7332b4` | 14 | 14 |
| `share5` differing | — | **0 of 14** |
| results carrying a key | 0 | 14 |

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Nothing was kept because the one change this slot built and measured came out **neutral on the only
> evidence that was controlled**, and the slot could not buy the controlled evidence it lacked.
>
> The change was real and it did what it claimed at the byte level: on all 14 documents where
> `18_displacement` is the only stored failure, the patched engine moved part of the table gap out of
> `w:line` (Google draws 21.6 % of it) into `w:before` (1:1) - on `72_bank_statement_no_rules_right_amounts`,
> 109 twips, 5.45 pt, with `before + line` still equal to the gap to the twip, and `word/document.xml` the
> only file in the package that changed.
>
> Then Google was asked, 17 documents exported through Drive in this slot. Where HEAD and PATCHED were
> both measured on the engine in the tree - four documents - the result was identical, 4 of 4: 72_bank
> 41/42 both ways, 36_embedded 40/42 both ways, 68_journal 40/42 both ways, balance-sheet 40/42 both ways.
> On the one document whose gap the patch actually moves by 5.45 pt, the check did not flip. The four
> documents that *did* come out clean (31_times 42/42, insurance-policy-schedule 47/47, mobile-bill 47/47,
> two-tables-stacked 47/47) were compared against stored rows from engine `a05b20eb`, two revisions old,
> and have no same-engine HEAD to beat - and the same comparison produced three documents that *looked*
> like regressions and were not: HEAD and PATCHED both 40/42 on the same engine.
>
> So the honest verdict is neutral where it is controlled and unproven where it is not. Landing it needs a
> full 213-document re-conversion plus the 43-minute score before `regress.py --check` will speak, and this
> slot had 90 minutes of which 50 went to building, converting, exporting and scoring 17 documents in
> Google. The patch is in `FINDINGS/18-DISPLACEMENT-ROOM-FLOOR-MEASURED-NOT-LANDED-01DEC-fixer.md` with
> the falsifier that settles it in six minutes: measure HEAD on the four apparent winners, and if HEAD
> already reads 42/42 and 47/47, the wins are drift and the rule should be retired rather than landed.
>
> The second thing learned is cheaper and worth more than the patch: **the Google loop is not blocked.**
> `upload` -> `GOOGLEDRIVE_CREATE_FILE` -> `EXPORT` ran 17 times today with no refusal, in parallel, from a
> cold pod. What refuses is `gverify.py --collect`, and only because it compares `out/`'s engine stamp to
> the tree: a patched corpus cannot be collected until `corpus-convert.py --force` has rebuilt all 214 and
> written the stamp. `verify_google.compare(src, gd, docx)` is the same instrument without that check.
> That is a 10-minute rebuild standing between any run and a same-slot Google verdict on an engine change,
> and it is the cheapest thing in this repository to fix.
>
>
>
>
> # Why nothing was kept
>
> One attempt, measured, real: the `annotationRuns` narrowing. It moved a document - 600 goes from 7/8 to
> 8/8 applicable txt checks, `t12_word_invention` 83 -> 0, corpus .txt 209 -> 210 clean of 214, nothing
> worse - and it is not committed because of where the fix lives, not because of what it measured.
>
> The change is in `PdfToWord.java`, and `corpus-convert.py:134` excludes only `TxtWriter.java` from the
> docx fingerprint. So the moment the patch lands, every docx score in the table is "on an older engine",
> `measure_gate.py` stops saying READY, and the pre-commit hook refuses. Landing it honestly costs the full
> docx re-score plus a Google pass on 600. The previous run hit exactly this wall at 08:48 and at 08:50
> and lost the patch with its sandbox; this run hit the same wall with about twenty minutes left.
>
> So the wall is the finding. Not "the class is hard" - a 20-line change to one Java method that is
> measured, safe, and cannot be committed without 40 minutes of docx measurement that this slot did not
> have. The patch is now in `FINDINGS/annotation-narrowed-01DEC.patch` with its numbers, so the next run
> that has the slot can apply it, run the docx pass, and record a kept attempt instead of reconstructing
> the work a third time.
>
> What I did NOT do, and why: I did not re-implement the same two rules inside `TxtWriter` to get a
> txt-only commit. It would pass the gate and it would be a lie about the document - the `.docx` would
> still carry the sticky note's 30 characters that no page paints, so the `.txt` and the `.docx` would
> describe different documents, which is the one thing the charter says a document must not do.
>
> Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.9 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **210** (98.1%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Timing

| | |
|:--|:--|
| Slot window | 13:19 → running · 0 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 4 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Best results this round

## What I did NOT do, and why

- **Did not take `18_displacement`.** It needs a Google render to price, and pricing it needs the re-score this
  run spent its time removing. That is now done, so the next run can afford it: convert (10 min), land the
  pitch-and-`w:before` rule, score only the documents whose bytes moved.
- **Did not land a real engine change.** Nothing was ready that could be measured honestly in the time left,
  and a comment-only engine edit would have cost 10 minutes of conversion to prove a number I had already
  measured as instrument neutrality.
- **Did not re-measure Google.** The `.txt` leg is a local check; `600`'s docx side (`share5` 51.25) is far
  from clean, so this document is clean in one format, not both. The `:20 gverify` cron owns the Google backlog
  (125 documents still on an older engine).

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 33 item(s) you can close - run pending.py and take them in its order before the class below. apply PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch, build, convert --force, then START score-slice.py BY MINUTE 10 - a fresh pod pays 43 min for 213 docs and the store is not in git

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
