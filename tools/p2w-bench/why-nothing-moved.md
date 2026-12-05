The queue's first item was to land a patch that was already written and measured on a 30-document
slice. Applied to HEAD and converted over all 244, that patch regresses 10 documents. The slice hid
them because the ten are exactly the pages whose header or footer is a full-width line: the reorder
classifies a line by its start x, so "Page 1" on 61_two_col_abstract_spanning and
"VOL. 41, NO. 2, PP. 118-131, 2026" on journal-2col-with-footnotes get pulled out of the header and
into the right column, and the row they belonged to comes apart.

The guarded version fixes that - the page's two extreme baselines stay on the left - and takes the
count from 10 to 8. It does not take it to 0. What is left is three named shapes with a number each:
a three-column page (63 is right=24 left=21, 17 is right=20 left=22, and journal-2col is 14/60, so
the count ratio does not separate them), a pleading whose left margin is line numbers (page 2,
gutter=73, gutter-minX=25 pt against 224 pt on journal), and the t08 population drops that follow
from a reorder separating a label from the value it was drawn against.

Nothing was kept because the gate is the gate. What the run produced instead is the measurement the
patch was missing, and the exact guard each remaining regression needs.
