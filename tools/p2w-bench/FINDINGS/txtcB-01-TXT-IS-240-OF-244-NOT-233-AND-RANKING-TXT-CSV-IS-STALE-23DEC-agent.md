# The .txt clean count: 240 of 244, not 149 and not 233

Read-only analysis of kavopdf/app at HEAD (`2413292`). Nothing in the tree was modified;
`git status` on the working copy is empty at the end of the run.

## 1. RANKING-TXT.csv has 213 rows because it is a frozen file from a 213-document corpus

`tools/p2w-bench/RANKING-TXT.csv` — 213 data rows, 64 with `failed > 0`, 149 with `failed = 0`,
0 with `applicable = 0`. Its own companion README (`RANKING-TXT.csv.README`) says "STALE. Do not
read this file for the txt state."

It is not the live store. `tools/p2w-bench/txt/RANKING-TXT.csv` is: 244 rows, 4 with `failed > 0`,
240 with `failed = 0`.

The 31 documents in the live table but not in the frozen one:

    Prakashan_Print_Fidelity_Handbook
    checkbox-acroform-08, checkbox-blank-05, checkbox-mixed-07, checkbox-ticked-06
    eq-display-02, eq-fraction-03, eq-inline-01, eq-integral-04, eq-matrix-05, eq-mixed-06
    hand-note-mixed-03, hand-note-plain-02, hand-note-ruled-01, hand-note-stamp-04
    legal-indian-court-03, legal-lineno-table-04, legal-pleading-us-01, legal-pleading-us-02
    scan-form-clean-05, scan-form-shadow-06, scan-receipt-07, scan-tilted-08
    script-bengali-02, script-devanagari-heavy-08, script-gujarati-04, script-kannada-05,
    script-malayalam-06, script-mixed-indian-07, script-tamil-01, script-telugu-03

They are **not exempt** (`EXEMPT.json` has `"txt": {}` — an empty map) and **not dropped by a rule**.
They are **unmeasured in that file because they did not exist in the corpus when it was written**.
`txt/HISTORY-TXT.jsonl` records the corpus growing:

    2026-11-20 07:57   scored 213
    (later)            scored 214
    (later)            scored 236
    (later)            scored 241
    (last)             scored 244

The live table's 244 also matches `txt/CENSUS-TXT.csv` (244 data rows), `txt/FRESH.json`
(`"documents": 244`) and `txt/RATCHET-TXT.json` (244 marks).

The frozen file is stale twice over: 213-document corpus **and** a verifier older than the 19 Nov
t13/t12 fixes. Its numbers (149/64) match no entry in HISTORY-TXT.jsonl, whose earliest record is
`213 scored, 167 clean, 46 failing`.

**The applicable/abstained convention exists and matters.** `abstained` is reported separately and
never counted as a pass (`txt_rank.py` docstring). A row with `applicable = 0` is *not* clean, because
`failed == 0` is trivially true when nothing ran — stated in `STATE-TXT.json`'s own `note` and in
`restamp_txt.py`'s apply comment ("the 8 scanned documents ... were counted as clean here while
verify_txt.py's own per-document line said 0/12 applicable ... NOT MEASURED"). In the live table
0 rows have `applicable = 0`; in `txt/RANKING-TXT-BASELINE.csv` 8 do (the hand-note/scan set), which
is why that file reads 220 clean under the strict rule but 228 by `failed == 0` alone.

Correction to the brief: `t13_amount_columns` appears in the `failed_ids` of **30** rows of the
frozen file, not 24 (counted with Python over the column).

## 2. The honest clean count today is 240 of 244, owned by txt_gate.py

`python3 tools/p2w-bench/txt_gate.py --gate` prints:

    txt: 244 scored | 240 clean (98.4%) | 4 failing
    docx untouched: benchmarks/RANKING.csv is dc5cfd44973ab1e3, unchanged by this gate

It recomputes those counts itself from `txt/RANKING-TXT.csv` (skipping `applicable <= 0` and error
rows), and agrees with the fields in `txt/STATE-TXT.json`:

    "scored": 244, "clean": 240, "failing": 4, "pct": 98.4, "not_measured": 0,
    "engine": "05fadd32018d06fd", "instrument": "48b05eb9b5699e7e", "at": "2026-12-23 15:28"

