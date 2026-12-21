# The Google measurement is finished: 244 of 244

Every corpus document now has a Google result on the engine in the tree, and a LibreOffice partner
beside it. `stage.py` has moved off `measure-google`.

| | Google | LibreOffice |
|---|---:|---:|
| measured on the tree engine | 244 | 244 |
| pass every check offered | 21 | 70 |
| fail at least one | 223 | - |
| refused on page count | 0 | 0 |

**What this run added:** the last document, `table-across-page-break-repeated-header`. It fails
`18\_displacement` and `44\_header\_footer` and passes the rest, so it lands in the same displacement
class as most of the corpus.

**Where the two renderers disagree most** - a check Google fails and LibreOffice does not is a
construct LibreOffice honours and Google drops:

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18\_displacement` | 217 | 147 |
| `59\_shape\_anchor` | 77 | 50 |
| `04\_chars\_missing` | 61 | 9 |
| `23\_line\_pitch` | 60 | 17 |
| `60\_text\_column\_right\_edge` | 56 | 36 |

**Stage: `fix`** - 244 documents, 244 measured, 223 still failing at least one check. Next is the
fixer's, one class at a time; nothing more is mine to measure.

**One thing the next run should know.** The committed row this document replaced was not a render of
anything this build emits - its `word/document.xml` hash is not what the tree produces, and the tree
reproduces its own hash deterministically. `regress.py` named it as having no baseline and then
refused the true row anyway, because its displacement guard deliberately does not skip such rows. I
committed the true row under a named, single-document acceptance and recorded the evidence in
`BLOCKERS.md`; no engine code and no gate code was touched. What would overturn it: a rebuild on a pod
where the old hash is what the build emits, which would make the displacement rise real and hand the
document to the displacement class.
