# Fixer report - 2026-12-03 01:11

```
# P2W Fixer - Run Report

**03 Dec 2026 · slot 01:11 → running IST · 1h 15m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 10.9 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## The class I chose, and why

`t12_word_invention` — the `.txt` class the classpick tool put first, because it held the only open LEAD in
the repository and nothing outranks a measured lead. The lead was the glyph-claiming patch: `t12` fixed on
3 of 3 failing documents on the `.txt`, verified over 16 documents on 02 Dec, with the `.docx` leg named as
the unmeasured risk. The `.txt` is the half of the goal that is one class away from complete — 211 of 214 —
so a class that finishes it was worth the slot over any docx class.

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:52 | **lead** | 0/214 | whole patch, corpus converted twice in one pod, `word/document.xml` hashed: **5 of 214** documents move, the **same five** in both formats; reproduced 214/214 from a clean rebuild |
| 02:10 | **lead** | 0/214 | `restamp_txt.py --report` on the patched engine: **214 scored, 3 newly clean, 0 newly failing** — the `.txt` would be **214 of 214 clean** |
| 02:22 | **lead** | 0/214 | `regress.py --check` on the patched engine, whole corpus scored: **1 REGRESSION** — `323_credit_card_statement` share@5 **0.09 → 1.05**. REFUSED. |
| 02:30 | **lead** | 0/214 | split the patch. **A-only** moves **2 of 214** in the `.docx`, buys the same 2 documents in the `.txt`, and leaves `323` byte-identical to HEAD. |

Nothing was kept, and the reason is the gate doing its job: the whole patch is Google-positive and
LibreOffice-negative on one document, which is exactly the shape non-negotiable 3 exists to refuse.

## The finding: the patch is two patches

The `.docx` leg had never been measured. Measured, it says the patch splits:

* **Part (A)**, the glyph-claiming guard, changes **2 of 214** documents — and they are the two it fixes.
  `041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` each gain `t12_word_invention`
  and lose nothing. **Zero cost, two documents.** It is a patch of its own and it is committed as
  `03DEC-T12-PART-A-ONLY-PdfToWord-glyph-claiming.patch`.
* **Part (B)**, the `findTables` → `rowTables` hand-off, buys the third `t12`
  (`Prakashan_Print_Fidelity_Handbook`) and pays for it: it promotes `323_credit_card_statement`'s amount
  column from paragraphs into a real `<w:tbl>`, and the gate names it.

So `t12_word_invention` is **not one defect**, and the third document is not a glyph-claiming document at
all — its cause is a panel the page draws once and the model writes three times.

## One trap worth the next run's time

A byte-hash of the `.docx` file reports **214 of 214 changed** for any rebuild, because every rebuild writes
fresh zip entry timestamps. `docProps/core.xml` and `docProps/app.xml` are stable; only `word/document.xml`
is a content measurement. The first blast radius of this run was thrown away for that reason, and a
conversion killed at the 300 s ceiling also leaves half-written `.docx` files that look like content changes.

## Where the run went, honestly

The pod took **11 minutes** before the claim was useful: `install-gate.sh` calls `pod-prep.sh`, which fetches
214 PDFs and a JDK and converts the corpus, and it was killed at the 300 s ceiling the first time. That is
not a defect, it is the first run on a cold pod, but it is a quarter of the reading time.

One sub-agent was deployed, and it ran **inside the turn for 6.5 minutes** rather than in the background —
the same cost the 00:05 run recorded. Its `.docx` risk model named part (B) as the part that "changes table
constructs" before I had measured it, which is why the split was the first thing tried when the gate refused.

## The txt

| | |
|:--|:--|
| Measured | **10.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

*One sub-agent, `docx risk of t12 patch`, run inside the turn (6.5 min). It read the patch and named part (B) as the half that changes table constructs; the gate's refusal then confirmed it on `323_credit_card_statement`.*

## Timing

| | |
|:--|:--|
| Slot window | 01:11 → running · 1h 16m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 182 |
| Longest silence | **7.0 min** — from 01:19:03, after `pending.py: reading the pending gate` |
| Silences over 2 min | 9 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `#` |
| build - compiling the engine | **8 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **50 min** | `###############` |
| other - not attributed to a tool | **13 min** | `####` |

The unattributed row is 17 distinct beat(s) that matched no phase. They said:

- `relay: classpick`
- `relay: applying t12 glyph patch + build`
- `relay: A/B - reverting patch to capture unpatched document.xml`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. DO NOT land either cell-box patch. Both are now closed on evidence, not on a clock: the UNSCOPED one (patch 18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC) was measured whole-corpus on engine ffff788a this slot - 213/213 scored, stamped, then regress.py --check named 2 REGRESSION(S): 71_invoice_space_aligned_no_rules 26.99->28.70 and purchase-order 14.34->14.97 share@5 (FINDINGS/18-displacement-CELLBOX-PATCH-COSTS-TWO-DOCUMENTS-MEASURED-02DEC-relay.md); the SCOPED one (patch 18-displacement-CELLBOX-SCOPED-NARROW-TABLES-02DEC-relay) was measured whole-corpus AND in four Google renders on engine e3cd1f96 by the 22:34 run - 6 regressions, +3.96 share@5, one Google document +1.00 and three at 0.00, which is under the gate's 3.96 exemption (FINDINGS/18-DISPLACEMENT-CELLBOX-SCOPED-WHOLE-CORPUS-AND-GOOGLE-02DEC.md). Narrowing the predicate did not remove the cost: the same two documents regress by the same numbers on both engines. THE NEXT MOVE IS SELECTION, NOT ANOTHER PATCH: exclude from the predicate the documents it cannot help (a 18_displacement of med_dy beyond ~10 pt is not a cell-box document - 68_journal_wide_table_spanning is med_dy -32.6, worst 35.5, against a 3.05 pt tolerance), re-derive the accept set, and measure the remainder in Google at ~4 min a document (stage, copy to /scratch/output, upload, GOOGLEDRIVE_CREATE_FILE as a Google doc, export PDF, gverify.py --collect <local path> - the export returns artifacts[0].workspace_path and --collect takes it, no s3key needed). Do NOT spend another 28-minute score pass on a predicate that has not been changed. Second lead if the selection work stalls: 60_text_column_right_edge solo five, one Google round trip on 302_radiology_report first (FINDINGS/60_tB-02-SOLO-5-FIRE-UNDER-GOOGLE-HAS-NO-DEJAVU-02DEC-agentB.md).

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