The four failing documents (`txt/RANKING-TXT.csv`):

    Prakashan_Print_Fidelity_Handbook   11 applicable, 7 passed, 4 failed
                                        t01_word_accuracy t03_symbols t07_symbol_counts t12_word_invention
    eq-inline-01                         9/8/1   t01_word_accuracy
    legal-pleading-us-02                 8/7/1   t08_line_order
    script-telugu-03                     9/8/1   t12_word_invention

What each candidate tool prints:

| Tool | Prints | Owns the number? |
|:--|:--|:--|
| `txt_rank.py` | refuses (exit 3): "legacy ranking builder ... needs the work directories", points at `restamp_txt.py` | No — superseded |
| `txt_gate.py --gate` | `txt: 244 scored \| 240 clean (98.4%) \| 4 failing` | **Yes** |
| `txt-gate/gate_compare.py --baseline A --run B` | `GATE: PASS (244 documents compared against 244 in the baseline)` — a regression verdict, not a clean count | No |
| `txt-gate/gate_metrics.py` | one document's five gate quantities; needs `--pdf/--txt` corpus dirs | No |
| `verify_txt.py <pdf> <txt>` | one document's 12 checks; no corpus mode | No — the instrument, not the tally |
| `restamp_txt.py --report` | `244 scored \| 0 newly clean, 5 newly failing, 239 unchanged` — a diff of `RESTAMP-TXT.jsonl` against the table | No — its JSONL is behind the table (it still calls eq-matrix-05, script-bengali-02, script-kannada-05, script-malayalam-06 and script-tamil-01 failing, which the table shows clean) |
| `restamp_txt.py --run/--apply` | writes the table and `STATE-TXT.json` | Producer, not reporter |
| `pending.py` | `PENDING (153)` — a work list, not a clean count; its `txt:` rows are the 4 failing documents | No |

Caveat on running `txt_gate.py --gate`: it writes `txt/STATE-TXT.json` and appends
`txt/HISTORY-TXT.jsonl`. To keep the tree pristine, run it on a copy — which is how the output above
was produced. `pending.py` likewise appends `TIMELINE.jsonl`.

## 3. RANKING-TXT.csv (the live one) is current; the frozen one is not

| Check | Value | Source |
|:--|:--|:--|
| .docx engine in tree | `64b0ff96fafdab9b` | `regress.engine_fingerprint("docx")`, `txt/ENGINE-STAMP.json` |
| .txt engine in tree | `05fadd32018d06fd` | `regress.engine_fingerprint("txt")`, `txt/ENGINE-STAMP.json`, `txt/FRESH.json` |
| .txt engine stamped on the live table | `05fadd32018d06fd` | `txt/STATE-TXT.json` `"engine"` |
| instrument stamped on the live table | `48b05eb9b5699e7e` | `txt/STATE-TXT.json` `"instrument"` |
| current `verify_txt.py` sha256[:16] | `48b05eb9b5699e7e` | computed from the file in the tree |
| measurement time | `2026-12-23 15:28` | `txt/STATE-TXT.json` `"at"`, last line of `HISTORY-TXT.jsonl` |

Engine and instrument stamps both match the tree, so the live table is current. Two stamps do *not*
match: `txt/RATCHET-TXT.json` and `txt/UNMEASURED-TXT.json` carry instrument `f0a8ee791c9a`, an older
`verify_txt.py` than the tree's `48b05eb9b5699e7e`.

**`aae70aa7e0d888d9` does not appear anywhere in the tree or in the available git history.** The .txt
stamp in the tree is `05fadd32018d06fd`. The `64b0ff96fafdab9b` .docx hash does appear, as given.

## 4. What a run should quote

Quote **240 of 244 clean, 4 failing**, taken from `tools/p2w-bench/txt/RANKING-TXT.csv` via
`python3 tools/p2w-bench/txt_gate.py --gate` (run on a copy, because it rewrites `STATE-TXT.json` and
appends `HISTORY-TXT.jsonl`).

## Every number found

