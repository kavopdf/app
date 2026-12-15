# gverify - 15 Dec

**Stage: classify.** The Google side is complete and the capability table is current, so this cron's measuring work is finished. The next action belongs to the classifier: 218 failing documents.

| | |
|---|---:|
| measured through Google | 244 of 244 |
| scored | 231 |
| refused (page count) | 13 |
| fail at least one check | 218 |
| pass every check offered | 13 |

This run added no new documents. The Google half was already complete on the engine in the tree (514ec5c664d0e998), the LibreOffice half was already complete on the same engine (244 of 244), and `--lo-stale` found no stale document to re-measure. The capability table was regenerated and is byte-identical to the committed one, so there was nothing to commit.

## Capability table - both renderers, same engine

| | passes every check offered |
|---|---:|
| LibreOffice | 66 of 231 |
| Google Docs | 13 of 231 |

## Top five failing checks

| check | documents |
|---|---:|
| `18\_displacement` | 205 |
| `23\_line\_pitch` | 109 |
| `59\_shape\_anchor` | 75 |
| `04\_chars\_missing` | 55 |
| `60\_text\_column\_right\_edge` | 49 |

The matrix is committed at `benchmarks/GOOGLE-VS-LIBREOFFICE.md`; the classifier reads it from there. No engine code was touched.
