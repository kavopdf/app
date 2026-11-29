# gverify — both renderers, capability table current

**Stage: classify.** Every scoreable document now has a LibreOffice result and a Google result on the engine in the tree, so the measuring work for this pass is finished. The capability table has been regenerated from those results and committed; nothing on this cron's side is left open.

| what | LibreOffice | Google Docs |
|---|---:|---:|
| pairs measured | 206 of 206 | 206 of 206 |
| pass every check offered | 112 | 48 |
| engine measured on | f4ce54f257d15f1c | f4ce54f257d15f1c |

Corpus: 214 documents, 206 scored, 8 refused on page count, 158 fail at least one check.

## Where Google is stricter than LibreOffice

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| 18\_displacement | 51 | 111 |
| 04\_chars\_missing | 2 | 54 |
| 59\_shape\_anchor | 16 | 51 |
| 60\_text\_column\_right\_edge | 15 | 48 |
| 45\_char\_accuracy | 2 | 33 |
| 13\_text\_colours | 1 | 32 |
| 44\_header\_footer | 0 | 19 |
| 10\_font\_sizes | 0 | 6 |

Constructs LibreOffice honours and Google drops, by document count: 44\_header\_footer 19, 10\_font\_sizes 6, 32\_stroke\_lines 4, 23\_line\_pitch 3, 46\_text\_crossing\_rule 3, 31\_pages\_lost\_their\_text 1, 42\_justification\_edges 1. These are the constructs a fixer can act on; the rest of the disagreement sits in checks both renderers fail, where the pair names no Google-specific defect.

## Next

Classify: 158 failing documents. The table that stage waits on is DEFECT-CLASSES-GOOGLE.md, which the classifier cron owns — this cron stops here rather than classify.
