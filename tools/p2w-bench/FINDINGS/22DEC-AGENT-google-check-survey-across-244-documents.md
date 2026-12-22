# Agent: Google check survey across 244 documents (22 Dec, fixer slot 12:24)

Deployed by the relay as the second Explore agent. Read-only over `benchmarks/gverify/*.json`,
`benchmarks/gverify-lo/*.json`, `RANKING.csv` and `DEFECT-CLASSES-GOOGLE.md`; every count printed
from the committed JSON, none remembered.

**The finding that matters for the queue:** `18_displacement` fails **217 of 244** documents, and it
is the only check that is ever a sole failure — **47 documents fail exactly one check and that check
is `18_displacement`**. Those are the cheapest wins in the corpus: one class fix finishes each
outright. The report's own Clean-count table shows the same shape from the other side (47 at "1 check
from clean", 49 at 2, 127 at 3 or more).

**Two corrections to the brief's premises, both verified:**
* The per-document check count is not 42 for every document. Printed totals: 42 checks on 155
  documents, 47 on 79, 44 on 2, 41 on 8. The universe of check ids is **47**, of which **38 ever
  fail**; 42 is the modal per-document count, not the number of checks that exist.
* 9 rows carry a verdict from an older, smaller set, so "of 244" is not the same denominator for
  every document.

Ranked by (documents a one-change fix could flip to clean) / (risk to a currently-clean document),
`18_displacement` is first by a wide margin — which is why the rotation names it.
