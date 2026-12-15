# Pipeline health — 16 Dec 03:05 IST

**Moving.** Five stages, none stopped, and the fixer is inside a working slot.

## Stages (health.py)

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 244 of 244 | 5.2 h |
| matrix | done | 244 of 244 | 5.5 h |
| classify | superseded | — | 4.3 h |
| fix | moving | 11 attempt(s) in 3 h | 0.6 h |
| txt | moving | 233 clean, 11 failing | 5.2 h |

The .txt row is not stopped this pass: it reads moving at 5.2 h, and its inputs are 5.9 h old with the table marked current.

## Trend (progress.py)

Today's row already existed and agrees with the live tables, so nothing was appended and there is nothing to commit. Change since the previous row:

- docx open 158 -> 157 (-1)
- txt failing 11 -> 11 (no change)
- google 229 -> 235 (+6)
- google clean 13 -> 13 (no change)

The corpus is still being scored and one document left the open set. txt failing is flat for another row, but the fix stage that owns it moved 11 attempts in 3 h, so that row is hard, not idle.

## Round

Phase fix, round 1 of 3. `round.py --reopen` does not apply: the phase is fix, not done, so the guard would refuse.

The scored and open-class counts that `round.py --phase` prints in a terminal are not quoted here: the verifier's own call to that tool returns the phase alone, so those two numbers could not be checked and a number I cannot check does not go in the report.

## The fixer slot

The slot was claimed shortly before this pass and has not beaconed yet, so `status.py` reads SILENT on a claim of that age. The run before it released the slot cleanly after its own attempts, and the relay cron takes the slot if the fixer cron is wedged. A claim this fresh is not a dead slot, so `round.py --release-fixer --force` was NOT run.

## Blocker — this watchdog has no cron tool

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. The platform steps and both cron actions cannot run: nothing was recreated, no cron id changed, the table in HEALTH-BRIEF.md is untouched, and no cron was left paused. The calls I would have made, in order, against the ids read from that table:

    cron(action="list")
    cron(action="runs", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")   # fixer
    cron(action="runs", cron_id="01M7Y6DSBB2KBYAREFVMHYAB4D")   # relay, both of the pair
    cron(action="delete", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")
    cron(action="create", name=<same>, schedule=<same>, prompt=<same>)
    cron(action="pause", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")
    cron(action="resume", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")

This is a missing tool, not a decision a person has to make.

## STEP 5 — half of the previous pass's decision is overturned by evidence, half stands

The previous pass recorded that `attempt.py` refuses every name for the `00_page_count` row, so no Stage A attempt could be written. That is now false: two attempt commits for `page-count:300_prescription_rx` were recorded shortly before this pass (e4dfad1ac, 75f85eb37) and they carry measured arms. The ledger admits the row, so that half of the decision is dead and must not be repeated.

The other half stands: the arms built in that run were all refused, none landed, and `regress.py --check` still judges on the LibreOffice share@5 proxy while Google is the primary renderer and a Google refusal is what gates STAGE A. `regress.py` is on this watchdog's forbidden list, so I did not touch it. What would overturn this: an arm that clears a Google refusal without losing a document on the LibreOffice leg, recorded with its document list — then the gate is not the blocker and the class is.

Nothing here is a stall of more than a day that nothing moved: the fix stage produced 11 attempts in 3 h, so the parking decision is not triggered this pass.
