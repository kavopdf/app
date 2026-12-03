**gverify — classify done; the evidence now reads fix**

244 documents, all measured through Google on engine e2e92d44fae74de4: 236 scored, 8 refused on page count (a refusal is not a pass). 60 pass every check offered; 176 fail at least one.

This run did the classify stage and nothing else: `benchmarks/DEFECT-CLASSES-GOOGLE.md` was regenerated from the current results by `classify_google.py` (its build product, never hand-edited), committed under the gate hook and pushed. `benchmarks/GOOGLE-VS-LIBREOFFICE.md` already matched the engine in the tree, so it was left alone.

The checks that cost the most documents, from `gverify.py --report`:

| check | documents failing |
|---|---:|
| `18\_displacement` | 122 |
| `04\_chars\_missing` | 67 |
| `60\_text\_column\_right\_edge` | 58 |
| `59\_shape\_anchor` | 54 |
| `45\_char\_accuracy` | 42 |
| `47\_margins` | 41 |
| `17\_matched\_runs` | 41 |
| `13\_text\_colours` | 32 |
| `26\_text\_overlap` | 27 |
| `43\_within\_10pt\_x` | 23 |
| `44\_header\_footer` | 22 |
| `27\_text\_off\_page` | 19 |

Where the two renderers disagree, `gverify.py --matrix` on 236 pairs (LibreOffice measured on the tree's engine for 235 of them):

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `04\_chars\_missing` | 7 | 67 |
| `60\_text\_column\_right\_edge` | 23 | 58 |
| `17\_matched\_runs` | 7 | 41 |
| `13\_text\_colours` | 1 | 32 |
| `44\_header\_footer` | 1 | 22 |
| `18\_displacement` | 95 | 122 |
| `59\_shape\_anchor` | 41 | 54 |
| `47\_margins` | 28 | 41 |

Google is the stricter renderer on all but two checks; LibreOffice is stricter only on `42\_justification\_edges` (3 against 1) and `14\_filled\_shapes` (4 against 0). Constructs LibreOffice honours and Google drops, by document count: `32\_stroke\_lines` 4, `61\_blank\_not\_filled` 2, `31\_pages\_lost\_their\_text` 1.

Stage now: fix. Next: the fixer takes one class at a time — 176 documents still fail a check. Nothing here is mine past classify.
