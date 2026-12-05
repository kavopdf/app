# P2W Google Verify - Run Report

**05 Dec 2026 · stage measure-google**

> The Google side now stands at **148** of 244 documents measured: **140** scored and **8** refused on page count. Of the scored, **43** pass every check offered and **97** fail at least one. The LibreOffice half was pulled back onto the engine in the tree in the same run and now carries **139** of 236 pairs.

## Measured

| | |
|:--|--:|
| Google measured | **148** of 244 |
| scored | **140** |
| refused on page count (never a pass) | **8** |
| clean in Google | **43** |
| fail at least one check | **97** |

## The five checks that cost the most documents

| check | Google fails |
|:--|--:|
| `18\_displacement` | **70** |
| `04\_chars\_missing` | **40** |
| `59\_shape\_anchor` | **36** |
| `45\_char\_accuracy` | **24** |
| `13\_text\_colours` | **22** |

The first two are the known pair and must not be re-derived: a rule is emitted as a floating drawing, Google drops the shape and keeps the anchor, and the anchor is counted as a character.

## Both renderers, same engine

| | |
|:--|--:|
| LibreOffice passes every check offered | **103** of 236 |
| Google passes every check offered | **71** of 236 |
| Google measured on the engine in the tree | **140** of 236 pairs |
| LibreOffice measured on the engine in the tree | **139** of 236 pairs |

The pair is the deliverable, not either column: LibreOffice honours nearly every construct Google drops, so a check that fails only in Google names the construct.

## What this run did

- Measured the remaining local .docx corpus through Google, in batches of staged uploads with the exports and collections batched behind them. Every document that was uploaded came back scored; none was skipped mid-flight.
- Closed the LibreOffice backlog rather than leaving it to the end of the pass: the half had been frozen on older engines and is now **139** of 236 pairs on the engine in the tree.
- One document is still a hole, and it is a hole in the corpus, not a pass: the hand-note stamp document cannot be converted by Drive and its source cannot be loaded by soffice either. `BLOCKERS.md` carries it with both errors.

## One thing a reader should know about the generator

`cronreport.py --for gverify` prints **244** of 244 measured, while `stage.py --json` and `gverify.py --report` both print **148**. The generator is counting every result file and not applying the engine filter that `stage.py` applies. This report is taken from the tools that agree, and the discrepancy is written into `BLOCKERS.md` so the next run does not have to rediscover it.

## Next

`stage.py` says `measure-google`: measure **20** more through Google. The local corpus is exhausted apart from the hole above, so the remaining work is the corpus itself, and the LibreOffice half follows each new document automatically through `--collect`.
