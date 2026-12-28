# .txt defect classes

Documents measured: **244 of 244** - 242 clean, 2 failing at least one check.

Grouped from `tools/p2w-bench/txt/RANKING-TXT.csv` only. A document's class is the check
that fails it; a document failing several is counted under each and its own row names all
of them. Ranked by how many documents each check holds, because one fix that clears a check
serves every document under it.

## Classes

| check | what it means | documents | status | share |
|---|---|---:|---|---:|
| `t01_word_accuracy` | the source's words survive, 99 % of them | 2 | OPEN | 1% |

## Structure checks

Read from `STRUCTURE-LAST.json`, not from the score table: these are the four
structure checks, and they hold the largest block of .txt failures.

| check | what it means | documents | status | share |
|---|---|---:|---|---:|
| `t15_page_width` | structure check | 21 | OPEN | 9% |
| `t16_columns` | structure check | 4 | OPEN | 2% |
| `t18_structure` | structure check | 2 | OPEN | 1% |

## Documents

| document | class | failed | failing checks | vs baseline |
|---|---|---:|---|---|
| `Prakashan_Print_Fidelity_Handbook` | `t01_word_accuracy` | 1/11 | `t01_word_accuracy` | was 4 |
| `eq-inline-01` | `t01_word_accuracy` | 1/9 | `t01_word_accuracy` | was 5 |
