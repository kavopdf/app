# The honest .txt clean count: 242/244 is the 12-check number, not "every check offered"

Read-only audit of `kavopdf/app` at the cloned HEAD, 28 Dec 2026. The clone was not modified.

## Short answer

- **Under "passes every check offered" (12 scored + 4 structure = 16) the .txt clean count is at most
  219 of 244 and, on committed evidence, most likely 217 or 218 of 244.** It is not 243 and not 242.
- **242 of 244 is the honest count for the 12 scored checks only**, which is exactly what
  `tools/p2w-bench/truth.py` prints, sourced from `tools/p2w-bench/txt/RANKING-TXT.csv` (`truth.py:81`).
- **Yes — that 242 omits the four structure checks entirely.** t15–t18 are not in the scored universe,
  not in the gate, not in the ratchet, and nothing calls the tool that runs them.
- **"243 of 244 pass every check offered" is misleading for .txt**, and a repo finding already said so
  in as many words (quoted below).

## (a) Are t15–t18 in the scored universe? No

`tools/p2w-bench/verify_txt.py:251-256` — the twelve checks, and only these:

    CHECKS = ["t01_word_accuracy", "t02_position", "t03_symbols",
              "t04_structure",
              "t06_encoding", "t07_symbol_counts",
              "t08_line_order", "t09_page_furniture", "t10_page_completeness",
              "t11_page_breaks", "t12_word_invention", "t13_amount_columns"]

`tools/p2w-bench/txt-structure.py:227-228` — the four, in a separate tool:

    CHECKS = [('t15_page_width', t15_page_width), ('t16_columns', t16_columns),
              ('t17_token_split', t17_token_split), ('t18_structure', t18_structure)]

`txt-structure.py:2`: *"Four .txt checks that no existing check makes. Separate tool: verify_txt.py is
untouched."*

`truth.py:196-212` defines clean as `failed == 0` on a `RANKING-TXT.csv` row (`if failed == 0:
clean.append(name)`, line 209-210), and `truth.py:255` reports `"clean": len(clean)` from that loop.

Measured on `txt/RANKING-TXT.csv` (244 rows): the largest `applicable` on any row is **12**; the only
`failed_ids` value in the whole file is `t01_word_accuracy`, on 2 rows
(`Prakashan_Print_Fidelity_Handbook`, `eq-inline-01`); `t15`/`t16`/`t17`/`t18` appear **0 times**.
`txt/STATE-TXT.json` agrees: `"scored": 244, "clean": 242, "failing": 2, "pct": 99.2`, at
`2026-12-28 14:31`. So `truth.py`'s 242 is correct **about the 12 scored checks** and cannot see t15–t18.

## (b) Does the gate or the ratchet include them? No

- `txt_gate.py:173-186` — *"score the state from the csv"*: `app, bad = int(r.get("applicable") or 0), int(r.get("failed") or 0)`, `if bad == 0: clean += 1`. `grep -n "t1[5-8]\|structure" txt_gate.py` returns nothing. `gate.py` and `ratchet.py` likewise contain no t15–t18 reference.
- The .txt ratchet marks are built from the twelve-check instrument: `txt_rank.py:11` *"This runs the twelve checks over every document and writes RANKING-TXT.csv"*; `txt_rank.py:264` writes `{"instrument": {"checks": len(ids), "sha": live_sha, "tool": "verify_txt.py" ...}}`; the committed `txt/RATCHET-TXT.json` reads `"instrument": {"checks": 12, "sha": "18d2c574309a", "tool": "verify_txt.py"}`. No t15–t18 mark exists.
- `grep -rn "txt-structure.py" --include=*.py --include=*.sh` outside `FINDINGS/` returns **only the tool's own usage string** (`txt-structure.py:249`). It is a manual instrument; nothing invokes it.
- The ledger id `defect-group:txt-structure` in `GATE-SNAPSHOT.json` is a frozen ledger row name, not a check in any scored universe.
- `classify_txt.py:168-176` states the consequence: *"THE FOUR STRUCTURE CHECKS WERE NOT CLASSES, SO THE ROTATION COULD NEVER PICK THEM. This table is built from RANKING-TXT.csv alone, and the structure checks live in STRUCTURE-LAST.json - a different file."* They are appended from that file (`classify_txt.py:181-193`), which is why `txt/DEFECT-CLASSES-TXT.md:16-25` prints them under a separate **Structure checks** heading (all OPEN) while line 3 of the same file says *"Documents measured: 244 of 244 - 242 clean, 2 failing at least one check."*

## (c) How many fail a structure check, and which

