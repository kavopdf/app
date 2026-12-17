**gverify — classify stage: both tables regenerated, the stage is now `fix`**

The stage read `classify` when this run started: 244 documents in the corpus, 244 measured through Google (239 scored, 5 refused), 226 failing at least one check, and both the capability table and the class table older than the results. Both were regenerated from the store and committed, and `stage.py` now reads `fix` — not this cron's stage.

**The LibreOffice half was a build behind.** `--matrix` reported the LibreOffice column for fewer pairs on the tree's engine than the Google column. `--lo-stale` re-measured the documents whose LibreOffice json was not the tree's build, and both halves now read `google 244 of 244, libreoffice 244 of 244` against the engine in the tree; the table reads `both halves, 239 of 239 pairs` measured on the bytes this tree builds.

**The capability table — `benchmarks/GOOGLE-VS-LIBREOFFICE.md`, 239 documents**

| renderer | pass every check offered |
|---|---:|
| LibreOffice | 68 of 239 |
| Google Docs | 13 of 239 |

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 135 | 213 |
| `59\_shape\_anchor` | 47 | 76 |
| `23\_line\_pitch` | 14 | 61 |
| `04\_chars\_missing` | 6 | 57 |
| `60\_text\_column\_right\_edge` | 25 | 50 |
| `17\_matched\_runs` | 11 | 48 |
| `13\_text\_colours` | 9 | 41 |
| `45\_char\_accuracy` | 1 | 41 |

Constructs LibreOffice honours and Google does not — the sentence a fixer needs: `51\_field\_values` on 2 documents, `31\_pages\_lost\_their\_text` on 1, `34b\_span\_colour\_match` on 1. In the other direction Google honours `14\_filled\_shapes` on 4 documents and `34a\_span\_size\_match` on 2.

**The banner that said MOVED over a table that was not stale.** `--matrix` printed `<- MOVED: this table is stale` directly above `239 of 239 pairs` on both halves. The counts use the docx-bytes test; the banner was the only line still reading the modal engine string. Only `google 1 of 244` records carry the engine stamp itself — the rest are current because their `word/document.xml` is the hash this build emits. The banner now names the bytes test when every row of both halves passes it, and keeps the engine line when one does not. No engine code was touched.

**The class table.** `classify_google.py` rewrote `benchmarks/DEFECT-CLASSES-GOOGLE.md` (every row OPEN) and `benchmarks/DOCS-RANKING-GOOGLE.md` from the same store, so `stage.py` advanced `classify` to `fix`. `00\_page\_count` is 5 open, one fewer than the table committed this morning: the fixer's trailing-gap arm cleared a Google refusal.

**Next, and it is the fixer's slot.** 226 documents still fail a check. `18\_displacement` alone costs 213, and LibreOffice fails 135 of those, so the majority of that class is a Google-only displacement — the largest single class on the table.
