# Google verification - the corpus is measured through both renderers

The Google half is finished. Every document in the corpus now carries a result taken on the engine in the tree, and so does the LibreOffice half, so the capability table is finally a pair on one engine rather than two.

| what | count |
|---|---:|
| documents with a Google result | 244 |
| scored, not refused | 187 |
| refused, page count did not match | 57 |
| pass every check offered | 10 |
| fail at least one check | 177 |

Stage: **classify** - the capability table is written, and grouping the failing documents into classes is the next stage.

## The five checks that cost the most documents

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18\_displacement` | 166 | 104 |
| `23\_line\_pitch` | 75 | 13 |
| `59\_shape\_anchor` | 54 | 37 |
| `04\_chars\_missing` | 44 | 4 |
| `60\_text\_column\_right\_edge` | 39 | 20 |

## The capability table

`benchmarks/GOOGLE-VS-LIBREOFFICE.md` is regenerated from `gverify.py --matrix`: 187 pairs, Google and LibreOffice both measured on the tree engine. LibreOffice passes every check offered on 50 of the 187, Google on 10. The rows where Google is stricter name the constructs to work on: displacement, line pitch, missing characters, character accuracy and text colours, in that order.

## What this run did

The whole corpus went through Google in this pass - uploaded from a staging branch with `GOOGLEDRIVE_UPLOAD_FROM_URL` and exported in batches, which avoids the one-upload-per-document pace limit the brief describes. Nothing was measured through the staging `upload` call, and no document failed to upload.

The LibreOffice half was then re-measured on the tree engine with `gverify.py --lo-stale`. Before that, 0 of 187 pairs had both halves on the engine in the tree, so the table was a comparison across engines and could not say which construct a row described. It can now.

The 57 refusals are the overflow class: Google renders one more page than the source and `--collect` refuses to score a render that is not of that document. They are counted separately, never as passes, and they belong to the fixer.

## Committed

Measurement JSON under `benchmarks/gverify/` and `benchmarks/gverify-lo/`, the regenerated capability table, and a BLOCKERS row recording the batch route and the fact that `stage.py` counts a stale LibreOffice result as a measured one.
