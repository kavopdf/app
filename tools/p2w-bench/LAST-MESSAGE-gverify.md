**gverify — Google side of the corpus**

Stage: `measure-google`. 179 of 244 documents carry a Google result — 171 scored, 8 refused on page count. The tool's next action is to measure 20 more through Google.

Of the scored documents, 54 pass every check offered and 117 fail at least one.

Top failing checks, by documents failing:

| check | docs |
|---|---:|
| `18\_displacement` | 81 |
| `59\_shape\_anchor` | 46 |
| `04\_chars\_missing` | 43 |
| `13\_text\_colours` | 29 |
| `45\_char\_accuracy` | 29 |

Where the two renderers disagree — LibreOffice fails / Google fails: `04\_chars\_missing` 5 / 66, `45\_char\_accuracy` 2 / 42, `13\_text\_colours` 7 / 40, `17\_matched\_runs` 9 / 41, `18\_displacement` 95 / 119, `44\_header\_footer` 1 / 22, `59\_shape\_anchor` 36 / 55, `60\_text\_column\_right\_edge` 23 / 42, `27\_text\_off\_page` 2 / 19. Pass rates over the 236 documents: LibreOffice 97, Google 64.

The pair is not yet trustworthy for most documents. On the engine in the tree, Google is measured for 171 of 236 pairs and LibreOffice for 29 of 236, so only those 29 pairs say which construct Google drops; the rest of the LibreOffice column still describes an older engine's .docx.

One blocker worth recording: `GOOGLEDRIVE_CREATE_FILE` inside `run_program` still fails with "Failed to retrieve uploaded file content" on a staged key — 17 of 17 in one batch. The creates had to be direct tool calls, one document each, which is what sets the pace of this cron.
