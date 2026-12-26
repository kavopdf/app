# 26 DEC — two fixer runs held the slot at once and spent `chars-missing` attempt 5 twice: the no-beat grace was 15 minutes and the prompt orders a beacon every 25

26 Dec 2026, fixer (08:23 IST slot). Stage D, pipeline. Change: `tools/p2w-bench/round.py`,
`CLAIM_NO_BEAT_GRACE_MIN` 15 -> 25 (`== BEACON_MAX_MIN`).

## What happened, measured

    git log origin/main, 26 Dec
      02:29:36Z  067c9ba3d  claim: fixer takes the slot        <- the 07:59:46 IST fire
      02:53:07Z  a6fe4c534  claim: fixer takes the slot        <- this run, 08:23:07 IST
      03:07:33Z  6772599d7  chars-missing attempt 5/10: the in-place hoist flush ...   (run 1)
      03:12:45Z  eb929a74d  attempt: defect-group-big:chars-missing -> reverted (9 of 32)  (run 2 = this one)

`ROUND.json` at every commit in that window carries `fixer.started = 1798253587.369` = **02:53:07Z**
(this run's claim) and `fixer.last_beat = 1798251232.729` = **02:13:52Z** (the PREVIOUS run's beat).
`refs/heads/beacon-fixer` head was `a6fe4c534` - the 02:53:07 claim itself. So the 07:59:46 fire
claimed at 02:29:36Z, beat nothing to origin, and its claim was gone 23.4 minutes later.

`TIMELINE.jsonl` for the same slot: a `claim` at 07:59:46 IST, tool beats at 07:59:46 ... 08:08:24,
then nothing until 08:37:05. No `round.py --heartbeat` line, no beacon commit - the run worked
(it built engine `4f82ace98bf65da7`, converted 244/244, measured 32 documents in Google) and never
pushed a beat.

`round.py:claim()` reaps a claim that has no beat since it was taken at
`CLAIM_NO_BEAT_GRACE_MIN` (15) - the age is measured from the last real beat, so a claim 23.4 min
old with the previous run's beat 39 min old read as "nobody is home". `--claim-fixer` at 08:23:07
answered `fixer claimed at 08:23 (on origin)` and took a slot another run was holding.

## What it cost

**`defect-group-big:chars-missing` attempt 5 was carried by both runs** - the same arm (the
in-place hoist flush on top of attempt 4's base), built twice, 244 documents converted twice, and
Google measured for the same 32 documents twice (releases `p2w-hoistinplace-26dec` and
`p2w-hoist-inplace-26dec`). The row's 10-attempt budget paid for it twice: `ATTEMPTS.json` shows
attempt 5 at 08:37 (run 1), and this run's own record at 08:42 conflicted with it at
`git pull --rebase`; it was dropped rather than merged, so attempt 5 stands once.

**The one useful thing the duplication bought is an independent replication.** This run's arm is
run 1's **variant B** (its ledger entry: "B = same without the `!ctx.inHoist` cap guard"), built
independently on engine `6b44aeee32ea15bc` and measured independently with `--suffix hi26a` /
`hi26b` on release `p2w-hoist-inplace-26dec`. Its refusal set is the same one run 1 recorded for
variant B ("3 REFUSED (330, 331, magazine), Prakashan 10 pages"): **330_cad_drawing_sheet 2 for 1,
331_pid_diagram 2 for 1, magazine-2col-pullquote-spanning 2 for 1, Prakashan 29/47 and not
refused.** Run 1 published no per-document scores for variant B, so this run's table is the only
one; it is not a second opinion on those numbers:

| document | HEAD | this run (variant B) |
|---|---:|---:|
| 330_cad_drawing_sheet | 43/47 | **REFUSED** 2 for 1 |
| 331_pid_diagram | 33/42 | **REFUSED** 2 for 1 |
| magazine-2col-pullquote-spanning | 33/42 | **REFUSED** 2 for 1 |
| Prakashan_Print_Fidelity_Handbook | 29/47 | 29/47 (not refused) |
| 20_numbered_list_separate_column_txtpos | 36/42 | 42/42 CLEAN |
| 322_mutual_fund_factsheet | 35/47 | 40/47 |
| 323_credit_card_statement | 36/47 | 40/47 |
| 311_fir_police_form | 42/47 | 44/47 |
| 69_two_col_legal_numbered_clauses | 31/42 | 35/42 |
| 80_gstin_pan_cin_ifsc_table | 35/42 | 37/42 |
| gst-invoice-horizontal-rules-only | 32/42 | 35/42 |
| 65_two_col_full_width_figure_caption | 34/42 | 35/42 |
| 66_two_col_footnotes_bottom | 35/42 | 36/42 |
| 400_comic_page_speech_bubbles | 35/42 | 33/42 |
| Account_Opening_Form_Fillable_filled | 24/47 | 22/47 |
| eq-matrix-05 | 31/42 | 29/42 |
| legal-lineno-table-04 | 39/47 | 38/47 |
| policy-2col-spanning-section-heading | 32/42 | 30/42 |

**Variant B is refuted on both runs**; the `!ctx.inHoist` gap-cap guard is load-bearing (run 1's
variant A, with it, refuses only Prakashan). No second attempt was recorded for this row: attempt 5
stands as run 1 recorded it.

## The defect, and the change

The prompt orders a beacon every 25 minutes. `BEACON_MAX_MIN` is 25. The no-beat grace that reaps
a claim was **15** - ten minutes shorter than the contract the run is told to obey. A run that
beacons exactly on its contract is therefore reapable before its first beacon, and the next fire
takes its slot. That is not a guard, it is a guarantee of a collision every time a run is slow to
its first beat.

    CLAIM_NO_BEAT_GRACE_MIN = 25      # was 15; == BEACON_MAX_MIN

A claim with no beat is now reaped at the age the beacon contract itself calls silence, and a run
that beats when told is never reaped. Nothing else in `claim()` changed: the 45-minute window, the
beacon read, `_own` and the release paths are untouched, and `min(limit, grace)` still gives the
classifier its 20 minutes.

Verified: `round.py --phase` still answers `fix`, `selfcheck.py` 219 of 219 parse clean.

## Not fixed here, and why

The other half is a run-level rule, not a tool: the 07:59:46 run wrote no beat to origin for 23
minutes. The prompt's beacon line is the only thing that asks for it, and `attempt.py`'s heartbeat
writes `fixer_last_beat` locally - only `round.py --heartbeat` pushes it to the beacon branch. A
run that never calls `--heartbeat` is invisible to the reaper by construction. The grace change
makes that safe for the 25 minutes the contract allows; it cannot make a run beat.
