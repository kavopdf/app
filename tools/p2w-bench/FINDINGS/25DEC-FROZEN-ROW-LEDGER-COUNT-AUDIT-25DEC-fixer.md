# Count-integrity audit — 15 still-open frozen snapshot rows
tools/p2w-bench/ATTEMPTS.json @ HEAD of kavopdf/app (read-only audit, no edits)

| # | row (frozen id) | ledger `attempts` | len(history) | skip.attempts_for() | limit_for() | state | consistent? |
|---|---|---|---|---|---|---|---|
| 1 | defect-group-big:annotation | 1 | 1 | 1 | 10 | open | yes |
| 2 | defect-group-big:chars-missing | 1 | 1 | 1 | 10 | open | yes |
| 3 | defect-group-big:column | 2 | 2 | 2 | 10 | open | yes |
| 4 | defect-group-big:encoding | 1 | 1 | 1 | 10 | **absent (status:"OPEN")** | NO — state missing |
| 5 | defect-group-big:field | 2 | **0** | 2 | 10 | open | NO — attempts 2 vs 0 history |
| 6 | defect-group-big:font | 1 | 1 | 1 | 10 | open | yes |
| 7 | defect-group-big:gate | **8** | **10** | 8 | 10 | open | NO — attempts 8 vs 10 history (history = limit) |
| 8 | defect-group-big:table | 3 | 3 | 3 | 10 | open | yes |
| 9 | defect-group:audit | 3 | 3 | 3 | 6 | open | yes |
| 10 | defect-group:colour | 3 | 3 | 3 | 6 | open | yes |
| 11 | defect-group-big:header-footer (frozen as defect-group:header-footer) | 3 | 3 | **4** | 10 | open | NO — sibling sum 4 != own field 3 |
| 12 | defect-group:image | 2 | 2 | 2 | 6 | open | yes |
| 13 | defect-group-big:margin (frozen as defect-group:margin) | 1 | 1 | **2** | 10 | open | NO — sibling sum 2 != own field 1 |
| 14 | defect-group-big:stamp (frozen as defect-group:stamp) | 1 | 1 | 1 | 10 | open | yes |
| 15 | defect-group:txt-structure | 4 | 4 | 4 | 6 | open | yes |

All 15 are below limit_for() on attempts_for() (max 8/10), so none is at limit by the
field the pipeline actually reads. Only defect-group-big:gate is at its limit by history
(10 entries of 10) and it is still `open` and still listed as open by snapshot.py.
