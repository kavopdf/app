# TXT BLANK LINES ARE NOT SPLIT ROWS — THEY ARE A CAPPED PAGE-FURNITURE JUMP PLUS ONE NEWLINE PER TABLE

Measured 04 Dec 2026 on `balance-sheet-and-profit-loss` (2 pp) and `bank-statement-5-pages` (5 pp).
Engine built from HEAD with `tools/p2w-bench/build-engine.sh`; `ConvertOne` reproduces both supplied
`.txt` files **byte for byte** (`cmp` → identical), so every number below is about the artefact you have,
not a look-alike. Writer: `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java`.

## 0. The premise does not reproduce: no blank line contains a space

| | balance-sheet | bank-statement | total |
|---|---|---|---|
| blank lines (`strip() == ''`) | 50 | 110 | 160 |
| …of which zero-length | 49 | 106 | 155 |
| …of which the U+000C page separator | 1 | 4 | 5 |
| …containing a space character | **0** | **0** | **0** |

The only non-empty whitespace-only lines in either file are the page separators. The longest non-blank
line in either file is 102 and 96 characters, so 87 / 112 / 132 are not line lengths either. A
spaces-only line is also impossible by construction in both writers: `appendTable` writes
`pad spaces` + `c` where `c` is `!c.isEmpty()`, and `appendPara` writes `pad spaces` + `trimmed` where
`trimmed` is `!isEmpty()`. Nothing in the file is padded. Whatever produced the 87/112/132 reading was
not these bytes — treat that measurement as void and re-derive it before acting on it.

## 1. Hypothesis "a blank line is a cell whose text is empty" — REFUTED, twice

**Refutation A — instrumented writer.** `appendTable` was instrumented to count cells, null cells and
cells whose text trims to empty, and the lines it actually emits:

| table | rows × cols | cells | empty-text cells | lines emitted | cells − empties |
|---|---|---|---|---|---|
| balance-sheet T1 | 25×4 | 100 | 23 | **77** | 77 |
| balance-sheet T2 | 22×4 | 88 | 13 | **75** | 75 |
| bank-statement ×5 | 25×5 each | 125 each | 24 each | **101 each** | 101 |

47 empty cells across the two documents produced **zero** lines, not 47 blank lines: `if (c.isEmpty())
continue;`. An empty cell cannot produce a line of any kind, padded or otherwise. There is no code path
in `appendTable` that writes a line without text.

**Refutation B — the PDF's own coordinates.** Every `.txt` line was matched back to its PDF text line
(PyMuPDF `get_text("dict")`, one span-merged line per `bbox`), and each blank line was classified by the
baselines of its two neighbours:

| | balance-sheet | bank-statement | total |
|---|---|---|---|
| baselines carrying >1 `.txt` line (rows that ARE split) | 41 | 130 | **171** |
| …of those rows containing a blank line inside the row | **0** | **0** | **0** |
| blank lines between two lines at the SAME baseline | **0** | **0** | **0** |
| blank lines between two lines at DIFFERENT baselines | 48 | 105 | **153** |

The row-splitting defect is real and visible: 171 baselines are written as several lines (e.g. the
header row `Particulars` / `Note` / `31.03.2026` / `31.03.2025` is four lines at one y). **Not one of
those 171 split rows has a blank line anywhere inside it.** All 153 real blank lines sit between rows,
at a measured vertical gap. The hypothesis is the exact opposite of what the file does.

## 2. What the blank lines actually are — attribution sums to the file with nothing left over

Instrumented trace of every `'\n'` the writer emits (the instrumentation is behaviour-neutral: the
instrumented build reproduces both `.txt` files byte-identically). Two sources, and only two:

| source | balance-sheet | bank-statement | total |
|---|---|---|---|
| `appendPara` gap rule: `round(dy/pitch) − 1`, capped at 10 | 46 | 100 | 146 |
| `appendTable` unconditional trailing `sb.append('\n')` | 2 | 5 | 7 |
| **sum** | **48** | **105** | **153** |
| real empty lines in the file | 48 | 105 | 153 |

**The gap rule is not writing paragraph spacing.** 140 of its 146 lines (95.9 %) come from six jumps
whose raw value was 25 to 57 line pitches and which the cap flattened to a flat ten lines:

| document | dy (pt) | dy / pitch (8.40 pt) | raw blanks | written |
|---|---|---|---|---|
| balance-sheet | 476.00 | 56.7 | 56 | 10 |
| balance-sheet | 233.86 | 27.8 | 27 | 10 |
| balance-sheet | 420.80 | 50.1 | 49 | 10 |
| balance-sheet | 248.06 | 29.5 | 29 | 10 |
| bank-statement (×5 pp) | 488.00 | 58.1 | 57 | 10 |
| bank-statement (×5 pp) | 219.69 | 26.2 | 25 | 10 |