`tools/p2w-bench/STRUCTURE-LAST.json` (whole file, 142 bytes):

    {"fail": 25, "measured": 244,
     "per_check": {"t15_page_width": 21, "t16_columns": 4, "t17_token_split": 0, "t18_structure": 2}}

**25 of 244 fail at least one of t15–t18.** 21 + 4 + 0 + 2 = 27 check-failures over 25 documents, so
2 documents fail two checks.

Which documents: **the committed files do not name the current 25.** `STRUCTURE-LAST.json` holds counts
only; the one per-document list in the repo, `FINDINGS/TXT-STRUCTURE-CORPUS-SCAN.txt`, is stale (`213
measured, 33 fail at least one check`) and predates the landed change. Names on the record:

- **t18_structure (2):** `eq-matrix-05`, `eq-mixed-06` (`FINDINGS/23DEC-THE-TXT-STORE-WAS-FIVE-DOCUMENTS-BEHIND-THE-ENGINE-23DEC-fixer.md:67`).
- **t16_columns (4):** `65_two_col_full_width_figure_caption`, `68_journal_wide_table_spanning`, `Prakashan_Print_Fidelity_Handbook`, `eq-mixed-06` — five named against four counted; see the 5-vs-4 note at `FINDINGS/24DEC-AGENT-TABLE-TXT-READ.md:178-181` (`report-2col-table-spanning-both-columns` cleared t16 in the 25 Dec attempt recorded in `ATTEMPTS.json`).
- **t15_page_width (21):** no committed per-document list exists; the stale 05 Dec scan names 14.

## (d) The count under both definitions

| definition | failing docs | clean |
|---|---:|---:|
| 12 scored checks only (`truth.py`, `RANKING-TXT.csv`) | 2 | **242 of 244** |
| 12 scored + 4 structure ("every check offered") | 25–27 | **217–219 of 244** |

The union is not committed, so it is bounded rather than measured: 25 fail a structure check, 2 fail a
scored check (`Prakashan_Print_Fidelity_Handbook`, `eq-inline-01`).

- 0 overlap → 27 fail → **217 clean**;
- 1 overlap → 26 fail → **218 clean** — the most likely case, since `Prakashan_Print_Fidelity_Handbook`
  is named as a t16 failure at `FINDINGS/24DEC-AGENT-TABLE-TXT-READ.md:213-216`;
- 2 overlap → 25 fail → **219 clean**, the ceiling.

**The ceiling is 219. "243 of 244 pass every check offered" is unreachable under the 16-check
definition** — it would require 25 documents that fail a structure check to be passing.

## (e) What a run should report, and whether 242/244 is misleading

A run should report both numbers with their definitions and never a bare "clean count":

> **242 of 244 clean on the 12 scored checks (`verify_txt.py`); at most 219 — most likely 218 — if the
> four structure checks in `txt-structure.py` are counted too (25 documents fail at least one).**

Why: the twelve checks are what the score, the .txt gate and the ratchet are computed on, so 242 is correct *for that instrument* and is not a fabrication. But the project's own tooling offers sixteen checks, and `DEFECT-CLASSES-TXT.md` prints the four structure classes as OPEN in the same document that prints "242 clean". A reader who hears "242 clean" beside "the target is 243 of 244" will conclude the .txt is one document from done. It is not: on the 16-check definition it is 24–26 documents from done, and the largest block of failures (`t15_page_width`, 21 documents) is invisible to the score.

So: **242/244 is accurate and its omission of t15–t18 is real; quoting it as "clean" without that qualifier is misleading, and "243 of 244 pass every check offered" is false for .txt.** The repo reached this conclusion before this audit — `FINDINGS/23DEC-THE-TXT-STORE-WAS-FIVE-DOCUMENTS-BEHIND-THE-ENGINE-23DEC-fixer.md:70-73`:

> So "243 of 244 pass every check offered" is true of the twelve checks the score is computed on and
> **not** of the sixteen the project's own tools offer. That gap is not a defect in the .txt — it is a
> defect in the number, and it is why `defect-group:txt-structure` is a real row and not an empty one.

The prior finding is correct on the scored universe: `FINDINGS/24DEC-AGENT-TABLE-TXT-READ.md:196`
*"none of t15-t18 is in the scored universe"*.

## Open questions

- The per-document list of the current 25 structure failures is not committed (counts only in `STRUCTURE-LAST.json`), so the exact 16-check count can only be bounded to 217–219. Pinning it needs `python3 tools/p2w-bench/txt-structure.py --corpus <pdfdir> <txtdir>`, which needs the 244-document corpus; it is not in the repo or the sandbox.
- Whether `Prakashan_Print_Fidelity_Handbook` is among the current 4 t16 documents is unresolved in the committed record — the 5-named-vs-4-counted note says so explicitly.
