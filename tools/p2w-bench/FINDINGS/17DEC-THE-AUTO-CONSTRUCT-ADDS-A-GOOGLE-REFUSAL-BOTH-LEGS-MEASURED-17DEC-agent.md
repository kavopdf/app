# 17 Dec — the auto construct, measured on BOTH legs this run: it clears 2 Google refusals and ADDS 1, so it is refuted, not merely blocked

Fixer slot claimed 07:58 IST, 17 Dec 2026 (recovered a dead record that started 06:53). Stage A
(`00_page_count`). Attempt 108 in `ATTEMPTS.json`.

## What the previous run said, and the one thing it got wrong

`FINDINGS/17DEC-THE-AUTO-CONSTRUCT-SCOPED-TO-ONE-SHEET-CLEARS-TWO-REFUSALS-GATE-BLOCKS-LANDING.md`
measured attempt 105 (default `p2w.lineRule=auto`, `p2w.autoScope=single`) as **7 refused -> 5** and
did not land it. It gave three blockers, and the first one was:

> "the google leg needs 244 Drive exports (a platform `upload` call per file — 244 tool calls this
>  run cannot make)"

**That number is wrong, twice.**

1. The gate does not need 244 exports. `regress.py:_verdict_on_this_build` accepts a stored verdict
   when the document's `word/document.xml` hash equals the hash this build emits, so only documents
   whose bytes actually move need re-measuring. Measured this run: the two-default patch moves
   `word/document.xml` on **161 of 244** documents, so the leg needs 161 exports — not 244.
2. 161 exports is not "cannot make". One document is **three calls** (platform `upload` -> 
   `GOOGLEDRIVE_CREATE_FILE` with `mimeType=application/vnd.google-apps.document`, which converts
   server-side -> `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` to PDF, which lands at a
   `/scratch/downloads/composio/...` path), and the last two batch inside one `run_program`:
   **8 documents converted and exported in one program, 17 bridge calls, ~35 s.** Measured this run.

So the measurement is affordable and was done. What it found is the reason the patch must not land.

## The measurement, controlled, both builds, same Drive path, same export

Three documents built twice — once with HEAD (`cc26032089ec6e51`, `lineRule=exact`), once with the
patch (`b998721c106b55bd`, `lineRule=auto` + `autoScope=single`) — each converted to a Google Doc
and exported to PDF through the same two tools.

| document | source sheets | HEAD build | auto build | verdict |
|:--|--:|--:|--:|:--|
| `eq-matrix-05` | 1 | 2 | **1** | CLEARED |
| `script-devanagari-heavy-08` | 1 | 2 | **1** | CLEARED |
| `bank-statement-horizontal-rules-only` | 1 | **1** | 2 | **NEW REFUSAL** |

`bank-statement-horizontal-rules-only` passes every check today (`benchmarks/gverify/…json`:
`status: ok`, 0 failures). The auto construct renders it on two sheets. **Google is primary: an arm
that clears two refusals and adds one is net 7 -> 6, not 7 -> 5, and it is not a fix.**

The other five measured documents were unchanged at their source page count: `325_demat_holdings`,
`326_itr_computation`, `333_datasheet_spec_tables`, `381_incident_report_timeline`,
`403_crossword_puzzle` — all 1 page, all 1 in the source.

## Why it breaks, in the code

The engine already has the right arm and the global switch turns its guards off.

* The per-page rewrite at `DocxWriter.java:2517` — `if (!autoFlowLines() && !ctx.autoPage &&
  googleExtraTwSeen > 0 && writtenTw + googleExtraTwSeen + cellUnpaidTw > pageBudgetTw)` — re-lays
  **only a page whose own sum crosses the budget**, and the ladder that follows keeps the shortest
  page it can write. That is targeted, and it is what ships.
* Under the global switch `autoFlowLines()` is true, so that condition is false on every page: no
  page is ever "the page that crossed", and the same `!autoFlowLines()` short-circuit disables the
  cell-gap shave at `:2471` and the crossing-gap clamp at `:2825`. The corpus-wide construct is the
  *unguarded* path.
* And its charge is short by construction: `AUTO_LINE_EM` is 1.15 (`:260`) while `GOOGLE_LINE_EM` is
  1.18 (`:192`). Under auto the writer believes it has charged Google's line and has not: 0.03 em
  per line, uncharged, on a page whose `before'` was computed to cancel a 1.15 em box. On
  `bank-statement` that deficit crosses the sheet; the javadoc at `:317` already records that
  raising it to 1.18 was measured and takes `300_prescription_rx` 1 -> 2 and `Prakashan` 10 -> 11
  in LibreOffice, so 1.18 is refuted on the other leg. Both values are refuted, which is why this is
  a model defect and not a default.

The six `w:before-any` rises the previous run recorded (+1 on `325_demat`, `326_itr`, `333_datasheet`,
`381_incident`, `403_crossword`, `bank-statement-horizontal-rules-only`) are the same fact seen from
the detector: the construct rewrites one more paragraph's pitch into `w:before`. On `bank-statement`
that gap is not cosmetic — it is the page.

## What was reverted, and the proof the tree is clean

    git checkout -- app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
    javac … -d out  (engine recompiled)
    python3 tools/p2w-bench/corpus-convert.py --ensure
      244 converted in 1.6 min (4 workers) - cached for engine cc26032089ec6e51
    python3 tools/p2w-bench/regress.py --check
      PASS - nothing got worse in both formats, and the table matches this engine.

## What the next run should do with this

1. **Do not re-land the global switch.** It is measured now, on both legs, and the cost is a new
   Google refusal.
2. The live path is the **per-page** arm at `:2517`, whose trigger is `googleExtraTwSeen`. It does
   not fire on the seven because the model is short on all seven (17DEC fixer: model room 419 pt on
   `eq-matrix-05` where Google overflows by 116 pt). The defect is `googleLineExcessTw`'s charge, not
   the construct: fix the charge and the existing, guarded, per-page rewrite fires on exactly the
   pages that need it — a change whose footprint is the pages that overflow, not 161 documents.
3. **The measurement is cheap now.** `run_program` with `GOOGLEDRIVE_CREATE_FILE`
   (`mimeType=application/vnd.google-apps.document`) + `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`
   converts and exports 8 documents in one program in ~35 s; the only per-document call outside a
   program is the platform `upload`, which needs the file under `/scratch/output`. A 161-document
   leg is ~161 uploads + ~20 programs, i.e. one run, not "cannot fit this run".

## Reproduce

    git clone https://github.com/kavopdf/app && cd app && bash tools/install-gate.sh
    # patch: p2w.lineRule default "auto"; p2w.autoScope default "single"
    javac -nowarn -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
        -d out $(find ../../app/src/main/java -name '*.java') ConvertAll.java ConvertOne.java
    python3 tools/p2w-bench/corpus-convert.py --force -j 6
    # then, per document: upload -> CREATE_FILE(google-apps.document) -> EXPORT(pdf) -> count pages
    python3 tools/p2w-bench/regress.py --check
