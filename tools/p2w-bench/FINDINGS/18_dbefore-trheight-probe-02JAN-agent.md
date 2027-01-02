# 02 Jan — synthetic Google probes: `w:before` is honoured 1:1, and `w:trHeight` binds at `round(d/15)*15`

Sub-agent `18_dbefore-trheight-probe`, 02 Jan 2027. Read-only on the engine; two raw-OOXML probe
documents rendered through Google Drive (upload -> convert -> export PDF -> PyMuPDF baselines).
Written up by the fixer from the agent's returned summary (the agent's own sandbox file did not
come back).

## PROBE A — `w:before` on consecutive paragraphs

A4, margins 1440 tw, 8.5 pt DejaVuSerif runs, `w:line="240" w:lineRule="auto"`, `w:before` swept
10, 20, 35, 60, 79, 110, 155, 300 tw (plus 1, 2, 3, 5, 8, 15, 20, 25 tw).

| `w:before` tw | expected pt | laid pt |
|---:|---:|---:|
| 10 | 0.5 | 0.5 |
| 20 | 1.0 | 1.0 |
| 35 | 1.75 | 1.75 |
| 60 | 3.0 | 3.0 |
| 79 | 3.95 | 3.95 |
| 110 | 5.5 | 5.5 |
| 155 | 7.75 | 7.75 |
| 300 | 15.0 | 15.0 |

**Verdict: honoured exactly 1:1 at every value, no floor, no rounding, no 15-tw quantisation.**
So the 35-tw `w:before` that the 365_recipe_card render appears not to apply (sub-agent
`18_d365-render-01`) is NOT a spacing floor — it has another cause and is still open.

## PROBE B — does `w:trHeight hRule="atLeast"` bind when the cell content is smaller?

One-column table, 8.5 pt DejaVuSans cell paragraph (`w:before=79 w:line=201 exact`), so the cell
content is 14.2803 pt laid. `w:trHeight` swept 290, 300, 350, 400, 500, 600 tw (plus a ladder
310, 320, 330, 340, 360, 420, 450, 480, 520, 300).

| trHeight tw | declared pt | laid pitch pt | content pt | binds |
|---:|---:|---:|---:|---|
| 290 | 14.5 | 14.2803 | 14.2803 | **no** |
| 300 | 15.0 | 15.0001 | 14.2803 | yes |
| 350 | 17.5 | 17.25 | 14.2803 | yes |
| 400 | 20.0 | 20.25 | 14.2803 | yes |
| 500 | 25.0 | 24.75 | 14.2803 | yes |
| 600 | 30.0 | 30.0 | 14.2803 | yes |

**Verdict: laid row height = max(round(d/15)*15, cell content) tw.** The ladder confirms it on 15
rows to < 0.001 pt. `w:trHeight` is a FLOOR, and the bucket is the NEAREST 15 tw — not one bucket
above the declaration.

## What this does to the engine's law

`DocxWriter.laidTw()` carried `(round(d/15) + 1) * 15`. That +1 bucket is not a Google charge: it
is the table's own horizontal rule. The four tables the +1 law was read off (320, 303, 341) all
carry `insideH single sz=3` = 2 x 0.375 pt = 0.75 pt = 15 tw a row, and `round(d/15)*15 + 15`
reproduces every one of that finding's numbers (280 -> 285+15 = 300 = 15.00; 290 -> 300 = 15.00;
300 -> 300+15 = 315 = 15.75). A borderless table pays 0.

The stored Google verdict of a real borderless table agrees: `41_coloured_headings_white_bg`
declares 350 tw against an 18.0 pt pitch and its dy falls 0.70 pt a row — round(350/15)*15 = 345
= 17.25 (-0.75 a row), not 360 (flat).

Attempt 130 built that correction and it was REFUTED on the class (see
`02JAN-ATT130-LAIDTW-IS-BORDER-AWARE-REFUTED-ON-THE-CLASS-02JAN-fixer.md`).
