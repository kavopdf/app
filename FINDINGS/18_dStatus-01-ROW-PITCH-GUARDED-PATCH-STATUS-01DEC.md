# Agent 18_dStatus-01 - status of the guarded 30NOV row-pitch patch

Deployed 01 Dec 00:30 UTC (06:00 IST) by the 05:29 IST fixer run. Explore angle. **Landed.**

Question: determine the exact status of `PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch` at HEAD - was it
landed, why was it reverted, does that reason still hold, and how many solo-`18_displacement` documents
does it make clean?

The full measurement is in
`FINDINGS/18D-ROW-PITCH-NO-DECLARATION-SATISFIES-BOTH-RENDERERS-01DEC.md`. This file exists so the next
run can find that work by the agent's id.

Headline: never landed (`git log --all -S"tableFollows" -- app/` is empty; `grep tableFollows` on HEAD's
DocxWriter returns 0). The revert reason on record was a stamp mismatch, which reads like bookkeeping.
Re-measured with the gate's own scorer it makes **5 of the 6** solo-18 documents worse in LibreOffice and
none better, so the gate would refuse it. Verdict: do not apply.
