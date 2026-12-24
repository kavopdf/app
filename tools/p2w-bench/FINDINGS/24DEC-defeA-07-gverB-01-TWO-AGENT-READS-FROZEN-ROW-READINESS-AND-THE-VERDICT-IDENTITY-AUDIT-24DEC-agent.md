# Two sub-agent reads, 24 Dec: frozen-row readiness, and the verdict-identity audit

Fixer slot 21:10 IST. Two agents deployed, both returned inside the run. Neither edited a file.

## A — "which of the 19 open frozen rows is closest to closable"

Read `ATTEMPTS.json` (last 3 attempts per row) and the 23 Dec triage file. Ranked:

1. **defect-group:colour (1/6)** — the only arm on file that made a document Google-CLEAN with zero
   Google regression (`-Dp2w.flowBox`, 20_numbered_list_separate_column_txtpos 36/42 -> 42/42); its one
   blocker is one LibreOffice check. *(This run took it as attempt 2 and refuted the shape-keeping
   variant — see `24DEC-COLOR-ATTEMPT-2-...md`. The agent's ranking was on the text on file; the
   truncation caveat it raised was correct.)*
2. **open:401_trifold_brochure (2/3)** — at limit-1, so ONE attempt closes the row whatever the
   outcome. Both refutations were LibreOffice-only; the Google leg of ARM B was never measured, and
   ARM B's own diagnosis names the missing input (a per-paragraph cell-placement flag).
3. **defect-group-big:header-footer (1/10)** — the band cap + continuation-page top gap already moves
   a Google check (balance-sheet-and-profit-loss 45/47 -> 46/47); it died on two mechanical blockers
   (32 documents unmeasured; a one-page ratchet rise on 326_itr_computation and
   381_incident_report_timeline). Untried: scope the footBottomTw cap to continuation pages only.

Rows the agent judges DEAD (no untried mechanism on file; burn to limit):
chars-missing, text-position (8/10 — burn the last 2), column, encoding, font, margin, audit, image,
stamp (its one arm landed), measurement, ledger, txt-structure (.txt-only).

Not judgeable from the ledger (attempt reasons are empty or truncated): annotation, field, table, gate.

Runner-up: `defect-group-big:gate` attempt 2 measured, never rendered, the `w:line=13` exact hairline
charged by Google as a 1.149 em box on 413/414/415, and names a one-document probe that is untried.

## B — "does the verdict record describe the bytes that were rendered?"

Audited `gverify.py` + `gcheck.py` against the 24 Dec finding that `collect()` stamps the tree's
docxml on an arm verdict. **Not fixed in HEAD; the hole is six places, not one line:**
`collect()` docx (gverify.py:736), `d["docxml"]` (:843), `rec` via `_write` (:863, :1019-1024), the
refusal `_rec` (:808-811), `_docxml_sha` hardcoded to OUT and cached by name only (:279), and
`gcheck.measure()` forwarding only the PDF path (:150). Also: `collect_lo()` stamps no docxml at all
and renders the tree build.

The audit's edit list was applied and committed this run (commit `3b497143a`), verified end to end:
an arm docx for 401_trifold_brochure (docxml `74c312d1325a295c`) through the patched `collect()`
wrote `docxml = 74c312d1325a295c`, where HEAD would have written the tree's `793a17943731dfa6`.

Left unfixed and named: `collect_lo()` (arm LO half still the tree's bytes) and `engine` still being
the tree fingerprint.
