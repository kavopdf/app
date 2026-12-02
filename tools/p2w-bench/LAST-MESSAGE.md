# Fixer report - 2026-12-03 03:58

```
# P2W Fixer - Run Report

**03 Dec 2026 · slot 03:58 → running IST · 19 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **0** of 0 (0.0%) on 2 documents |
| Check-instances still failing | **0** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - run window: RUN.json says this run began at 03:58 vs TIMELINE.jsonl records the claim at 03:17, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **0** of the **206** scored re-measured on this engine (e2e92d44fae74de4) - every row was measured on `2d7332b40254490c` (206 of 206), newest 2026-12-02T10:03:34. **52** of the 206 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 206 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:58 | **kept** | 2/214 | t12 part (A) glyph-claiming landed: .txt 041122-Account_Opening_Form and Account_Opening_Form_Fillable_filled each drop t12_word_invention (3 failing checks -> 2), 0 newly failing, 212 unchanged, corp |

## Why nothing moved, in this run's own words

> A change was kept this run, so the honest question is not "why did nothing move" but "what moved, and what the number says it was worth".
>
> **What moved.** The t12 glyph-claiming patch landed as its part (A) only, committed as `4c3b3795`. In the
> `.txt`, `041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` each stopped failing
> `t12_word_invention`. Neither document became clean: both still fail `t06_encoding` and
> `t09_page_furniture`. So the `.txt` corpus is still 211 of 214 clean, and the three open `.txt`
> documents are the same three as yesterday. One check on two documents is real progress inside a class
> and it is not a finished document - the brief says so, and this run is a clean example of why.
>
> **The claim that had to be corrected.** The 01:11 finding that prepared this patch ended with
> "`.txt` would be 214 of 214 clean". That was a misreading of `restamp_txt.py --report`, whose phrase
> "2 documents newly clean" means newly clean *of that check*. I ran the whole recipe and read the
> published table instead of the summary line: 211 of 214, three failing, `t06_encoding` now the most
> common failure. If the run had reported the finding's number rather than the table's, the next run
> would have started from a false baseline.
>
> **The instrument gap underneath it.** `restamp_txt.py --run` scores; `--apply` publishes. The 01:11
> recipe runs `--run` and never `--apply`, so `txt/RANKING-TXT.csv` and `STATE-TXT.json` stay stale -
> and `regress.py --stamp --only txt` will stamp the new engine fingerprint onto that stale table. I
> hit this directly: the gate refused for the *docx* stamp first, and had it refused for the txt leg
> second I would have stamped a table that still described the previous engine. The fix is either to
> make `--run` refuse to exit without `--apply`, or to make the stamp compare a table digest rather
> than a commit date. It is written up in
> `FINDINGS/03DEC-T12-PART-A-LANDED-BLAST-RADIUS-2-OF-214-03DEC-fixer.md` and is the cheapest gate
> integrity change available to the next run.
>
> **Why the Google leg is not the hole it looks like.** The gate prints `google-leg : BLIND`, and the
> Progress table reads `0 of 0 on 2 documents` because the only Google results on this engine are the two
> I collected and both are page-count refused. That is a true zero. But this change cannot have moved a
> Google document, and that is measured rather than assumed: I rebuilt the unpatched tree, converted the
> whole corpus on it, and hashed `word/document.xml` for all 214 documents on both engines. Exactly two
> differ, and they are the two Google refuses to score - at 11 pages against a 9-page source, on this
> engine, on 29 Nov and on 26 Nov, with the same words, drawings and images on the trailing pages. The
> blind spot is empty for this commit.
>
> **What the next run should not do.** Not part (B): it buys `Prakashan` and costs
> `323_credit_card_statement` 0.09 -> 1.05 share@5. Not `18_displacement`: it is parked after 200
> attempts, and the 48.3 leverage figure in the class table was computed before the park. The two
> cheapest open leads are the `restamp_txt --apply` gate gap above, and `59_shape_anchor`, which is worth
> 15.0 clean documents, travels with `18_displacement` in thirteen of them, and has had three attempts.

### The run before this one said

>
>
> The one thing this run fixed is not a document. It is the instrument.
>
> **The Google leg was unreachable for five days and it now works.** `FIXER-BRIEF.md` told every run
> to upload with `GOOGLEDRIVE_UPLOAD_FILE(path=..., folder_id=...)`. That signature does not exist -
> the tool takes only `file_to_upload: {name, mimetype, s3key}`, and nothing said where an `s3key`
> comes from. The missing step is the platform `upload` tool, which turns a local path into that
> `s3key`. Measured this slot: 2 of 2 documents uploaded, converted to a Google Doc and exported as
> Google's PDF on the first attempt, ~40 s each, then scored by `verify_google.py`. The brief's block
> is corrected in this commit. 48.3 documents of leverage were sitting behind a stale code block, not
> behind a hard problem.
>
> **The attempt itself is recorded as `lead` because it refuted its own hypothesis.** Dropping the
> `footRoom` exemption from the pitch-bound row rung declared 341's 25 rows at 250 tw rather than 260 tw
> and changed Google's geometry by **nothing** - med_dy 2.4, worst_dy 21.4, 304 runs, byte-identical.
> The reason is `<w:trHeight w:hRule="atLeast">`: the declaration is a floor, and 341's rows carry
> 13.00 pt of content against a 12.50 pt floor, so Google lays the content and ignores the number.
> 306's table 2 sits *below* its floor, the declaration binds, and there the rung **did** move -
> worst_dy 6.6 to 3.6, still failing. The method that comes out of it: a row-height construct can only
> change what Google lays when the row is floor-bound; test `content height < declared floor` per row
> before spending a Google round trip. This also explains the previous run's puzzle - the cell-box
> construct rewrote the *content* height, which is why it moved 74 and could never move 341.
>
> The engine change was reverted. Nothing was landed, so nothing was risked.

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **20 min ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t06_encoding` - 2 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 03:58 → running · 19 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 17 |
| Longest silence | **5.7 min** — from 04:10:54, after `t12 A-only: reconverting on the patched engine to leave the pod measur` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `#############` |
| record - attempt, handoff, class rows | **4 min** | `#####` |
| other - not attributed to a tool | **3 min** | `####` |

