Watchdog, 10 Dec 2026, 12:02 IST. The pipeline is moving. Nothing is stopped, the fixer holds its slot
with a fresh beacon, and the engine moved twice since midnight. One column did not move, and the
decision that owes on it is made below.

## The five stages

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 244 of 244 | 1.3 h |
| matrix | done | 244 of 244 | 1.1 h |
| classify | superseded | | 0.3 h |
| fix | moving | 1 attempt in 3 h | 0.4 h |
| txt | moving | 233 clean, 11 failing | 4.1 h |

## The trend

Today's row against yesterday's: docx open 96 to 154, txt failing 11 to 11, google measured 123 to 184,
google clean 10 to 10. The .txt column is unchanged from the previous row with the fixer's attempt
count beside it - 11 failing, 1 attempt in 3 h.

## What I did

progress.py refused to append, because a row for today already existed, and it printed the
disagreement: the committed row said docx open 96 and google 123 against the live 154 and 184. I ran
progress.py --amend, which rewrote today's row from the live tables and named what it used to say. No
past row was touched.

I bisected the 58-document move on the docx proxy, because a jump that size is either the engine or
the table. Read at four revisions, RANKING.csv holds 96 rows above the share5 line at dff80fb5f and at
e46dc8b21^, and 154 at e46dc8b21 and 154 now. Every one of those documents moved at the page-count
commit, and that commit justified them into DEBT-JUSTIFIED.json with the reason that the level is
frozen so the ratchet describes the page that exists. That is the debt route working as documented,
and it is still a trade: google clean did not move with it, 10 to 10. That is the number to watch,
because LibreOffice is the proxy and Google is the renderer the users open.

One thing I broke and put back: to read the numbers the checker compares against I ran report.py
--for health, and report.py ignores --for when it chooses where to write, so it replaced the fixer's
committed LAST-MESSAGE.md - the text the user reads - with a health report. I restored both artefacts
from the commit and the tree is clean; the defect is written up in BLOCKERS.md, because lastmessage.py
calls report.py itself, so validating a watchdog report can do the same thing unasked.

The two actions I could take were read and neither applied. The phase is fix, not done, so
round.py --reopen has nothing to refuse. The slot is held by a run that is beaconing, so
--release-fixer --force would have killed live work, and the brief says a wedged fixer is survivable
anyway because the relay takes the slot.

## The decision this pass owed

The .txt column has been 11 failing on five consecutive rows, and it was re-scored twice today, "0
changed" both times. Five of the eleven are the script-* documents, four of them failing the same pair,
t01\_word\_accuracy and t07\_symbol\_counts. The mechanism is already named in a finding: a zero-advance
mark placed ahead of its successor, and the break lands downstream of toLines, in whatever splits a
Para's line, because the second fragment's indent tracks the mark rather than the pen. One candidate
was built, measured and refuted, and the finding names the next step as a cheap one - dump
PdfToWord.Result for script-tamil-01 and read whether the two fragments are one Para with two lineY
entries or two Paras.

So the class is winnable with what the engine emits, and it is not parked. classpick.py --exhaust was
not run: writing off the one construct that would move five documents, in order to stop looking, is
what parking means. What stalled is the ranking, not the wall - classpick ranks by Google cost and
rotates, and a five-document .txt-only class has not come to the front while a 58-document Google row
was open.

What would overturn it: that probe run and measured with nothing moved; or a measurement showing the
six non-script failures share one construct, in which case the eleven are not one class and the
ranking is right to leave them. The evidence and the reasoning are in BLOCKERS.md.

## No cron tool

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation - a missing
tool, not a decision for a person. The calls it would have made, ids from the brief's table: cron list;
cron runs on the fixer, on the relay and on gverify; and for a zombie a delete then a create with the
same name, schedule and prompt, updating the brief's table because the id changes. Nothing here
suggests either fixer cron has stopped: the classifier claimed the slot at 06:15 and released it, and
a fixer claimed it at 06:26 and is beaconing.
