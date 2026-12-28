# The ceiling is 32 of 244, and no tool said so

**28 Dec 2026 · fixer slot 18:23 IST · engine 2adf93eb9e144e04 (unchanged) · Stage C (gate open),
Stage D work · no engine change this run**

Every number below is read from the store in the tree (`benchmarks/gverify/*.json`, 244 records)
by a script this run, or printed by the tool named beside it.

## 1. The number the pipeline never printed

    clean now                                            30 of 244
    documents failing 18_displacement                   206
    documents whose ONLY failure is 18_displacement       53
    documents failing 04_chars_missing                    61
    documents whose failed set holds NO skipped check     32   <- the ceiling

`18_displacement` has been `state: skipped` in ATTEMPTS.json since 23 Dec 07:21 (43 recorded
attempts, limit 10). `04_chars_missing` is `state: skipped` at 5 attempts (re-opened twice today,
13:39, and re-skipped). classpick.py refuses to hand out a skipped class, and
`clean_leverage()`'s own docstring is explicit that a document is clean only when ALL checks pass.
So **no class classpick can hand out reaches more than 32 documents**, against a goal of 243.

Measured with `classpick.py --leverage` BEFORE this run's change: it printed
`18_displacement 100.2` under the header **"worth, in CLEAN documents"**, then
`suggest : 51_field_values` (a class that is 1 document wide, and whose own 51_field_values
failure is displacement - see FINDINGS/26DEC-FIELD-51-FIELD-VALUES-...). Nothing on the page said
the goal was out of reach. snapshot.py was CLEAR. So the gate said "open", the rotation handed out
a 1-document class, and the ceiling sat at 32.

## 2. Two defects in the leverage table (both fixed this run, tools/p2w-bench/classpick.py)

**(a) The unit was wrong.** `clean_leverage()` returns the SUM of `1/len(failed)` over the documents
that fail a check - a fractional share of a clean document. The table printed that sum under the
header "worth, in CLEAN documents", so 18_displacement read as *worth 100.2 clean documents* when
clearing it ALONE makes exactly **53** documents clean. Both numbers are printed now, each under its
own name:

    check                             share alone -> clean
    18_displacement                   100.2             53
    59_shape_anchor                    23.0              0
    ... every other check                  0

Only ONE check in the whole table has a non-zero "alone -> clean" count. The rest are 0: clearing
any of them alone makes no document clean, because 206 of 244 also fail 18_displacement.

**(b) Nothing printed the ceiling.** `classpick.py` now prints, on both the `--leverage` branch and
the plain (rotation) path, a block computed from the same store and the same `skipped_classes()`
the picker uses:

      THE CEILING WHILE A CLASS IS SKIPPED
      clean now                            : 30 of 244
      ceiling, skipped classes stay skipped: 32 of 244   (goal 243)
      documents held back by a skipped class: 212
          18_displacement              206 document(s)
          04_chars_missing             61 document(s)

      NO CLASS classpick CAN HAND OUT REACHES 243. 212 of 244 documents fail a check that a
      skipped class owns; the only work that raises the clean count past 32 is reopening one
      of those classes (skip.py --reset <class>) and attempting it again.

## 3. What this run did about it

`python3 tools/p2w-bench/skip.py --reset 18_displacement` - state open, the 43 attempts kept (the
reset lifts the skip, not the tally). The ceiling then reads 183 of 244 (limited by
04_chars_missing). It is a prerequisite, not a fix: `attempt.py` refuses an attempt on a skipped
class, so the class could not be attempted again at all until this was done.

**NOT done, and said so rather than implied:** the class is still in ROTATION.json's hand-written
`exhausted` map (watchdog, 25 Nov), whose own overturn clause is "one measured attempt that moves a
document under this class on the current engine". That clause has not been met, so the entry stays.
classpick will therefore still not suggest 18_displacement; the ceiling block is what tells a run
where the ceiling is.

## 4. Two sub-agents, two questions (2 deployed, the cap)

**A - is 18_displacement a false positive on its three thinnest documents?**
(`18_displacement-413-414-415-VERDICT.md` in the run's output)

VERDICT: **REAL DISPLACEMENT - the check is right, no change warranted.** `ds` is built from the
matched pairs (`verify_google.py:6528`), so `len(ds)` is a match count; but for 413 / 414 / 415 the
page's whole text IS two spans (measured from the source PDFs: 2 spans each, sizes 11 pt), so
`n_out == len(ds)` is 2 of 2 real. The displacement is 9.82 pt and 21.82 pt against a 3.85 pt
tolerance, the two differ by exactly 12.00 pt (the render's pitch is 12 pt larger than the
source's), and the same .docx scores 42/42 in LibreOffice with med_dy 0.1. The clause is not even
load-bearing: the tail clause (`worst_over_tolerance 5.67 > 2.0`) fails all three independently.
Store-wide: 0 pages fail on `every_run_out` alone.

**B - were the 18_displacement refutations measured on today's engine?**
(`18_displacement_engine_staleness.md` in the run's output)

**No. All 20 recorded history entries, and all 14 refuted arms, were measured on an engine older
than 2adf93eb9e144e04.** 14 docx-changing engine commits landed since the last attempt (18,
`d891234b6`, 22 Dec 19:21 UTC): `c7f719a07`, `2449c5171`, `6ba32cd79`, `a4720e876`, `74430aba9`,
`5fff33114`, `eae504669`, `cf23002d7`, `46c5b58b7`, `e62d3309d`, `dabb102b0`, `5401f395f`,
`81331a4ec`, `71701eaa7`. **37 of today's 53 solo-18 documents' .docx are not the document that was
measured** (168 of 244 changed). So "no untried lever exists" (FINDINGS/28DEC-AGENT-18_DISPLACEMENT-
NO-UNTRIED-GOOGLE-SAFE-LEVER-...-28DEC-agent.md) rests on measurements of a different engine.

Its ranked recommendation for the next attempt: **re-measure attempt 15 (22 Dec 01:19,
`insideH` -> `w:pBdr` + spacer `w:before` 172 -> 55)** - the only refuted arm that brought a
solo-18 document to the threshold (n_out 196 -> 4 of budget 11, med_dy 11.1 -> -1.2), whose single
named blocker was the footer band emitted as a last BODY paragraph, and the footer band is exactly
what `74430aba9` and `5fff33114` rewrote since.

## 5. State after the run

- Engine unchanged, corpus not reconverted, `regress.py --check` PASS, `selfcheck.py` 221 of 221
  parse clean, 0 tools raise.
- `classpick.py` changed (the two defects above); `ATTEMPTS.json` changed by the reset.
- Google clean 30 of 244, LibreOffice 75 of 244, refused 0 / 0, .txt 242 of 244 (2 failing, both
  t01_word_accuracy: eq-inline-01 and Prakashan_Print_Fidelity_Handbook).
