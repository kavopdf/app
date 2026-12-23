Nothing moved a document this run, and here is the diagnosis rather than a table.

The frozen queue is not 5 pieces of pending engineering. Two of them are provably not fixable by
engine work: `defect-group-big:ledger` and `defect-group:audit` are infrastructure groups that own no
Google check, so no document can go clean from them however many attempts they get. A third,
`defect-group-big:encoding`, was audited this run and holds no live defect at all - its "leverage 4"
came from `RANKING-TXT.csv`, a file whose own README says it is stale, and the one live solo-t12
document is charged for writing the letter the page actually draws.

The two rows I could move, I did. `defect-group:image` landed a real pipeline fix (zip-clock
determinism) that moved no document because the group owns no check - it is recorded as a lead, not a
fix, because the ledger is right that nothing became usable. `defect-group-big:column` produced the
one genuine document improvement available this run - .txt clean 240 -> 241, zero characters lost,
zero invented - and it was REFUSED by the docx gate: the same line-merge that fixes the .txt triples
`w:drawing` on `eq-mixed-06` from 12 to 36. Landing it needs a Google re-measure of the 22 documents
it moves, and Google is primary, so I would not certify it blind.

So the honest answer to "why did nothing move" is: the queue's own composition. Four of the five
undecided rows cannot produce a clean document, and the one that can needs a renderer I cannot
measure from here in the time left.
