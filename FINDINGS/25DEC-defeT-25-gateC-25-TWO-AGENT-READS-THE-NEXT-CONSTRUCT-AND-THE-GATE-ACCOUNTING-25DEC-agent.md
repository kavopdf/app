# defeT-25 and gateC-25: two read-only sub-agent reads, 25 Dec

Fixer slot 21:0x IST, Stage B. Two agents deployed, both returned inside the run, neither edited a
file. Each answered one named question.

## defeT-25 - what construct comes next on `defect-group-big:table` after attempt 4

Attempt 4 (this run, `FINDINGS/25DEC-THE-BELOW-BUCKET-IS-REAL-AND-CLEARS-NOTHING-25DEC-fixer.md`)
proved the 12.75 pt bucket is real: a 247 tw declaration lays 255 tw, the staircase holds.

`defeT-25` named **the `w:sz` rule-width probe** as the next construct: keep the strokes, change
their weight (`w:tblBorders` sz 1 / sz 6 against 341's sz 3, `w:trHeight` untouched at 260), one
Google render each, read the laid per-row pitch back. It also found the contradiction that makes the
probe a discriminator: `DocxWriter.java:9510` asserts "trHeight=260 -> 13.0 pt either way", which
`laidTw(260) = 270` contradicts. Caveat it recorded: `szOf()` clamps to `TABLE_RULE_SZ_MIN = 2`, so
sz 1 is not emittable without touching the clamp.

**Refuted, do not repeat** (its own list, each with its number): the declaration family (attempt 4:
0 gained, 3 lost; 23 Dec dither: 262 on every row, 28 -> 28, one check lost); `w:hRule="exact"`
(19 Dec arm C: 12 pages unchanged, LO clips); `tblBorders -> nil` (01 Dec probe C: span 298.25,
med -7.72, `59_shape_anchor` 302 -> 50).

**Addendum measured after the agent returned** - attempt 4's own numbers say the residual on 341 is
NOT row pitch: the greedy alternation keeps the running laid sum within 0.25 pt (tolerance 2.17 pt)
and `med_dy` only fell 20.8 -> 17.3 with `n_out` rising 274 -> 303. So the row-height family is
closed on measurement, and the next attempt should measure the table's TOP edge and cell placement.

## gateC-25 - which of the 13 open frozen rows can close by proof

**None can.** `skip.py` has two exits only: the kind's attempt limit, or a zero-limit kind.
OWNERSHIP 4q gives no third (`--skip "<id>" "why"` would mechanically drop the row, but 4q does not
authorise it).

| frozen row | attempts/limit | state |
|---|---:|---|
| defect-group-big:annotation | 1/10 | open |
| defect-group-big:chars-missing | 2/10 | open |
| defect-group-big:column | 2/10 | open |
| defect-group-big:encoding | 1/10 | open (no `state` field) |
| **defect-group-big:field** | **2/10** | **open, 0 history** |
| defect-group-big:font | 1/10 | open |
| defect-group-big:table | 4/10 | open (attempt 4 added this run) |
| defect-group:audit | 3/6 | open |
| defect-group:colour | 3/6 | open |
| defect-group-big:header-footer | 8/10 | open |
| defect-group:image | 2/6 | open |
| defect-group-big:margin | 3/10 | open |
| defect-group-big:stamp | 1/10 | open |

One row can never land: `defect-group-big:field`, whose own 24 Dec finding reads "Verdict: NOT
LANDABLE. The group owns no Google check; no document can go clean from it"
(`FINDINGS/24DEC-AGENT-FIELD-GROUP-OWNS-NO-GOOGLE-CHECK-24DEC-agent.md:21`). Its 8 remaining
attempts must be spent honestly; the first measurement its finding names is whether
`TXT-P3-JUSTIFIED` clears `23_line_pitch` on `journal-2col-with-footnotes`.
