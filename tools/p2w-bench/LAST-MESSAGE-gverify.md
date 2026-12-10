**gverify — 62 of 244 measured through Google on the engine in the tree**

Stage: `measure-google`. This run measured 60 documents end to end: each .docx staged, uploaded to the
designated Drive folder, converted to a Google Doc, exported back to PDF, downloaded and scored with the
same 44-check instrument the LibreOffice half uses.

| what | count |
|---|---:|
| documents in the corpus | 244 |
| measured through Google, on the tree engine | 62 |
| scored | 46 |
| refused on page count | 16 |
| pass every check offered | 4 |
| fail at least one check | 42 |
| records still on an older engine, queued for re-measure | 182 |

Every one of the 62 verdicts carries the engine in the tree, 7691733082f4f389. A refusal is a recorded
outcome and not a pass: 16 documents render at a different page count in Google than their source has.

**Which checks fail, and in how many documents**

| check | documents |
|---|---:|
| 18\_displacement | 39 |
| 23\_line\_pitch | 22 |
| 04\_chars\_missing | 17 |
| 13\_text\_colours | 15 |
| 59\_shape\_anchor | 15 |
| 60\_text\_column\_right\_edge | 13 |
| 17\_matched\_runs | 10 |
| 45\_char\_accuracy | 10 |
| 35\_rotation | 8 |
| 44\_header\_footer | 5 |
| 47\_margins | 5 |
| 25\_invisible\_text | 5 |
| 63\_table\_rows | 3 |
| 43\_within\_10pt\_x | 3 |

**The pair cannot be read yet**

The matrix still describes engine 1adc038aedfa2e32, not the tree: Google 46 of 159 pairs on the tree
engine, LibreOffice 0 of 159. Its headline - LibreOffice 73 of 159, Google 10 of 159 - is therefore a
comparison across engines and names no construct. Filling the LibreOffice side on 7691733082f4f389 is the
matrix stage's work, not this run's.

**What is next**

measure-google is still the stage: 182 documents have no verdict on the tree engine, so the next run
should take 60 again. The results are committed and pushed (3c41416e1). Three debt levels this
measurement moved are named and justified in DEBT-JUSTIFIED.json in that same commit; no engine code was
touched.
