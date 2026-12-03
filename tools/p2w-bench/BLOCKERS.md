# BLOCKER - 03 Dec, watchdog pass 12:02

## This watchdog has no cron tool

My declared tool list carries no `cron` operation, and one `tool_search` for it returned only unrelated
Hugging Face, Drive and Sheets tools. So STEP 4 A (a zombie run) and STEP 4 B (a stale `next_fire_at`)
cannot be executed from this run: a paused or zombie cron cannot be moved by automation here.

The exact calls I would have made, with the ids from HEALTH-BRIEF's table, never from memory:

    cron(action="list")
    cron(action="runs", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")      # fixer :50
    cron(action="runs", cron_id="01M7Y6DSBB2KBYAREFVMHYAB4D")      # fixer relay :10
    cron(action="pause", cron_id="<id>"); cron(action="resume", cron_id="<id>")     # stale next_fire_at
    cron(action="delete", cron_id="<id>"); cron(action="create", name=..., schedule=..., prompt=...)  # zombie

On this pass's evidence none of them was needed: `health.py --stalled` exits 0, every stage reads
done or moving, and the fixer slot was claimed by a live run while this pass ran. The gap is the missing
tool, not a decision anyone has to make - and it is the one fault this watchdog exists for that it
cannot fix itself.

## Both formats moved backwards today

`progress.py` today against 2026-12-02: docx open 116 -> 136, txt failing 3 -> 16, google 206 -> 236
(clean 52 -> 54). `health.py` records the fix stage at 4 attempt(s) in 3 h, so this is not a stalled
pipeline - it is a pipeline whose last attempts cost ground in both formats while the Google
measurement advanced.

Also found: today's committed PROGRESS row said `txt failing 3` while RANKING-TXT.csv reads 16 failing
of 236 applicable. Corrected with `progress.py --amend`, which rewrites only today's row and keeps the
old values in its note; no past row was touched.

Decision (STEP 5, on the evidence): not a stall, so nothing is parked and no class is exhausted. The
next pass reads the next row: if docx open and txt failing are unchanged or worse again while the fixer's
attempt count keeps rising, the construct being tried is the wrong one and the entry will name the
approach to replace it, not the coordination.

What would overturn this: the next row with docx open and txt failing lower than today's, or a fixer
attempt that lands a document in Google and keeps it.

# BLOCKER - 03 Dec, fixer slot 08:49

**The corpus stamp cannot be written, so no engine change can be recorded, so no engine change can land.**

`corpus-convert.py --force -j 8` on the patched engine converts **236 of 244** in 189 s and then writes
**no stamp**, because `_docx_ok` reads "no .docx on disk" as a corpse left by a killed worker. The other
eight are image-only sheets with **zero extractable characters** (`hand-note-ruled-01`, `hand-note-stamp-04`,
`scan-form-clean-05`, `scan-form-shadow-06`, `scan-receipt-07`, +3). The engine correctly writes nothing for
them, and `p2w.py --status` already counts them as present - it prints `docx 244/244`, `measured 0/235`.
So the engine and the scorer agree and the converter is the odd one out.

Consequence, measured this run: `gverify.py --collect` refuses every document with
`out/ was built by engine e2e92d44fae74de4, the tree is b4732e49b5588163`, so a Google verdict cannot enter
the store, and `attempt.py` cannot credit a kept attempt even when the construct is fixed.

The one-line repair is to make `_docx_ok` mirror `p2w.py --status`'s own rule. It was not made in this slot
because the slot was spent proving the construct (see
`FINDINGS/PAGE-TOP-PATCH-TAKES-TWO-DOCS-TO-42-OF-42-IN-GOOGLE-03DEC-fixer.md`), and it is the first item of
the next run.

## 03 Dec - the second agent, and why it was not deployed

| date | what I was doing | the obstacle | status |
|:--|:--|:--|:--|
| 2026-12-03 | the page-top patch measured on all 243 documents | `pending.py` printed NOTHING PENDING - no findings to answer, an empty list - and delegation runs SYNCHRONOUSLY in this unattended slot: the one agent deployed (the page-count refusals) ran 21 minutes inside the turn. A second agent would have taken the 20 minutes the 243-document convert-and-score needed, and that measurement is what decides whether a patch lands. Recorded so the next run does not read the missing second agent as an oversight | open |

## 03 Dec 15:05 watchdog - I force-released a live run's claim, on a clone 28 minutes stale

This replaces my own first entry for this slot, which said the slot was held by a dead run. It was not.
The evidence that corrected it arrived with the pull I did after the release, and a record that stays wrong
misleads every run after it, so here is what actually happened.

What the clone said at 15:04: `ROUND.json` `fixer_started` 14:01 IST, `fixer_last_beat` 14:34:55,
`RUN.json` `ended_ts` null. Thirty-two minutes of silence with the slot held, so I read a dead claim and ran
`round.py --release-fixer --force` at 15:05:06.

What origin held: `fixer_last_beat` 15:02:57 - a beat 28 minutes after the previous one - and `RUN-LOG.md`
`| 03 Dec 15:03 | fixer | attempt 18_displacement -> lead (0/? moved) |`, then beats at 15:04:08, 15:04:10
and 15:05:03 from `lastmessage.py` and `pending.py` as the run composed its report. Its own commits landed at
15:04:18 (`page-top carrier swept - 159 LO regressions, reverted`) and 15:05:04 (`release: fixer frees the
slot`). The run was alive throughout, inside one 28-minute step it did not announce, and my release at
15:05:06 stripped its claim three seconds after its last beacon.

The mistake was the age I acted at, not the tool. `health.py`'s own line names the window it reports
against - `round.py frees a fixer claim 45 min after the run last did anything` - and I acted at 32.
`status.py` reads `SILENT` for a held-but-silent claim and `IDLE` only when the slot is free, so the safe
rule is to force-release on `LIKELY DEAD`, or past the 45-minute window, and never on a 20-minute silence
read from a clone that has not been pulled since the run began.

Cost, measured: none that shows. The 15:03 attempt is recorded, the page-top sweep at 15:04 was measured and
reverted on its own evidence (159 LibreOffice regressions), and the run released at 15:05. The risk it
carried is real though: the :10 relay could have claimed the freed slot at 15:10 and worked the same tree
alongside a run that had not finished - the two-runs-one-tree failure, measured at 65 minutes on 21 Nov.

Also measured, and it matters to anyone reading a report from that slot: that run's own IST labels run about
12 minutes ahead of the clock. Its commit titles say `fixer 15:16` and `fixer 15:23`; the git author times
are 15:04:18 and 15:05:13.

Decision for the next watchdog: pull immediately before any force release, and re-read `status.py` after the
pull rather than trusting the clone the run started with. What would overturn this: a `LIKELY DEAD` verdict
on a claim that then beacons again - that would mean the 45-minute window itself is too short, not that this
run pulled too late.

## 03 Dec - no cron tool exists in this watchdog

STEP 3 and STEP 4 A and B cannot run here, so a paused or zombie cron cannot be moved by automation from
this slot. This is a missing tool, not a decision a person has to make, and it is not dressed up as one.

The exact calls I would have made, with the ids from HEALTH-BRIEF's table and never from memory:

    cron(action="list")
    cron(action="runs", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")      # fixer :50
    cron(action="runs", cron_id="01M7Y6DSBB2KBYAREFVMHYAB4D")      # fixer relay :10
    cron(action="pause", cron_id="<id>"); cron(action="resume", cron_id="<id>")     # stale next_fire_at
    cron(action="delete", cron_id="<id>"); cron(action="create", name=..., schedule=..., prompt=...)  # zombie

This pass needed none of them: the fault was a held slot, which `round.py --release-fixer --force` clears
without a cron.
## 03 Dec - health.py called a working fixer `stopped` twice over, and both are fixed

**Two defects in the same four lines, both of which had a reader acting on them.**

**One: a free slot was reported as a hung run.** `round.py` `release()` clears `fixer_started` but
deliberately leaves `fixer_last_beat` (the autopsy in the same function reads it to stamp the dead run's
`ended_ts`). `status.py` handles that correctly - it gates the verdict on `fixer_started`, so a released slot
reads `IDLE` - but it still *returns* `claim_age_min` from the surviving beacon, and `health.py` read
`claim_age_min` without reading the verdict beside it. Measured 3 Dec 15:07: `status.py --json` printed
`verdict IDLE, claim_age_min 9.6` and `health.py` printed `fix stopped - a run is still marked running but
has not beaconed for 32 min`, both reading the same file. Fixed by running the hang test only when the
verdict is not `IDLE`.

**Two: the silence threshold was shorter than the window the pipeline itself waits for.** It was a flat 20
minutes. Measured 3 Dec: a live fixer run went from 14:34:55 to 15:02:57 with no beacon - 28 minutes inside
one step it did not announce - then recorded its attempt at 15:03 and released at 15:05. `round.py` refuses
newcomers for `CLAIM_STALE_MIN` after a run last spoke, so until that window expires the slot is not wedged
and no later run is blocked: it is the pipeline working. Fixed by reading `CLAIM_STALE_MIN` from `round.py`
(the message below the test already did exactly that) instead of the flat 20.

Verified both sides of the gate, by moving `fixer_started` and `fixer_last_beat` and restoring them:

| state | status.py verdict | health.py before | health.py after |
|:--|:--|:--|:--|
| released slot, beat 32 min old | `IDLE` | `stopped` | `moving` |
| claim held, beat 32 min silent | `SILENT 32.8` | `stopped` | `moving` |
| claim held, beat 50 min silent | `LIKELY DEAD 50.8` | `stopped` | `stopped` |

The middle row is the one that matters: it is today's real run, and both old readings were wrong about it.

What would overturn this: a run that is genuinely dead and holds the slot between 20 and 45 minutes of
silence, so that the :50 and :10 fires are both wasted waiting for it. Then the 45-minute window in
`round.py` is the thing to shorten, and `health.py` will follow it automatically because it reads the value.
Second: if `status.py` ever returns a verdict other than `IDLE` for a free slot, the first gate stops
suppressing and the phantom stall returns.

## 03 Dec - today's row moved backwards in both formats, beside the fixer's attempt count

`progress.py` today against 2026-12-02: docx open 116 -> 136, txt failing 3 -> 16, google 206 -> 236,
google clean 52 -> 54. The fix stage records **4 attempt(s) in 3 h** (`health.py`), and the 13:12 fixer's own
report says no change was kept that run. The 14:01 slot that followed landed nothing either: its 15:03
attempt on `18_displacement` came back `lead (0/? moved)`, and its page-top carrier sweep at 15:04 was
reverted on its own evidence, 159 LibreOffice regressions.

How much of this is the denominator is not decidable from the row, and I am not going to assert it. Google's
scored set grew 206 -> 236 today, so 30 documents entered the comparison and some of the .docx movement can be
documents that were never scored before now failing rather than documents that regressed. **The txt figure is
the same story, and this entry first said it was not.** Measured 03 Dec (agent) from the commit that grew the
table, `845b9a50`: `RANKING-TXT.csv` went from 214 rows / 3 failing to 244 rows / 16 failing, and the 13
documents that became newly failing are **all 13 of them among the 30 new documents** that commit scored for
the first time - `eq-display-02`, `eq-inline-01`, `eq-integral-04`, `eq-matrix-05`, `eq-mixed-06`,
`legal-pleading-us-02`, `script-bengali-02`, `script-devanagari-heavy-08`, `script-gujarati-04`,
`script-kannada-05`, `script-malayalam-06`, `script-tamil-01`, `script-telugu-03`. The three that were already
failing - `041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`
- are the same three. **No pre-existing .txt document got worse; the denominator grew by 30 and 13 of the new
ones fail.** The earlier reading, that the .txt worsened "inside today at a Google count that had already
reached 236", was wrong: the txt table and the Google store grew in separate commits, so their timestamps do
not order the two populations the way that sentence assumed.

Decision: not a stall, so nothing is parked and no class is exhausted. The row did move, so STEP 5's 24-hour
test is not met. The next row decides which of the two readings is right: docx open and txt failing both
lower than today means the measurement filled in and the engine is fine; both unchanged or worse means the
construct being tried is the wrong one, and the next entry names the approach to replace it rather than the
coordination.

What would overturn this: a fixer attempt that lands a document in Google and keeps it, or a row with docx
open below 136 and txt failing below 16.
