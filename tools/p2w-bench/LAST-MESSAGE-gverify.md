**gverify — the Google renderer pass**

Stage: **measure-google**. 183 of 214 corpus documents now carry a Google result — 175 scored, 8 refused on page count. `--plan` prints `0 to go`, so the Google backlog on this engine is closed.

This run measured every document the plan listed and closed the gap; each result carries the current engine and check stamps, so none of them is stale.

**Google alone, 183 measured**

- 48 pass every check offered
- 127 fail at least one

Top five failing checks, by documents failing:

| check | docs |
|---|---:|
| `18\_displacement` | 87 |
| `04\_chars\_missing` | 46 |
| `59\_shape\_anchor` | 40 |
| `60\_text\_column\_right\_edge` | 39 |
| `13\_text\_colours` | 26 |

**Both renderers, 206 documents**

| renderer | pass every check offered |
|---|---:|
| LibreOffice | 88 of 206 |
| Google Docs | 52 of 206 |

LibreOffice sits on the engine in the tree for 206 of 206 pairs, Google for 175 of 206. `--lo-stale` found 0 stale, so the LibreOffice half needed nothing this run.

STEP 4 is not due — the stage is still measure-google. `--matrix` already shows where the two disagree: `32\_stroke\_lines` is LibreOffice 0, Google 4, the floating-drawing construct already written up in FINDINGS.

Engine code untouched. 206 pairs committed with the Google results.