A 476 pt jump is the flow leaving the foot of the table and landing on the page footer 16.8 cm lower.
Expressing that as ten blank lines carries no information a reader can use, and it is the whole of the
34.4 % corpus median: on these two documents the blank lines are 21.6 % and 15.1 % of the file and
100 % of them are this rule plus the table newline.

**A second, smaller fault in the same place:** `MAX_BLANK_LINES` is a per-`appendPara` cap, so it does
not bound the file. Where a capped gap met the table-end newline, balance-sheet line 84–94 carries
**eleven** blank lines while the cap says ten. The cap is not doing what its comment claims.

## 3. Verdict: SEPARATE defect, not a symptom of row splitting

Evidence, both directions:

- **Different code, different question.** Row splitting is `appendTable`'s per-cell loop writing one
  line per cell (`for ci … sb.append(c).append('\n')`). Blank lines are `appendPara`'s y-gap rule plus
  `appendTable`'s single trailing `'\n'`. Removing the blank lines leaves all 171 split rows exactly as
  split — the patch below changes 0 non-blank lines in either file.
- **Disjoint in the file.** 171 of 171 split rows are blank-free; 153 of 153 blank lines are between
  rows; 0 blank lines anywhere share a baseline with either neighbour.
- **The hypothesised mechanism does not exist.** 47 empty cells → 0 lines.

Fixing row splitting will **not** remove a single blank line. Fixing blank lines will **not** join a
single row. They must be tracked separately, and the 157/213 count will not move when the row-split
fix lands.

## 4. The patch

`TxtWriter-no-blank-lines.patch` — one file, two behavioural changes, both document-independent (no
per-document rule, no threshold tuned to these two PDFs):

1. delete the gap emission in `appendPara` (`round((ly−lastY)/pitch)−1`, capped at 10) and the
   `MAX_BLANK_LINES` constant;
2. delete the unconditional `sb.append('\n')` at the end of `appendTable`.

The class comment is rewritten to record what was measured, because it previously asserted that "y is
expressed as blank lines" — which is the belief that produced them.

### Before / after (`blank-lines-before-after.diff`)

| | lines before | lines after | blank before | blank after | non-blank before | non-blank after |
|---|---|---|---|---|---|---|
| balance-sheet | 222 | 174 | 50 | 2 | 173 | **173** |
| bank-statement | 694 | 589 | 110 | 5 | 585 | **585** |

The 2 and 5 residual "blank" lines are the U+000C page separators (1 and 4) and the trailing newline's
empty split; **real empty lines go 48 → 0 and 105 → 0.**

Diff shape — only blank lines change:

| | hunks | additions | deletions | deletions that are not an empty line |
|---|---|---|---|---|
| balance-sheet | 3 | **0** | 48 | **0** |
| bank-statement | 5 | **0** | 105 | **0** |

### No regression

- `verify_txt.py`: balance-sheet 11/12 applicable, 11 passed, PASS → identical; bank-statement 12/12,
  12 passed, PASS → identical. **0 of 12 checks moved** in either document. (Expected: `_txt_lines`
  already filters `if l.strip()`, so the verifier has never read a blank line.)
- `.docx`: every zip part byte-identical before and after (`word/document.xml` hashes equal; the
  container differs only in zip timestamps). `TxtWriter` is not on the docx path.
- Full engine compiles clean (`javac` rc 0).

### What the patch gives up, and the conservative alternative

All paragraph spacing is gone: a prose document's paragraph break is no longer marked in the `.txt`. The
writer has no paragraph concept in the `.txt` anyway (one drawn line = one line), so this costs a
reader little — but if a paragraph cue is wanted, the conservative variant is "at most one blank line,
only for a gap of ≤ 3 pitches". From the trace's own raw counts that variant would leave 6 blank lines
in the balance sheet and 0 in the bank statement. That variant was **computed from the trace, not
built**; the patch as delivered removes the mechanism entirely.

## 5. Limits of this measurement

- The 213-document corpus is not in this sandbox; only the two PDFs above were re-converted. The
  mechanism removed is document-independent (every blank line came from these two code sites), but the
  corpus-wide blank percentage after the patch is **not measured here** — re-run `corpus-convert.py`
  and re-count.
- The 87/112/132-character padded-blank observation is not reproduced by any of these bytes, so it
  should not be carried forward as a finding without a re-measurement that says which file and which
  tool produced it.