The unattributed row is 8 distinct beat(s) that matched no phase. They said:

- `t12_word_invention -> kept`
- `t12 A-only: blast-radius proof - hashing document.xml on the patched engine`
- `t12 A-only: building HEAD (unpatched) for the blast-radius control`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. TAKE 59_shape_anchor, not 18_displacement. 18_displacement is PARKED after 200 attempts (park_reason in ATTEMPTS.json) and the 48.3 leverage figure in classpick --leverage was computed before the park - do not take it on that number alone. 59_shape_anchor is worth 15.0 clean documents, travels with 18_displacement in 13 of them, and has had 3 attempts. CHEAPEST WIN FIRST, 20 min, no corpus pass: close the restamp_txt --apply gate gap. restamp_txt.py --run scores but does NOT publish; --apply writes txt/RANKING-TXT.csv + STATE-TXT.json. The 01:11 recipe omits --apply, and regress.py --stamp --only txt will then stamp the new engine fingerprint onto a stale table. Either make --run refuse to exit without --apply, or make the stamp compare a table digest instead of a commit date. Measured this slot - see FINDINGS/03DEC-T12-PART-A-LANDED-BLAST-RADIUS-2-OF-214-03DEC-fixer.md. DO NOT land t12 part (B): it buys Prakashan_Print_Fidelity_Handbook and costs 323_credit_card_statement 0.09 -> 1.05 share@5. The t12 .txt result is 211 of 214 clean, NOT 214 - the 01:11 finding's '214 of 214' was a misreading of restamp --report, which means 'newly clean of that check'. The engine is e2e92d44fae74de4 and the whole gverify store is on 2d7332b4, so the Google leg needs ~4 gverify runs before 'fixed' means anything again.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
