# gverify - 29 Nov, classify stage

**Stage: `classify`.** The Google measurement is complete: 214 documents measured, 206 scored, 8 refused on page count. Of the scored documents, 50 pass every check offered and 156 fail at least one. The LibreOffice half has a partner for every document - 206 of 206 pairs on the engine in the tree, a05b20eb05fe0fc8 - so the matrix stage has nothing left to fill.

Nothing new was measured this run. The capability table was regenerated from the committed JSON and came back byte-identical, so `benchmarks/GOOGLE-VS-LIBREOFFICE.md` is unchanged: LibreOffice passes 86 of 206, Google passes 50 of 206.

## Where the two renderers disagree, top of the table

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18\_displacement` | 108 | 89 |
| `60\_text\_column\_right\_edge` | 59 | 18 |
| `04\_chars\_missing` | 54 | 2 |
| `59\_shape\_anchor` | 50 | 39 |
| `45\_char\_accuracy` | 33 | 2 |

Every check Google fails and LibreOffice passes is a construct LibreOffice honours and Google drops - `44\_header\_footer`, `10\_font\_sizes`, `46\_text\_crossing\_rule`, `23\_line\_pitch` and `32\_stroke\_lines` among them. The table carries the full list.

## What is next

`classify` 156 failing documents - the class table is older than the results. That is the classifier cron's slot; this run stops here and does not classify, fix or touch engine code.

One thing this run did fix on the pod: the commit gate had never finished installing on this sandbox, because the corpus conversion it needs for comparison was incomplete. It was run to completion, the hook is installed, and `regress.py --check` passes against the engine in the tree.
