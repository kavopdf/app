import re, sys
src = open('tools/p2w-bench/REPORT.md').read()
i = src.find("*(not written. This run did not put its reasoning in")
j = src.find("## The txt", i)
assert i > 0 and j > i, (i, j)
diag = """**Two arms of one hypothesis, both measured in Google, both refuted.**

`18_displacement` is worth 52.9 clean documents. Pending item 2,
`18-WHOLE-ROW-CHARGE-0CXE2G04878RY9AA-05DEC-agent.md`, shipped a diff for the 27 Nov whole-row charge
and no after-state in any renderer. This run built it and scored 15 documents in Google with
`probe-docx.sh`.

| arm | what changed | result in Google |
|:--|:--|:--|
| A | the finding's diff: the row deficit paid as a trailing empty paragraph | 74_balance_sheet_indented_subitems **41/42 -> 42/42 PASS**; 362_price_list_dense **42/42 -> 41/42 FAIL 18**; 13 unchanged |
| B | no new paragraph; skip the rule where the page placed the cell (`&& !cellPlaced`) | 74 **PASS**, 362 **FAIL 18**, bus-timetable and price-list still FAIL |

One document gained, one lost, in each arm: net zero clean and a Google regression, so no engine
change was committed and the tree is clean.

What it settles: the whole-row charge is **load-bearing**. The finding's premise (it fires even when
the page placed the cell) is true, and relaxing it there is exactly what breaks
`362_price_list_dense`. The 892 fired cells are not the defect population. The discriminating pair is
74 (`n_out` 15) against 362 (`n_out` 0); a candidate must hold both.

Arm B existed to remove arm A's confound (a new paragraph in every cell) and reproduced arm A's
result without it, so the mechanism is now localised to one boolean, `cellPlaced`. Next attempt: gate
the charge on the finding's own per-cell `err` over the 1.5 pt floor instead of a global boolean -
four probes, four minutes, acceptance test **74 PASS and 362 PASS in one run**.

The cost that shaped the run: the first sub-agent ran **inline for 27 minutes** and returned a
partial with no after-numbers (40 of 243 documents scored). That is the recorded obstacle -
delegation is synchronous in an unattended slot - and it is why the second agent was registered and
not deployed. One agent of two; the number is 27 minutes.

"""
open('/scratch/work/report.md', 'w').write(src[:i] + diag + src[j:])
print("merged")
