# 18_displacement - corpus census of table row pitch (agent A, 30 Nov)

Structural census over the 214-document corpus, run on a patched build; no Google probes were taken
by the agent, so every number here is read off the engine's own output plus `benchmarks/gverify/`.

| step | result |
|:--|:--|
| corpus | 214 PDFs, 213 scored |
| tables | **295 top-level tables**, 70 documents with no top-level table |
| Google store | 206 of 214 have a `benchmarks/gverify/*.json` record; **111 of 206 currently fail `18_displacement`** |
| patch reach | changes `w:trHeight` in **34 of 214** documents; text identical in 214 of 214; cell `w:line` shortened in 2 |

Border pairs across all 295 tables:

| (sz top, bottom, insideH) | pair, twips | tables |
|:--|--:|--:|
| 3,3,3 | 15 | **94** |
| 0,0,0 unruled | 0 | 80 |
| 4,4,4 | 20 | **69** |
| 0,6,0 | 15 | 21 |
| 8,8,8 | 40 | 6 |
| 6,6,3 | 30 | 4 |
| 2,2,2 | 10 | 4 |
| others | 7.5-85 | 17 |

`hRule`: 2338 rows `atLeast`, 37 rows `exact` - `exact` is 1.6% of rows and is untested by anything
in the repo.

The candidate condition: subtract the pair iff the pair is exactly 15 twips AND the declared height
is already a multiple of 15 (`d mod 15 == 0`), so the correction moves the row exactly one rung of
the renderer's ladder. Of the 32 documents the pair path touches, only **4** have every moved row on
rung (`301_lab_report_panel`, `303_discharge_summary`, `326_itr_computation`,
`381_incident_report_timeline`); the other 28 get -20, -10, -12 or -5.

**Status: not confirmed in Google.** The 30 Nov probes in `ROW-BORDER-PAIR-30NOV.md` put `324` (off
rung) at 44/47 before and 44/47 after - neutral, which neither confirms nor kills the condition.
