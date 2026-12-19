# gverify — classify stage

**Stage: classify.** 244 documents, 244 measured through Google (241 scored, 3 refused), 228 failing at least one check. The capability table is regenerated, committed and pushed; this cron stops here.

## What this run did

The LibreOffice half read 11 of 244 on the tree engine when the run started. `--lo-stale` cleared that backlog: 233 stale results re-measured, 0 left. Both halves now read 241 of 241 pairs on engine 76ea28c21e01ef34, so every row of the table is a real pair rather than a comparison across engines.

| renderer | pass every check (of 241) |
|---|---:|
| LibreOffice | 62 |
| Google Docs | 13 |

## Failures by check, Google side

| check | docs |
|---|---:|
| 18\_displacement | 214 |
| 59\_shape\_anchor | 76 |
| 23\_line\_pitch | 61 |
| 04\_chars\_missing | 58 |
| 60\_text\_column\_right\_edge | 51 |
| 17\_matched\_runs | 49 |
| 45\_char\_accuracy | 42 |
| 13\_text\_colours | 41 |
| 47\_margins | 39 |
| 44\_header\_footer | 28 |

## Refused is not a pass

Google refuses 3 documents on page count: 041122-Account_Opening_Form (renders 11, source 9), Account_Opening_Form_Fillable_filled (renders 11, source 9), Prakashan_Print_Fidelity_Handbook (renders 11, source 10). LibreOffice refuses 0.

## Next

classify — 228 failing documents, the table is older than the results. Handing over to the classifier cron.