| Number | What it is | Source |
|:--|:--|:--|
| 213 rows / 64 failing / 149 clean | frozen first-pass table | `tools/p2w-bench/RANKING-TXT.csv` |
| 30 documents failing `t13_amount_columns` | frozen table's largest failed check | same file, `failed_ids` |
| 244 rows / 4 failing / 240 clean | the live store | `tools/p2w-bench/txt/RANKING-TXT.csv` |
| 244 scored \| 240 clean (98.4%) \| 4 failing | gate summary | `txt_gate.py --gate` output |
| 244 / 240 / 4 / 98.4 / not_measured 0 | state fields | `txt/STATE-TXT.json` |
| "244 rows, 0 zero-applicable, 235 clean, 9 failing" | stale `note` prose inside the same file | `txt/STATE-TXT.json` `"note"` |
| "244 rows, 233 clean" (09 Dec) | stale `engine_note` prose | `txt/STATE-TXT.json` `"engine_note"` |
| 244 documents, engine `05fadd32018d06fd`, row integrity 8413/9572 (87.9%) | freshness record | `txt/FRESH.json` |
| scored 244, clean 240, failing 4, in_baseline 244, in_marks 244 | unmeasured census | `txt/UNMEASURED-TXT.json` |
| 244 rows, 8 zero-applicable, 16 failing, 220 strict-clean / 228 `failed==0` | reference table | `txt/RANKING-TXT-BASELINE.csv` |
| 244 marks, instrument `f0a8ee791c9a` | ratchet marks | `txt/RATCHET-TXT.json` |
| 244 data rows | census | `txt/CENSUS-TXT.csv` |
| 233 clean, 11 failing | the operating brief's number | `tools/p2w-bench/OWNERSHIP.md:435`, `BLOCKERS.md:239,294`, `REPORT-17DEC-FIXER.md:14`, `HISTORY-TXT.jsonl` entry `(244,233,11)` |
| 235 clean, 9 failing | one step before the current number | `HISTORY-TXT.jsonl` entry `(244,235,9)`, `FINDINGS/22DEC-LIGATURES-...md:64` |
| 239 clean, 5 failing | one step before that | `HISTORY-TXT.jsonl` entry `(244,239,5)` |
| 213 → 214 → 236 → 241 → 244 | corpus growth over time | `txt/HISTORY-TXT.jsonl` `scored` field |
| PENDING (153) | open work rows, not documents clean | `pending.py` output |
| GATE: PASS (244 documents compared against 244) | regression verdict | `gate_compare.py`, `txt-gate/proof-summary.json` |
| "14 documents failing on engine `981ff1fa35e2cf67`", "50-document difference" | stale README beside the frozen table | `tools/p2w-bench/RANKING-TXT.csv.README` |

## Verdict

The .txt leg is at **240 of 244 clean, 4 failing** — not 149, not 233. The 149 is
`tools/p2w-bench/RANKING-TXT.csv`, a file frozen at the first whole-corpus pass when the corpus held
213 documents and the verifier predated the 19 Nov t13/t12 fixes; it is superseded by
`tools/p2w-bench/txt/RANKING-TXT.csv`, which every reader (cronreport, health, pending, classify_txt,
report) points at, and its own README calls it stale. The 233 is a genuine past measurement of the
same 244-document population under an earlier verifier, preserved in `HISTORY-TXT.jsonl` and quoted
onward by the operating brief after the table had moved past it (235, then 239, then 240). So 149 and
233 do not contradict each other so much as date from different days: 149 is a different *population*
(213 documents, an older instrument), 233 is the same population on an older instrument. The live
table's engine stamp (`05fadd32018d06fd`) and instrument stamp (`48b05eb9b5699e7e`) both match the
tree, so 240 of 244 is the number a run should quote, obtained from
`python3 tools/p2w-bench/txt_gate.py --gate`. I could not re-measure independently: the corpus
(`/scratch/work/p2w/corpus`, `/scratch/work/p2w/out`) is not present in this sandbox, so 240 is read
from the committed table and the gate's recomputation of it, not reproduced by a fresh conversion.

Two loose ends worth naming. The target in `FINDINGS/23DEC-...` is stated as 243 of 244 with
`416_many_tiny_pages` exempt by name, but `EXEMPT.json` records that exemption only under `"docx"` —
its `"txt"` map is empty. And `RATCHET-TXT.json` / `UNMEASURED-TXT.json` are stamped with an older
instrument (`f0a8ee791c9a`) than the tree's verifier (`48b05eb9b5699e7e`).
