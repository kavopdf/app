# .txt defect classes

Documents measured: **244 of 244** - 233 clean, 11 failing at least one check.

Grouped from `tools/p2w-bench/txt/RANKING-TXT.csv` only. A document's class is the check
that fails it; a document failing several is counted under each and its own row names all
of them. Ranked by how many documents each check holds, because one fix that clears a check
serves every document under it.

## Classes

| check | what it means | documents | status | share |
|---|---|---:|---|---:|
| `t01_word_accuracy` | the source's words survive, 99 % of them | 6 | OPEN | 2% |
| `t07_symbol_counts` | each symbol arrives as many times as the page drew it | 6 | OPEN | 2% |
| `t12_word_invention` | the .txt carries no character the source never drew | 3 | OPEN | 1% |
| `t06_encoding` | the bytes decode as the UTF-8 the writer declares | 2 | OPEN | 1% |
| `t09_page_furniture` | one copy of each running head per page it belongs to | 2 | OPEN | 1% |
| `t03_symbols` | every character the page DRAWS survives, read from the glyphs | 1 | OPEN | 0% |
| `t08_line_order` | lines arrive in the order the page drew them | 1 | OPEN | 0% |

## Structure checks

Read from `STRUCTURE-LAST.json`, not from the score table: these are the four
structure checks, and they hold the largest block of .txt failures.

| check | what it means | documents | status | share |
|---|---|---:|---|---:|
| `t15_page_width` | structure check | 22 | OPEN | 9% |
| `t16_columns` | structure check | 7 | OPEN | 3% |
| `t18_structure` | structure check | 2 | OPEN | 1% |

## Documents

| document | class | failed | failing checks | vs baseline |
|---|---|---:|---|---|
| `041122-Account_Opening_Form` | `t06_encoding + t09_page_furniture` | 2/10 | `t06_encoding`, `t09_page_furniture` | was 2 |
| `Account_Opening_Form_Fillable_filled` | `t06_encoding + t09_page_furniture` | 2/10 | `t06_encoding`, `t09_page_furniture` | was 2 |
| `Prakashan_Print_Fidelity_Handbook` | `4 checks` | 4/11 | `t01_word_accuracy`, `t03_symbols`, `t07_symbol_counts`, `t12_word_invention` | was 4 |
| `eq-inline-01` | `t01_word_accuracy` | 1/9 | `t01_word_accuracy` | was 5 |
| `eq-matrix-05` | `t07_symbol_counts + t12_word_invention` | 2/8 | `t07_symbol_counts`, `t12_word_invention` | was 3 |
| `legal-pleading-us-02` | `t08_line_order` | 1/8 | `t08_line_order` | was 1 |
| `script-bengali-02` | `t01_word_accuracy + t07_symbol_counts` | 2/9 | `t01_word_accuracy`, `t07_symbol_counts` | was 2 |
| `script-kannada-05` | `t01_word_accuracy + t07_symbol_counts` | 2/8 | `t01_word_accuracy`, `t07_symbol_counts` | was 2 |
| `script-malayalam-06` | `t01_word_accuracy + t07_symbol_counts` | 2/8 | `t01_word_accuracy`, `t07_symbol_counts` | was 3 |
| `script-tamil-01` | `t01_word_accuracy + t07_symbol_counts` | 2/9 | `t01_word_accuracy`, `t07_symbol_counts` | was 2 |
| `script-telugu-03` | `t12_word_invention` | 1/9 | `t12_word_invention` | was 4 |
