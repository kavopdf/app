# The pitch's own box in `w:line` — measured, and REFUSED on the LibreOffice leg

**11 Dec 2026, fixer/relay slot 19:13.** Engine at HEAD `318146e030145fdf`, corpus warm and converted
on that engine. Every number below is `tools/p2w-bench/measure1.py` on the LO leg (`share5`), against
the value `benchmarks/RANKING.csv` carries for the same engine.

## Why this arm, and what it is

`HAIRLINE_EM` writes every flow line as

    <w:spacing w:before="pitch − 0.069·size" w:line="0.069·size" w:lineRule="exact"/>

LibreOffice implements `exact`, so it advances `before + line` = the pitch. Google Docs does not, so
it lays **its own** line box and charges `before` on top: measured 09 Dec on `313_power_of_attorney`,
a 15.00 pt pitch advances **26.35 pt** in Google — 11.35 pt a line, 434 pt over a page.

Three arms on 11 Dec moved the whole pitch between `before` and `line` and all three moved the
LibreOffice corpus (24, 38, 50 documents worse). This arm is the **fourth and last** member of that
family: leave `lineRule="exact"` alone and put the **pitch's own full box** in `w:line`, with
`before = pitch − box`. For a reader that honours `exact` nothing changes (the advance is still
`before + line`); for Google the charge becomes `before + its own box` instead of
`before + its own box` on top of a pitch that was already whole — i.e. the over-charge falls from
about 1.13 em a line to about 0.05 em.

Built as `-Dp2w.pitchbox=<em>` (`flowLinePt(pitch, size, prev, em)`), and it takes the box only when
the page's own pitch can hold it (`need >= 0`), so a continuation fragment on the same baseline keeps
the hairline — the floor case that wrecked the document-wide `auto` arm.

The patch is kept at `PATCHES/PITCHBOX-W-LINE-CARRIES-THE-PITCH-BOX-11DEC-refused.patch`. **It is not
in the engine.** `measure1.py` gained `P2W_JAVA_OPTS` so the arm can be reproduced in one command:

    P2W_JAVA_OPTS="-Dp2w.pitchbox=1.15" python3 tools/p2w-bench/measure1.py 363_warranty_card

## What it measured

The construct is in the bytes: `370_offer_letter`, second flow paragraph,

    HEAD   <w:spacing w:before="287" w:line="10"  w:lineRule="exact"/>   advance 297 tw
    ARM    <w:spacing w:before="157" w:line="173" w:lineRule="exact"/>   advance 330 tw

| document | RANKING.csv (HEAD) | arm 1.15 | arm 1.00 | arm 0.80 |
|:--|--:|--:|--:|--:|
| `52_one_cm_margin_wide_body` | 0.00 | **0.00** | — | — |
| `price-list-right-aligned-amounts` | 2.08 | **2.08** | — | — |
| `360_restaurant_menu` | 34.45 | **34.45** | — | — |
| `payslip-label-left-amount-right` | 12.82 | **12.82** | — | — |
| `370_offer_letter` | 8.58 | 8.60 | — | — |
| `bus-timetable-station-left-times-right` | 8.55 | 8.85 | 8.85 | 8.66 |
| `300_prescription_rx` | 4.76 | 5.62 | 6.57 | 6.57 |
| `363_warranty_card` | 7.63 | **17.57** | 16.31 | 14.43 |

**Three of eight documents are worse, one of them by +9.94, and no em value in the sweep recovers
them.** The gate's rule is no document gets worse, so the arm is REFUSED and the engine is back at
`318146e030145fdf` byte for byte.

## Why it cannot work, which is the useful part

`probe-exact-line.py` measured the law of an exact box in LibreOffice: `pitch = before + line` **and**
`first baseline = before + 0.8·line`, at every height, with no clamp. Two equations, one pair of
unknowns. Keeping the pitch means `before + line` is fixed; the only pair that also keeps the first
baseline is `line` = the hairline the engine already writes. Every larger box lifts the line by
`0.2·(box − hairline)` — 2.7 pt at 12 pt — and the writer's absolute position model cannot give that
back on every page: that is the +9.94 on `363_warranty_card`, and it is the same 0.2 em that the
11 Dec arms 2 and 3 lost to.

So the line-box family is now closed from both ends:

* moving the pitch **between** `before` and `line` (11 Dec, three arms): 24, 38 and 50 worse;
* moving the pitch **into a full box in** `line` (this arm, four em values): 3 of 8 worse, worst +9.94;
* and the arithmetic above says no fifth member exists.

## What that leaves for the class, and where to look next

The page-count class must be paid by **row height** or by the **number of lines**, not by the line
box. `pending.py` already carries the measurement that says the same thing from the other side:
`370_offer_letter`'s **table is laid 1.37x taller** in Google, and the writer never writes `w:tcMar`
at all (measured this run by reading the writer: `w:tblCellMar` is zeroed, `w:tcMar` appears zero
times). A per-row Google cost is the shape that matches "1 page becomes 2" on the table documents,
and it is the one part of the page the line-box arms never touched.
