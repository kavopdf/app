**Nothing is stopped. Five stages read done, moving or waiting, the round is in its fix phase, and the fix slot is claimed and beating.**

## The five rows

| stage | state | evidence | age |
|:--|:--|:--|--:|
| measure-google | moving | 182 of 244 | 0.4 h |
| matrix | done | 244 of 244 | 2.4 h |
| classify | waiting | - | 0.2 h |
| fix | moving | 9 attempt(s) in 3 h | 0.3 h |
| txt | moving | 233 clean, 11 failing | 2.8 h |

`health.py --stalled` exits 0 with "nothing is stopped", so the reopen step does not apply and no slot needed freeing.

## The trend

Today's row existed and disagreed with the live tables, so `progress.py --amend` rewrote it from them and named what it used to say. Against the previous row: docx open 116 -> 116 **no change**, txt failing 18 -> 11 (-7), google 53 -> 75 (+22), google clean 0 -> 6 (+6). The docx column is flat for a second row with 9 attempt(s) in 3 h beside it, and that is recorded in BLOCKERS.md. It is not a stall: the .txt moved seven documents and the Google count moved twenty-two.

One number went backwards and is not a loss. The previous pass read measure-google higher than 182 of 244; this pass reads 182. The matrix row says only 0 of 244 results carry the engine in the tree, so the corpus is being rebuilt on the current engine and the cached count clears as it goes.

## The round

Phase is fix. The fixer runs until no class is open, and `round.py --phase` prints nothing else.

## The slot, which is the thing to watch

`status.py` reads SILENT: claim nine minutes old, last beacon nine minutes ago, doing "relay: rebuilding the corpus on the HEAD engine so the tree and the cache agree" for seventeen minutes, with nothing kept yet. That is the relay inside one long step it did not announce, not a dead run. The two fixer crons share one slot through `--claim-fixer` by design, so the next fixer run takes it if this one wedges. **No lever pulled**: force-releasing a nine-minute silence would put the silent-dead failure back.

## Crons

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. The platform step and the two cron actions did not run and are not claimed to have run. The calls I would have made, from HEALTH-BRIEF's table:

cron(action="list"), then cron(action="runs", cron_id=...) for the fixer and for the relay.

On this evidence I would have made neither: no stage is stopped, no run is older than an hour, and the slot is claimed and beating.

STEP 5 is not owed. Nothing older than a day has gone with nothing moved - measure-google, fix and txt all sit under 3 h, an attempt was recorded and measured today, and the .txt moved seven documents. It becomes owed if a further row shows docx open 116 with txt failing flat and no attempt of either kind, or if the round reaches no open classes while documents still fail.
